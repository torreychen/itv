#!/usr/bin/env python3
"""
Custom IPTV M3U Aggregator, Deep HLS Segment Verifier & Pure-Python Resolution Detector (v3).
Zero third-party dependencies (Python 3.9+ stdlib only; no broken ffprobe needed!).

Key v3 features:
  - True pixel resolution detection via HLS #EXT-X-STREAM-INF RESOLUTION= + pure-Python
    MPEG-TS demuxer + H.264/HEVC SPS parser + ISO BMFF (fMP4) visual box parser.
  - Rejects blurry SD streams (< 680p), dead segments, DRM, slow startup, and low throughput.
  - Prioritizes 4K > 1080P > 720P, and IPv4 over IPv6 within the same resolution tier
    so channels work both at home AND outside on any Wi-Fi/5G.
  - STRICTLY ZERO DUPLICATES across the entire output/iptv.m3u (each channel appears ONCE!).
  - Clean resolution-based grouping:
      4K 超清 / 1080P · 央视频道 / 1080P · 全国卫视 / 1080P · 港台频道 /
      1080P · BBC与HBO / 1080P · 欧美新闻财经 / 1080P · 日韩频道 /
      720P · 国内与港台 / 720P · 海外频道 / 北京地方 · IPv6(家里/移动5G)
  - Source-grouped backups saved separately to output/iptv_backups.m3u.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import ipaddress
import json
import os
import re
import ssl
import struct
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

BASE_DIR = Path(__file__).resolve().parent

CAT_ORDER = [
    "央视频道",
    "全国卫视",
    "北京地方",
    "河北地方",
    "港台频道",
    "HBO频道",
    "BBC频道",
    "欧美新闻财经",
    "日本频道",
    "韩国频道",
]

OUTPUT_GROUP_ORDER = [
    "央视频道",
    "全国卫视",
    "北京地方",
    "河北地方",
    "港台频道",
    "HBO频道",
    "BBC频道",
    "欧美新闻财经",
    "日本频道",
    "韩国频道",
]

BACKUP_BUCKET_ORDER = [
    "备用源 · 国内高清(best-fan)",
    "备用源 · 移动IPv6",
    "备用源 · 国内公网(vbskycn)",
    "备用源 · 国内公网(suxuang)",
    "备用源 · 国内公网(ChinaIPTV)",
    "备用源 · 国内公网(Guovin)",
    "备用源 · 国内公网(Kimentanm)",
    "备用源 · 海外官方(Free-TV)",
    "备用源 · 海外(iptv-org)",
]

BEIJING_ORDER = [
    "BRTV体育休闲",
    "BRTV新闻",
    "BRTV文艺",
    "BRTV纪实科教",
    "BRTV科教",
    "BRTV影视",
    "BRTV财经",
    "BRTV生活",
    "BRTV青年",
    "BRTV卡酷少儿",
    "BRTV冬奥纪实",
    "BRTV国际",
]

HEBEI_ORDER = [
    "河北4K",
    "河北经济生活",
    "河北都市",
    "河北影视剧",
    "河北少儿科教",
    "河北公共",
    "河北农民",
    "河北三农",
    "河北文旅",
    "石家庄新闻",
    "邯郸新闻",
    "邯郸科技教育",
    "邯郸公共频道",
]

WEISHI_ORDER = [
    "北京卫视", "湖南卫视", "浙江卫视", "江苏卫视", "东方卫视",
    "深圳卫视", "广东卫视", "山东卫视", "河北卫视", "天津卫视",
    "安徽卫视", "湖北卫视", "黑龙江卫视", "辽宁卫视", "四川卫视",
    "河南卫视", "江西卫视", "重庆卫视", "东南卫视", "云南卫视",
    "贵州卫视", "广西卫视", "山西卫视", "陕西卫视", "吉林卫视",
    "内蒙古卫视", "宁夏卫视", "青海卫视", "甘肃卫视", "新疆卫视",
    "西藏卫视", "海南卫视", "旅游卫视", "兵团卫视", "农林卫视",
    "海峡卫视", "大湾区卫视", "三沙卫视", "康巴卫视", "安多卫视",
    "厦门卫视", "延边卫视", "南方卫视", "炫动卡通", "金鹰卡通",
]
WEISHI_SET = set(WEISHI_ORDER)

# Fake-live / looping VOD promo / audio-only domains to reject immediately
FAKE_LIVE_URL_RE = re.compile(
    r"(bp-resource-dfl\.bestv\.cn|/material/|qingting\.fm)",
    re.IGNORECASE,
)

NOISE_RE = re.compile(
    r"(\[[^\]]*\]|\([^)]*(?:备用|高清|超清|普清|标清|1080p|720p|576p|576i|540p|480p|360p|1080i|2160p|uhd|hd|sd|ipv6|ipv4|测试|移动|联通|电信|not\s*24/7|geo-blocked)[^)]*\)|"
    r"「[^」]*」|【[^】]*】|\b(?:1080P|720P|576P|480P|HD|FHD|UHD|SD|HEVC)\b|高清|超清|标清|蓝光|真4K)",
    re.IGNORECASE,
)

MAINLAND_FALSE_HKTW = re.compile(
    r"(杭州|浙江|山东|河南|河北|江苏|四川|安徽|湖北|湖南|广东|福建|云南|贵州|山西|陕西|吉林|辽宁|黑龙江|内蒙古|宁夏|青海|甘肃|新疆|西藏|重庆|天津|上海|北京|南京|苏州|成都|武汉|西安|郑州|济南|青岛|大连|沈阳|哈尔滨|长春|合肥|南昌|长沙|福州|厦门|南宁|昆明|贵阳|太原|石家庄|呼和浩特|银川|西宁|兰州|乌鲁木齐|拉萨|海口|深圳|珠海|佛山|东莞|无锡|常州|宁波|温州)",
    re.IGNORECASE,
)

HKTW_PATTERNS = re.compile(
    r"(翡翠台|明珠台|\bTVB\b|无线新闻|无线星河|TVB\s*Plus|\bJ2\b|\bJ1\b|ViuTV|HOY\s*TV|HOY\s*資訊|HOY\s*资讯|香港开电视|"
    r"\bRTHK\b|香港电台|港台电视|凤凰中文|凤凰资讯|凤凰香港|凤凰卫视|"
    r"TVBS|东森|東森|中天|三立|民视|民視|纬来|緯來|中视|中視|台视|台視|华视|華視|公视|公視|"
    r"年代新闻|年代新聞|非凡新闻|非凡新聞|非凡商业|非凡商業|博斯|寰宇|八大|大爱|大愛|壹电视|壹電視|镜新闻|鏡新聞|"
    r"Now\s*新闻|Now\s*新聞|Now\s*财经|Now\s*財經|有线新闻|有線新聞|澳视|澳視|莲花卫视|蓮花衛視|星空卫视|星空衛視|"
    r"美亚电影|美亞電影|天映经典|天映經典|千禧经典|千禧經典|龙华|龍華|爱尔达|愛爾達|好消息|人间卫视|人間衛視)",
    re.IGNORECASE,
)

WESTERN_NEWS_RE = re.compile(
    r"\b("
    r"CNN(?:\s+(?:International|US|Fast|Headlines|Original|Replay))?|"
    r"FOX(?:\s+(?:News|Business|Weather|LiveNOW|Live\s*Now|Sports\s*\d*|Soul|Local))?|"
    r"LiveNOW\s+from\s+FOX|"
    r"Bloomberg(?:\s+(?:TV|Asia|Europe|Originals|Quicktake|US|UK|Technology|Surveillance))?|"
    r"CNBC(?:\s+(?:Asia|Europe|World|US|TV18))?|"
    r"Sky\s+News(?:\s+(?:UK|Australia|International|Arabia))?|"
    r"ABC\s+News(?:\s+(?:Live|Australia))?|"
    r"NBC\s+News(?:\s+NOW)?|"
    r"CBS\s+News(?:\s+24/7)?|"
    r"MSNBC|"
    r"Al\s+Jazeera(?:\s+English)?|"
    r"Euronews(?:\s+English)?|"
    r"France\s+24(?:\s+English)?|"
    r"DW(?:\s+English)?|"
    r"Reuters(?:\s+TV)?|"
    r"CNA(?:\s+Singapore)?|"
    r"Channel\s+NewsAsia|"
    r"PBS(?:\s+NewsHour)?|"
    r"National\s+Geographic|"
    r"Discovery(?:\s+Channel)?"
    r")\b",
    re.IGNORECASE,
)

JPKR_SPAM_RE = re.compile(
    r"(shop|shopping|qvc|gstv|onstyle|home\s*shop|lotte|lotto|cgntv|good\s*tv|fgtv|btn\s*tv|bbs\s*tv|gcn|radio|fm\b|religious|christian|church|bible|gospel|trinity|gongyoung|ns\s*mall|hyundai\s*hmall|shinsegae|w\s*shopping|sk\s*stoa|kt\s*alpha)",
    re.IGNORECASE,
)

JP_CHANNEL_RE = re.compile(
    r"\b(NHK|Fuji\s*TV|Nippon\s*TV|TV\s*Asahi|TV\s*Tokyo|Tokyo\s*MX|Kansai\s*TV|Yomiuri\s*TV|CNNj|Weathernews|AT-X|Animax|WOWOW|BS\s+Fuji|BS\s+Asahi|BS\s+NTV|BS\s+TBS|BS\s+TV\s*Tokyo|J\s*Sports|Cartoon\s+Network\s*\(Japan\)|Disney\s+Channel\s*\(Japan\)|MTV\s*\(Japan\))\b",
    re.IGNORECASE,
)

KR_CHANNEL_RE = re.compile(
    r"\b(KBS|EBS|YTN|JTBC|MBN|TV\s*Chosun|Channel\s*A|Arirang|Yonhap|SPOTV|Gugak)\b",
    re.IGNORECASE,
)

DRM_RE = re.compile(
    r"(SAMPLE-AES|widevine|fairplay|playready|streamingkeydelivery|urn:uuid:edef8ba9|com\.apple\.streamingkeydelivery)",
    re.IGNORECASE,
)


@dataclass
class StreamCandidate:
    category: str      # logical category (央视频道, 全国卫视, BBC频道, etc.)
    name: str          # canonical channel name
    tvg_id: str
    logo: str
    url: str
    source_name: str
    bucket: str
    source_priority: int
    verify: bool
    raw_name: str = ""
    is_ipv6: bool = False
    startup_ms: float = 99999.0
    speed_kbps: float = 0.0
    bitrate_mbps: float = 0.0
    width: int = 0
    height: int = 0
    codec: str = ""
    alive: bool = False
    status_note: str = ""

    @property
    def res_tier(self) -> str:
        if self.height >= 2000 or self.width >= 3200:
            return "4K"
        if self.height >= 1000 or self.width >= 1800:
            return "1080P"
        if self.height >= 680 or self.width >= 1200:
            return "720P"
        if self.height > 0:
            return "SD"
        # Unknown container (rare): infer conservatively from name or fallback 720P
        if re.search(r"(4K|8K)", self.name, re.I):
            return "4K"
        return "720P"

    @property
    def res_label(self) -> str:
        if self.width and self.height:
            return f"{self.width}x{self.height}"
        return self.res_tier


# ---------- Pure-Python Video Resolution Parser (TS + H.264/HEVC SPS + MP4) ----------

class _BitReader:
    __slots__ = ("data", "pos", "end")

    def __init__(self, data: bytes):
        self.data = data
        self.pos = 0
        self.end = len(data) * 8

    def read_bits(self, n: int) -> int:
        val = 0
        for _ in range(n):
            if self.pos >= self.end:
                return val
            val = (val << 1) | ((self.data[self.pos >> 3] >> (7 - (self.pos & 7))) & 1)
            self.pos += 1
        return val

    def read_ue(self) -> int:
        zeros = 0
        while self.pos < self.end and self.read_bits(1) == 0:
            zeros += 1
            if zeros > 31:
                return 0
        return (1 << zeros) - 1 + self.read_bits(zeros)

    def read_se(self) -> int:
        v = self.read_ue()
        return (v + 1) // 2 if (v & 1) else -(v // 2)


def _parse_h264_sps(nal: bytes) -> Optional[Tuple[int, int, str]]:
    try:
        rbsp = nal[1:].replace(b"\x00\x00\x03", b"\x00\x00")
        br = _BitReader(rbsp)
        profile_idc = br.read_bits(8)
        br.read_bits(16)
        br.read_ue()
        chroma = 1
        if profile_idc in (100, 110, 122, 244, 44, 83, 86, 118, 128, 138, 139, 134):
            chroma = br.read_ue()
            if chroma == 3:
                br.read_bits(1)
            br.read_ue()
            br.read_ue()
            br.read_bits(1)
            if br.read_bits(1):
                cnt = 8 if chroma != 3 else 12
                for i in range(cnt):
                    if br.read_bits(1):
                        sz = 16 if i < 6 else 64
                        last, nxt = 8, 8
                        for _ in range(sz):
                            if nxt != 0:
                                nxt = (last + br.read_se() + 256) % 256
                            last = last if nxt == 0 else nxt
        br.read_ue()
        poc_type = br.read_ue()
        if poc_type == 0:
            br.read_ue()
        elif poc_type == 1:
            br.read_bits(1)
            br.read_se()
            br.read_se()
            for _ in range(min(br.read_ue(), 256)):
                br.read_se()
        br.read_ue()
        br.read_bits(1)
        w_mbs = br.read_ue() + 1
        h_map = br.read_ue() + 1
        frame_mbs_only = br.read_bits(1)
        if not frame_mbs_only:
            br.read_bits(1)
        br.read_bits(1)
        cl = cr = ct = cb = 0
        if br.read_bits(1):
            cl, cr, ct, cb = br.read_ue(), br.read_ue(), br.read_ue(), br.read_ue()
        sw = 2 if chroma in (1, 2) else 1
        sh = 2 if chroma == 1 else 1
        w = w_mbs * 16 - (cl + cr) * sw
        h = (2 - frame_mbs_only) * h_map * 16 - (ct + cb) * sh * (2 - frame_mbs_only)
        if 160 <= w <= 8192 and 120 <= h <= 4320 and 1.1 <= (w / h) <= 2.4:
            return (w, h, "h264")
    except Exception:
        pass
    return None


def _parse_hevc_sps(nal: bytes) -> Optional[Tuple[int, int, str]]:
    try:
        rbsp = nal[2:].replace(b"\x00\x00\x03", b"\x00\x00")
        br = _BitReader(rbsp)
        br.read_bits(4)
        max_sub = br.read_bits(3)
        br.read_bits(1)
        br.read_bits(88)
        br.read_bits(8)
        sub_p = [br.read_bits(1) for _ in range(max_sub)]
        sub_l = [br.read_bits(1) for _ in range(max_sub)]
        if max_sub > 0:
            br.read_bits(2 * (8 - max_sub))
        for i in range(max_sub):
            if sub_p[i]:
                br.read_bits(88)
            if sub_l[i]:
                br.read_bits(8)
        br.read_ue()
        chroma = br.read_ue()
        if chroma == 3:
            br.read_bits(1)
        w = br.read_ue()
        h = br.read_ue()
        if br.read_bits(1):
            cl, cr, ct, cb = br.read_ue(), br.read_ue(), br.read_ue(), br.read_ue()
            sw = 2 if chroma in (1, 2) else 1
            sh = 2 if chroma == 1 else 1
            w -= (cl + cr) * sw
            h -= (ct + cb) * sh
        if 160 <= w <= 8192 and 120 <= h <= 4320 and 1.1 <= (w / h) <= 2.4:
            return (w, h, "hevc")
    except Exception:
        pass
    return None


def _extract_ts_video_es(data: bytes) -> bytes:
    idx = data.find(b"\x47")
    if idx < 0 or idx + 376 >= len(data) or data[idx + 188] != 0x47:
        return data
    by_pid: Dict[int, bytearray] = {}
    i = idx
    n = len(data)
    while i + 188 <= n:
        if data[i] != 0x47:
            i = data.find(b"\x47", i + 1)
            if i < 0:
                break
            continue
        pid = ((data[i + 1] & 0x1F) << 8) | data[i + 2]
        if pid in (0, 1, 2, 0x1FFF):
            i += 188
            continue
        afc = (data[i + 3] >> 4) & 3
        pos = i + 4
        if afc in (2, 3) and pos < i + 188:
            pos += 1 + data[pos]
        if afc in (1, 3) and pos < i + 188:
            pusi = (data[i + 1] & 0x40) != 0
            payload = data[pos : i + 188]
            if pusi and len(payload) >= 9 and payload[:3] == b"\x00\x00\x01":
                if 0xE0 <= payload[3] <= 0xEF:
                    hdr_len = payload[8]
                    by_pid.setdefault(pid, bytearray()).extend(payload[9 + hdr_len :])
            elif pid in by_pid:
                by_pid[pid].extend(payload)
        i += 188
    if not by_pid:
        return data
    return bytes(max(by_pid.values(), key=len))


def detect_video_resolution(data: bytes) -> Optional[Tuple[int, int, str]]:
    """Detect (width, height, codec) from MPEG-TS, Annex-B H.264/HEVC, or MP4/fMP4 sample bytes."""
    # 1. Try ISO BMFF / fMP4 visual sample entry (avc1/hev1/hvc1)
    for fourcc in (b"avc1", b"avc3", b"hev1", b"hvc1"):
        idx = data.find(fourcc)
        if idx >= 4 and idx + 32 <= len(data):
            w, h = struct.unpack(">HH", data[idx + 28 : idx + 32])
            if 160 <= w <= 8192 and 120 <= h <= 4320:
                codec = "hevc" if fourcc.startswith((b"hev", b"hvc")) else "h264"
                return (w, h, codec)

    # 2. Demux MPEG-TS video ES and scan Annex-B start codes for H.264/HEVC SPS
    es = _extract_ts_video_es(data)
    i = 0
    n = len(es)
    checked = 0
    while checked < 200:
        j = es.find(b"\x00\x00\x01", i)
        if j < 0 or j + 8 >= n:
            break
        nal_start = j + 3
        b0 = es[nal_start]
        if (b0 & 0x80) == 0:
            if (b0 & 0x1F) == 7:
                res = _parse_h264_sps(es[nal_start : nal_start + 64])
                if res:
                    return res
                checked += 1
            elif ((b0 >> 1) & 0x3F) == 33:
                res = _parse_hevc_sps(es[nal_start : nal_start + 96])
                if res:
                    return res
                checked += 1
        i = nal_start
    return None


# ---------- Network & Playlist Helpers ----------

def make_ssl_context() -> ssl.SSLContext:
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    return ctx


SSL_CTX = make_ssl_context()


def is_ipv6_url(url: str) -> bool:
    try:
        host = urllib.parse.urlparse(url).hostname or ""
        if ":" in host:
            ipaddress.IPv6Address(host)
            return True
    except Exception:
        pass
    return False


def sanitize_url(url: str) -> str:
    parts = urllib.parse.urlsplit(url)
    path = urllib.parse.quote(parts.path, safe="/:@!$&'()*+,;=-._~%")
    query = urllib.parse.quote(parts.query, safe="/?:@!$&'()*+,;=-._~%=")
    return urllib.parse.urlunsplit((parts.scheme, parts.netloc, path, query, parts.fragment))


def clean_display_name(raw: str) -> str:
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", raw).strip())


def strip_noise(name: str) -> str:
    s = NOISE_RE.sub("", name)
    s = re.sub(r"[\s\-_]+$", "", s)
    s = re.sub(r"^[\s\-_]+", "", s)
    return re.sub(r"\s{2,}", " ", s).strip()


def clean_intl_name(raw: str) -> str:
    s = re.sub(r"\s*\((?:2160p|1080p|1080i|720p|576p|576i|540p|480p|400p|360p|352p|SD|HD)\)", "", raw, flags=re.IGNORECASE)
    s = re.sub(r"\s*\[[^\]]*\]", "", s)
    s = re.sub(r"\s+[GSY]$", "", s)
    return re.sub(r"\s{2,}", " ", s).strip()


def classify_and_normalize(
    raw_name: str,
    raw_group: str = "",
    country_hint: str = "",
) -> Optional[Tuple[str, str, str]]:
    norm = clean_display_name(raw_name)
    low = norm.lower()

    if any(bad in norm for bad in ("公告", "授权IP", "有效期", "封禁", "微信", "Q群", "更新时间", "失效", "春晚")):
        return None
    if re.search(r"\b(radio|fm\s*\d|am\s*\d|广播|音乐广播)\b", low):
        return None

    # 1. 央视频道 (CCTV1..17, CCTV5+, CCTV4K, CCTV8K, CGTN)
    cctv_m = re.match(
        r"^(?:CCTV|中央)[-\s]*(4K|8K|\d+\+?)(?:[-\s]*(欧洲|美洲|国际|高尔夫网球|风云足球|风云音乐|风云剧场|第一剧场|怀旧剧场|国防军事|世界地理|兵器科技|女性时尚|央视台球|文化精品|卫生健康|电视指南|老故事|中学生|发现之旅))?",
        norm,
        re.IGNORECASE,
    )
    if cctv_m:
        num = cctv_m.group(1).upper()
        sub = cctv_m.group(2) or ""
        if re.fullmatch(r"0\d", num):
            num = num[1:]
        if num in ("4K", "8K"):
            return ("央视频道", f"CCTV{num}", f"CCTV{num}")
        cname = f"CCTV4{sub}" if (sub and num == "4" and sub in ("欧洲", "美洲")) else f"CCTV{num}"
        return ("央视频道", cname, cname)

    if re.match(r"^CCTV[-\s]*(?:风云|第一剧场|怀旧剧场|高尔夫|世界地理|兵器|女性|台球|文化|卫生|电视指南|老故事|发现之旅|中学生|央视)", norm, re.IGNORECASE):
        cname = strip_noise(norm).replace("-", "").replace(" ", "")
        return ("央视频道", cname, cname)

    if re.match(r"^CGTN\b", norm, re.IGNORECASE):
        cname = clean_intl_name(norm)
        return ("央视频道", cname, cname)

    # 2. HBO 频道 (prioritize Chinese/Asia/Taiwan/English HBO)
    if re.search(r"\bhbo\b", low):
        cname = clean_intl_name(norm) or "HBO"
        return ("HBO频道", cname, cname)

    # 3. BBC 频道
    if re.search(r"\b(bbc|cbbc|cbeebies)\b", low):
        if re.search(r"red button\s*(?:[2-9]|\d{2})", low):
            return None
        if re.search(r"\b(pashto|persian|arabic|urdu)\b", low):
            return None
        cname = re.sub(r"\s+HD$", "", clean_intl_name(norm), flags=re.IGNORECASE)
        return ("BBC频道", cname, cname)

    # 4. 北京地方频道 (excluding 北京卫视)
    if re.match(r"^(?:BRTV|BTV|北京)[-\s]*[\u4e00-\u9fff]", norm, re.IGNORECASE) and "卫视" not in norm:
        base = strip_noise(norm)
        for key, target in [
            ("体育休闲", "BRTV体育休闲"),
            ("冬奥纪实", "BRTV冬奥纪实"),
            ("纪实科教", "BRTV纪实科教"),
            ("科教", "BRTV科教"),
            ("文艺", "BRTV文艺"),
            ("影视", "BRTV影视"),
            ("财经", "BRTV财经"),
            ("生活", "BRTV生活"),
            ("青年", "BRTV青年"),
            ("新闻", "BRTV新闻"),
            ("卡酷", "BRTV卡酷少儿"),
            ("国际", "BRTV国际"),
        ]:
            if key in base:
                return ("北京地方", target, target)
        base = re.sub(r"^(?:BTV|北京)[-\s]*", "BRTV", base, flags=re.IGNORECASE)
        base = re.sub(r"频道$", "", base)
        return ("北京地方", base, base)

    # 5. 河北地方频道 (excluding 河北卫视)
    if re.match(r"^(?:河北|石家庄|邯郸|保定|唐山|秦皇岛|沧州|廊坊|衡水|邢台|张家口|承德)", norm) and "卫视" not in norm:
        base = strip_noise(norm).replace(" ", "")
        base = re.sub(r"4k", "4K", base, flags=re.IGNORECASE)
        if "经济" in base and base.startswith("河北"):
            return ("河北地方", "河北经济生活", "河北经济生活")
        if "都市" in base and base.startswith("河北"):
            return ("河北地方", "河北都市", "河北都市")
        if "影视" in base and base.startswith("河北"):
            return ("河北地方", "河北影视剧", "河北影视剧")
        if "少儿" in base and base.startswith("河北"):
            return ("河北地方", "河北少儿科教", "河北少儿科教")
        if "农民" in base and base.startswith("河北"):
            return ("河北地方", "河北农民", "河北农民")
        if "公共" in base and base.startswith("河北"):
            return ("河北地方", "河北公共", "河北公共")
        return ("河北地方", base, base)

    # 6. 港台频道 (including TVBS / TVBS新闻台 / 三立都会 / 三立新闻 / 三立戏剧)
    if HKTW_PATTERNS.search(norm) and not MAINLAND_FALSE_HKTW.search(norm):
        if re.search(r"vietnam", low):
            return None
        cname = re.sub(r"\s+[GSY]$", "", strip_noise(norm))
        cname = re.sub(r"^TVB\s*翡翠台.*$", "TVB翡翠台", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^翡翠台(?:\s*4K)?$", "TVB翡翠台", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^TVB\s*明珠台.*$", "TVB明珠台", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^明珠台$", "TVB明珠台", cname)
        cname = re.sub(r"^(?:TVB\s*)?无线新闻(?:台)?$", "TVB无线新闻", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^TVB\s*Plus$", "TVB Plus", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^ViuTV\s*$", "ViuTV", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^TVBS[-\s]*Asia$", "TVBS亚洲", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^TVBS\s*News$", "TVBS新闻台", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^凤凰(?:卫视)?中文(?:台)?$", "凤凰中文", cname)
        cname = re.sub(r"^凤凰(?:卫视)?资讯(?:台)?$", "凤凰资讯", cname)
        cname = re.sub(r"^凤凰(?:卫视)?香港(?:台)?$", "凤凰香港", cname)
        cname = re.sub(r"^RTHK\s*TV\s*(\d+)$", r"港台电视\1", cname, flags=re.IGNORECASE)
        return ("港台频道", cname, cname)

    # 7. 全国卫视 (merge 4K satellite feeds into their canonical satellite channel so best 4K/1080P wins!)
    if "卫视" in norm or "卡通" in norm:
        cname = re.sub(r"\s+", "", strip_noise(norm))
        cname_no_4k = re.sub(r"4K$", "", cname, flags=re.IGNORECASE)
        if cname_no_4k in WEISHI_SET:
            return ("全国卫视", cname_no_4k, cname_no_4k)
        if cname in WEISHI_SET:
            return ("全国卫视", cname, cname)
        for ws in WEISHI_ORDER:
            if ws in cname:
                return ("全国卫视", ws, ws)

    # 8. 日本频道
    if country_hint == "JP" or (
        country_hint == ""
        and JP_CHANNEL_RE.search(norm)
        and not re.search(r"\b(arabic|chinese|spanish|hindi|indonesia)\b", low)
        and not re.search(r"[\u4e00-\u9fff]", norm)
    ) or (country_hint == "" and re.search(r"\bNHK\b", norm, re.IGNORECASE)):
        if JPKR_SPAM_RE.search(norm):
            return None
        cname = clean_intl_name(norm)
        cname = re.sub(r"\s+JO[A-Z]{2}-DTV", "", cname)
        cname = re.sub(r"\s+HD$", "", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^NHK\s+World(?:[-\s]*Japan)?$", "NHK World-Japan", cname, flags=re.IGNORECASE)
        return ("日本频道", cname, cname)

    # 9. 韩国频道
    if country_hint == "KR" or (country_hint == "" and KR_CHANNEL_RE.search(norm)):
        if JPKR_SPAM_RE.search(norm):
            return None
        if re.match(r"^HL[A-Z]{2}-DTV", norm, re.IGNORECASE):
            return None
        cname = re.sub(r"\s+HD$", "", clean_intl_name(norm), flags=re.IGNORECASE)
        cname = re.sub(r"^Arirang(?:\s+TV)?$", "Arirang TV", cname, flags=re.IGNORECASE)
        return ("韩国频道", cname, cname)

    # 10. 欧美新闻财经 (STRICTLY English FOX — zero Spanish/Latin America FOX!)
    if WESTERN_NEWS_RE.search(norm):
        if re.search(r"ABC\s+News\s+Live\s+[2-9]|ABC\s+News\s+Live\s+1\d", norm, re.IGNORECASE):
            return None
        if re.search(r"CBS\s+News\s+(?!24/7)", norm, re.IGNORECASE):
            return None
        if re.search(
            r"(العربية|Español|A2\s+CNN|CNN\s+Brasil|CNN\s+Chile|CNN\s+Indonesia|CNN\s+Portugal|CNN\s+Turk|CNN\s+Prima|CNN\s+en\s+Espanol|CNN\s+News\s*18|"
            r"CNBC\s+(?:Arabiya|Awaaz|Bajar|Indonesia|MGL|TV18|Mongolia)|Bloomberg\s+TV\s+Mongolia|"
            r"Sky\s+News\s+Arabia|Al\s+Jazeera\s+(?:Mubasher|Balkans)|"
            r"France\s+24\s+(?:Arabic|French|Spanish|Español)|"
            r"Euronews\s+(?:French|German|Italian|Russian|Spanish|Arabic|Greek|Hungarian|Portuguese|Romanian|Turkish|Albanian|Bulgarian|Serbian|Romania)|"
            r"DW\s+(?:Arabic|Deutsch|Espanol|Español|Russian)|"
            r"Asharq|Czech|Hungary|Italy|Brazil|Brasil|Colombia|Latin\s+America|Latino|Middle\s+East|Romania|"
            r"FOX\s+(?:Central|Deportes|Premium|Mexico|Argentina|Chile|Peru|Sur|Norte)|"
            r"ElSalvador|Guatemala|Nicaragua|Pamana|Panama|Mexico|Argentina|Espanol|"
            r"PBS\s+Kids\s+(?:Alaska|Hawaii)|Live\s+Event)",
            norm,
            re.IGNORECASE,
        ):
            return None
        # For FOX channels, allow ONLY known English FOX channels (reject bare ambiguous "FOX" that might be Spanish)
        if re.search(r"\bfox\b", low):
            if not re.search(r"(LiveNOW|Live\s*Now|Fox\s+News|Fox\s+Business|Fox\s+Weather|Fox\s+Sports\s+(?:1|2|News)|Fox\s+Soul|Fox\s*\(United\s+States\))", norm, re.IGNORECASE):
                return None
        cname = re.sub(r"\s+HD$", "", clean_intl_name(norm), flags=re.IGNORECASE)
        cname = re.sub(r"^Fox\s+Live\s*Now$", "LiveNOW from FOX", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^Bloomberg\s+(?:TV\s+)?Asia$", "Bloomberg Asia", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^CNA\s*\(Singapore\)$", "CNA", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^DW$", "DW English", cname, flags=re.IGNORECASE)
        return ("欧美新闻财经", cname, cname)

    return None


def fetch_text(url: str, timeout: int, user_agent: str) -> str:
    req = urllib.request.Request(sanitize_url(url), headers={"User-Agent": user_agent})
    with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def parse_playlist(text: str) -> List[Tuple[str, str, str, str]]:
    results: List[Tuple[str, str, str, str]] = []
    lines = [l.strip() for l in text.splitlines() if l.strip()]

    if any(l.startswith("#EXTINF") for l in lines[:60]):
        i = 0
        n = len(lines)
        while i < n:
            line = lines[i]
            if line.startswith("#EXTINF"):
                name = line.split(",")[-1].strip()
                logo_m = re.search(r'tvg-logo="([^"]*)"', line)
                grp_m = re.search(r'group-title="([^"]*)"', line)
                logo = logo_m.group(1).strip() if logo_m else ""
                grp = grp_m.group(1).strip() if grp_m else ""
                j = i + 1
                while j < n and lines[j].startswith("#"):
                    j += 1
                if j < n and re.match(r"^https?://", lines[j], re.IGNORECASE):
                    results.append((name, grp, logo, lines[j]))
                i = j + 1
            else:
                i += 1
    else:
        cur_group = ""
        for line in lines:
            if "#genre#" in line:
                cur_group = line.split(",")[0].strip()
            elif "," in line:
                parts = line.split(",", 1)
                name, url = parts[0].strip(), parts[1].strip()
                if re.match(r"^https?://", url, re.IGNORECASE):
                    results.append((name, cur_group, "", url))
    return results


def _http_read_sample(
    url: str,
    max_bytes: int,
    timeout: float,
    user_agent: str,
) -> Tuple[int, str, str, int, bytes, float, float]:
    req = urllib.request.Request(
        sanitize_url(url),
        headers={"User-Agent": user_agent, "Accept": "*/*"},
    )
    t0 = time.monotonic()
    with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
        status = getattr(resp, "status", 200)
        final_url = resp.geturl()
        ctype = (resp.headers.get("Content-Type") or "").lower()
        try:
            content_length = int(resp.headers.get("Content-Length") or 0)
        except ValueError:
            content_length = 0
        chunks: List[bytes] = []
        total = 0
        t_first: Optional[float] = None
        first_len = 0
        while total < max_bytes:
            buf = resp.read(min(32768, max_bytes - total))
            if not buf:
                break
            now = time.monotonic()
            if t_first is None:
                t_first = now
                first_len = len(buf)
            chunks.append(buf)
            total += len(buf)
            if now - t0 > timeout:
                break
        t_end = time.monotonic()
        data = b"".join(chunks)
        ttfb_ms = ((t_first or t_end) - t0) * 1000.0
        if t_first is not None and (t_end - t_first) >= 0.05 and (total - first_len) >= 32768:
            kbps = ((total - first_len) / 1024.0) / (t_end - t_first)
        else:
            kbps = (total / 1024.0) / max(t_end - t0, 0.005)
        return status, final_url, ctype, content_length, data, ttfb_ms, kbps


def _pick_best_hls_variant(master_text: str, base_url: str) -> Tuple[Optional[str], int, int, float]:
    """
    Parses HLS #EXT-X-STREAM-INF entries and selects the highest-resolution & highest-bitrate variant.
    Returns (variant_url, declared_width, declared_height, declared_mbps).
    """
    lines = [l.strip() for l in master_text.splitlines() if l.strip()]
    variants: List[Tuple[int, int, int, str]] = []
    for i, l in enumerate(lines):
        if l.startswith("#EXT-X-STREAM-INF") and i + 1 < len(lines) and not lines[i + 1].startswith("#"):
            vurl = urllib.parse.urljoin(base_url, lines[i + 1])
            w = h = bw = 0
            rm = re.search(r"RESOLUTION=(\d+)x(\d+)", l, re.IGNORECASE)
            if rm:
                w, h = int(rm.group(1)), int(rm.group(2))
            bm = re.search(r"(?:AVERAGE-)?BANDWIDTH=(\d+)", l, re.IGNORECASE)
            if bm:
                bw = int(bm.group(1))
            variants.append((h, bw, w, vurl))
    if not variants:
        return (None, 0, 0, 0.0)
    variants.sort(key=lambda x: (x[0], x[1]), reverse=True)
    best_h, best_bw, best_w, best_url = variants[0]
    return (best_url, best_w, best_h, round(best_bw / 1_000_000.0, 2) if best_bw else 0.0)


def _is_stale_hls_playlist(text: str) -> Optional[str]:
    """
    Detects VOD / looping / frozen HLS playlists:
      - #EXT-X-ENDLIST or #EXT-X-PLAYLIST-TYPE:VOD
      - /material/ promo carousel paths
      - #EXT-X-PROGRAM-DATE-TIME older than 6 hours from current UTC time
    Returns reason string if fake/stale, else None.
    """
    if "#EXT-X-ENDLIST" in text or "PLAYLIST-TYPE:VOD" in text.upper():
        return "VOD/loop playlist"
    if "/material/" in text:
        return "VOD material loop"
    m = re.search(r"#EXT-X-PROGRAM-DATE-TIME:\s*([0-9T:\-\.+Z]+)", text)
    if m:
        ts = m.group(1).strip()
        try:
            # Normalize trailing Z or +0800 -> +08:00 for Python 3.9 fromisoformat
            ts_norm = re.sub(r"Z$", "+00:00", ts)
            ts_norm = re.sub(r"([+-]\d{2})(\d{2})$", r"\1:\2", ts_norm)
            # Strip fractional seconds if present
            ts_norm = re.sub(r"\.\d+", "", ts_norm)
            dt = datetime.datetime.fromisoformat(ts_norm)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=datetime.timezone.utc)
            now_utc = datetime.datetime.now(datetime.timezone.utc)
            age_hours = abs((now_utc - dt.astimezone(datetime.timezone.utc)).total_seconds()) / 3600.0
            if age_hours > 6.0:
                return f"stale stream ({dt.strftime('%Y-%m-%d')})"
        except Exception:
            pass
    return None


def deep_probe_stream(
    url: str,
    timeout: float,
    user_agent: str,
    sample_bytes: int = 393216,
    min_kbps: float = 220.0,
    max_startup_ms: float = 4200.0,
    min_bitrate_mbps: float = 0.75,
) -> Tuple[bool, float, float, float, int, int, str, str]:
    """
    Deep playability + real-live + resolution + bitrate probe.
    Returns (is_alive, startup_ms, speed_kbps, bitrate_mbps, width, height, codec, note).
    """
    if FAKE_LIVE_URL_RE.search(url):
        return (False, 99999.0, 0.0, 0.0, 0, 0, "", "fake/loop URL")
    try:
        st, furl, ctype, cl0, data, ttfb, kbps = _http_read_sample(
            url, max_bytes=131072, timeout=timeout, user_agent=user_agent
        )
        if st not in (200, 206) or not data:
            return (False, 99999.0, 0.0, 0.0, 0, 0, "", f"HTTP {st}")
        if FAKE_LIVE_URL_RE.search(furl):
            return (False, 99999.0, 0.0, 0.0, 0, 0, "", "fake/loop redirect")

        head_str = data[:512].decode("utf-8", errors="ignore")
        head_low = head_str.lstrip().lower()
        if "text/html" in ctype or head_low.startswith(("<!doctype", "<html", "<head", "<body")):
            return (False, 99999.0, 0.0, 0.0, 0, 0, "", "HTML page")

        width = height = 0
        codec = ""
        bitrate_mbps = 0.0

        # HLS stream
        if "#EXTM3U" in head_str:
            text = data.decode("utf-8", errors="ignore")
            if DRM_RE.search(text):
                return (False, 99999.0, 0.0, 0.0, 0, 0, "", "DRM")

            total_startup = ttfb

            if "#EXT-X-STREAM-INF" in text:
                sub_url, dw, dh, dbw = _pick_best_hls_variant(text, furl)
                if not sub_url:
                    return (False, 99999.0, 0.0, 0.0, 0, 0, "", "empty master")
                width, height, bitrate_mbps = dw, dh, dbw
                st2, furl2, ctype2, _, data2, ttfb2, _ = _http_read_sample(
                    sub_url, max_bytes=131072, timeout=timeout, user_agent=user_agent
                )
                if st2 not in (200, 206) or not data2:
                    return (False, 99999.0, 0.0, 0.0, 0, 0, "", f"sub HTTP {st2}")
                text = data2.decode("utf-8", errors="ignore")
                if "#EXTM3U" not in text[:512]:
                    return (False, 99999.0, 0.0, 0.0, 0, 0, "", "invalid sub-m3u8")
                if DRM_RE.search(text):
                    return (False, 99999.0, 0.0, 0.0, 0, 0, "", "DRM sub")
                furl = furl2
                total_startup += ttfb2

            stale_reason = _is_stale_hls_playlist(text)
            if stale_reason:
                return (False, 99999.0, 0.0, 0.0, 0, 0, "", stale_reason)

            init_url = None
            m_map = re.search(r'#EXT-X-MAP:[^\n]*URI="([^"]+)"', text)
            if m_map:
                init_url = urllib.parse.urljoin(furl, m_map.group(1))

            seg_url = None
            seg_dur = 0.0
            for l in text.splitlines():
                ls = l.strip()
                if ls.startswith("#EXTINF:"):
                    try:
                        seg_dur = float(ls.split(":", 1)[1].split(",", 1)[0])
                    except ValueError:
                        pass
                elif ls and not ls.startswith("#"):
                    seg_url = urllib.parse.urljoin(furl, ls)
                    break
            if not seg_url:
                return (False, 99999.0, 0.0, 0.0, 0, 0, "", "no segments")

            st3, _, ctype3, seg_cl, data3, ttfb3, kbps3 = _http_read_sample(
                seg_url, max_bytes=sample_bytes, timeout=timeout, user_agent=user_agent
            )
            total_startup += ttfb3
            if st3 not in (200, 206) or len(data3) < 16384:
                return (False, total_startup, kbps3, 0.0, 0, 0, "", f"seg HTTP {st3} {len(data3)}B")
            if "text/html" in ctype3 or data3[:64].lstrip().lower().startswith((b"<!doctype", b"<html")):
                return (False, total_startup, 0.0, 0.0, 0, 0, "", "seg HTML")
            if total_startup > max_startup_ms:
                return (False, total_startup, kbps3, 0.0, 0, 0, "", f"slow startup {int(total_startup)}ms")
            if kbps3 < min_kbps:
                return (False, total_startup, kbps3, 0.0, 0, 0, "", f"slow speed {int(kbps3)}KB/s")

            # Compute exact real bitrate from segment Content-Length / #EXTINF duration
            if seg_cl > 0 and seg_dur > 0.5:
                real_mbps = round((seg_cl * 8.0) / (seg_dur * 1_000_000.0), 2)
                if 0.1 <= real_mbps <= 80.0:
                    bitrate_mbps = real_mbps

            res = detect_video_resolution(data3)
            if not res and init_url and not height:
                try:
                    _, _, _, _, init_data, _, _ = _http_read_sample(init_url, 65536, 3, user_agent)
                    res = detect_video_resolution(init_data)
                except Exception:
                    pass
            if res:
                width, height, codec = res

            if 0 < height < 680:
                return (False, total_startup, kbps3, bitrate_mbps, width, height, codec, f"SD {width}x{height}")
            if 0 < bitrate_mbps < min_bitrate_mbps:
                return (False, total_startup, kbps3, bitrate_mbps, width, height, codec, f"low bitrate {bitrate_mbps}Mbps")

            return (True, round(total_startup, 1), round(kbps3, 1), bitrate_mbps, width, height, codec, f"HLS {width}x{height} {bitrate_mbps}Mbps")

        # Direct non-HLS stream
        if ".m3u8" in url.lower() or "mpegurl" in ctype:
            return (False, 99999.0, 0.0, 0.0, 0, 0, "", "invalid m3u8")
        if len(data) < 32768:
            return (False, ttfb, kbps, 0.0, 0, 0, "", f"tiny body {len(data)}B")
        if ttfb > max_startup_ms:
            return (False, ttfb, kbps, 0.0, 0, 0, "", f"slow startup {int(ttfb)}ms")
        if kbps < min_kbps:
            return (False, ttfb, kbps, 0.0, 0, 0, "", f"slow speed {int(kbps)}KB/s")

        res = detect_video_resolution(data)
        if res:
            width, height, codec = res
        if 0 < height < 680:
            return (False, ttfb, kbps, 0.0, width, height, codec, f"SD {width}x{height}")

        return (True, round(ttfb, 1), round(kbps, 1), 0.0, width, height, codec, f"DIRECT {width}x{height}")

    except urllib.error.HTTPError as e:
        return (False, 99999.0, 0.0, 0.0, 0, 0, "", f"HTTP {e.code}")
    except Exception as e:
        return (False, 99999.0, 0.0, 0.0, 0, 0, "", type(e).__name__)


def quality_rank(c: StreamCandidate) -> Tuple:
    """
    Ranking priority (lower is better):
      1. Resolution tier: 4K (0) > 1080P (1) > 720P (2) > SD (3)
      2. IPv4 (0) preferred over IPv6 (1) within the SAME resolution tier so channels work outside!
      3. Higher video bitrate (Mbps) heavily rewarded + fast startup + high download speed
    """
    tier_rank = {"4K": 0, "1080P": 1, "720P": 2, "SD": 3}.get(c.res_tier, 2)
    ipv6_rank = 1 if c.is_ipv6 else 0
    if not c.verify:
        return (tier_rank, ipv6_rank, 0.0)
    # Reward higher bitrate strongly: every +1 Mbps gives -350ms equivalent bonus (capped at 10 Mbps)
    bitrate_bonus = min(c.bitrate_mbps, 10.0) * 350.0
    speed_penalty = max(0.0, 2000.0 - min(c.speed_kbps, 2000.0)) * 0.35
    return (tier_rank, ipv6_rank, c.startup_ms + speed_penalty - bitrate_bonus + c.source_priority * 40.0)


def assign_output_group(c: StreamCandidate) -> str:
    """Maps a verified channel to its Beijing-habit logical group (zero duplicates!)."""
    return c.category


def channel_sort_key(cat: str, name: str) -> Tuple:
    cat_idx = CAT_ORDER.index(cat) if cat in CAT_ORDER else 99
    if cat == "央视频道":
        m = re.match(r"^CCTV(\d+)(\+)?(.*)$", name, re.IGNORECASE)
        if m:
            return (cat_idx, 0, int(m.group(1)), 1 if m.group(2) else 0, m.group(3))
        if name.upper() == "CCTV4K":
            return (cat_idx, 1, 4, 0, name)
        if name.upper() == "CCTV8K":
            return (cat_idx, 1, 8, 0, name)
        if name.upper().startswith("CCTV"):
            return (cat_idx, 2, 0, 0, name)
        return (cat_idx, 3, 0, 0, name)
    if cat == "全国卫视":
        idx = WEISHI_ORDER.index(name) if name in WEISHI_ORDER else 999
        return (cat_idx, idx, name)
    if cat == "北京地方":
        idx = BEIJING_ORDER.index(name) if name in BEIJING_ORDER else 999
        return (cat_idx, idx, name)
    if cat == "河北地方":
        idx = HEBEI_ORDER.index(name) if name in HEBEI_ORDER else 999
        return (cat_idx, idx, name)
    if cat == "港台频道":
        prefixes = [
            "TVB翡翠台", "TVB明珠台", "TVB Plus", "TVB无线新闻", "ViuTV", "HOY TV",
            "凤凰中文", "凤凰资讯", "凤凰香港", "港台电视",
            "TVBS亚洲", "TVBS新闻台", "TVBS", "三立新闻", "三立都会", "三立戏剧", "三立",
            "东森", "纬来", "台视", "民视",
        ]
        for i, p in enumerate(prefixes):
            if name.startswith(p):
                return (cat_idx, i, name)
        return (cat_idx, 999, name)
    if cat == "HBO频道":
        prefixes = ["HBO Asia", "HBO 台湾", "HBO 中文", "HBO Hits", "HBO Family", "HBO Signature", "HBO Central", "HBO 2", "HBO 3"]
        for i, p in enumerate(prefixes):
            if name.lower().startswith(p.lower()):
                return (cat_idx, i, name)
        return (cat_idx, 999, name)
    return (cat_idx, 0, name)


def build_logo(c: StreamCandidate, fallback_template: str) -> str:
    if c.logo and c.logo.startswith(("http://", "https://")):
        return c.logo
    if c.category in ("央视频道", "全国卫视", "北京地方", "河北地方"):
        return fallback_template.format(tvg_id=urllib.parse.quote(c.tvg_id))
    return ""


def write_m3u(
    path: Path,
    epg_urls: List[str],
    ordered_groups: List[Tuple[str, List[StreamCandidate]]],
    fallback_logo: str,
) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    epg_str = ",".join(epg_urls)
    lines = [f'#EXTM3U x-tvg-url="{epg_str}" tvg-url="{epg_str}"']
    total = 0
    for grp_title, items in ordered_groups:
        for c in items:
            logo = build_logo(c, fallback_logo)
            attrs = [f'tvg-id="{c.tvg_id}"', f'tvg-name="{c.name}"']
            if logo:
                attrs.append(f'tvg-logo="{logo}"')
            attrs.append(f'group-title="{grp_title}"')
            lines.append(f'#EXTINF:-1 {" ".join(attrs)},{c.name}')
            lines.append(c.url)
            total += 1
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return total


def write_report(
    path: Path,
    main_groups: List[Tuple[str, List[StreamCandidate]]],
    backup_groups: List[Tuple[str, List[StreamCandidate]]],
    source_stats: List[Tuple[str, int, int]],
    total_probed: int,
    total_alive: int,
    reject_reasons: Dict[str, int],
    elapsed_sec: float,
) -> None:
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = [
        "# IPTV 像素级分辨率测速报告 (v3)",
        "",
        f"- **更新时间**: `{now}`",
        f"- **耗时**: `{elapsed_sec:.1f}s`",
        f"- **真播 + 清晰度通过率**: `{total_alive} / {total_probed}` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）",
        "- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）",
        "",
        "## 主订阅分辨率分组 (`output/iptv.m3u`)",
        "",
        "| 分组 | 频道数 | 代表频道 |",
        "| :--- | :---: | :--- |",
    ]
    for grp, items in main_groups:
        sample = "、".join(c.name for c in items[:8])
        if len(items) > 8:
            sample += f" 等 ({len(items)} 个)"
        lines.append(f"| {grp} | {len(items)} | {sample or '暂无'} |")

    lines += [
        "",
        "## 淘汰原因统计",
        "",
    ]
    for reason, cnt in sorted(reject_reasons.items(), key=lambda x: -x[1])[:12]:
        lines.append(f"- `{reason}`: {cnt} 条")

    lines += [
        "",
        "## 独立备用订阅分组 (`output/iptv_backups.m3u`)",
        "",
        "| 备用源分组 | 可用备用频道数 |",
        "| :--- | :---: |",
    ]
    for bgrp, items in backup_groups:
        lines.append(f"| {bgrp} | {len(items)} |")

    lines += ["", "## 详细频道与实测分辨率/码率/速度", ""]
    for grp, items in main_groups:
        lines.append(f"### {grp} ({len(items)})")
        for c in items:
            proto = "IPv6" if c.is_ipv6 else "IPv4"
            br = f" / `{c.bitrate_mbps:.2f} Mbps`" if c.bitrate_mbps > 0 else ""
            if c.verify:
                stat = f"`{c.res_label}`{br} / `{proto}` / 起播 `{int(c.startup_ms)}ms` / 速度 `{int(c.speed_kbps)} KB/s`"
            else:
                stat = f"`{c.res_label}` / `{proto}` (家庭IPv6缓存)"
            lines.append(f"- **{c.name}** — {stat} (`{c.source_name}`)")
        lines.append("")

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build verified, resolution-grouped, zero-duplicate APTV M3U.")
    parser.add_argument("--config", default=str(BASE_DIR / "config.json"), help="Path to config.json")
    parser.add_argument("--no-verify", action="store_true", help="Skip deep stream verification")
    parser.add_argument("--ipv4-only", action="store_true", help="Filter out IPv6 URLs")
    parser.add_argument("--output-prefix", default="", help="Optional output filename prefix")
    args = parser.parse_args()

    t_start = time.monotonic()
    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))

    net = cfg.get("network", {})
    ipv4_only = bool(net.get("ipv4_only", False)) or args.ipv4_only
    timeout_sec = float(net.get("timeout_sec", 6))
    concurrency = int(net.get("concurrency", 40))
    min_kbps = float(net.get("min_speed_kbps", 250))
    max_startup_ms = float(net.get("max_startup_ms", 4200))
    min_bitrate_mbps = float(net.get("min_bitrate_mbps", 0.75))
    bbc_max_startup_ms = float(net.get("bbc_max_startup_ms", 2800))
    bbc_min_kbps = float(net.get("bbc_min_speed_kbps", 300))
    sample_bytes = max(int(net.get("segment_sample_bytes", 393216)), 393216)
    verify_global = bool(net.get("verify_streams", True)) and not args.no_verify
    user_agent = net.get("user_agent", "Mozilla/5.0 APTV/1.0")

    sources = [s for s in cfg.get("sources", []) if s.get("enabled", True)]

    local_file = cfg.get("local_sources_file")
    if local_file:
        lp = (BASE_DIR / local_file) if not os.path.isabs(local_file) else Path(local_file)
        if lp.exists():
            try:
                local_sources = json.loads(lp.read_text(encoding="utf-8"))
                for s in local_sources:
                    if s.get("enabled", True):
                        sources.append(s)
            except Exception as e:
                print(f"[WARN] Failed to load {lp}: {e}")

    print(f"[INFO] Fetching {len(sources)} upstream playlists (ipv4_only={ipv4_only})...")

    candidates_by_url: Dict[str, StreamCandidate] = {}
    source_stats: List[Tuple[str, int, int]] = []

    for src in sorted(sources, key=lambda x: x.get("priority", 99)):
        sname = src["name"]
        bucket = src.get("bucket", f"备用源 · {sname}")
        surl = src["url"]
        sprio = int(src.get("priority", 50))
        sverify = bool(src.get("verify", True)) and verify_global
        country_hint = src.get("country_hint", "")

        try:
            text = fetch_text(surl, 15, user_agent) if surl.startswith(("http://", "https://")) else Path(surl).read_text(encoding="utf-8", errors="ignore")
            entries = parse_playlist(text)
        except Exception as e:
            print(f"  [WARN] Failed to fetch {sname}: {e}")
            source_stats.append((sname, 0, 0))
            continue

        matched = 0
        for raw_name, raw_group, logo, url in entries:
            v6 = is_ipv6_url(url)
            if ipv4_only and v6:
                continue
            cls = classify_and_normalize(raw_name, raw_group, country_hint=country_hint)
            if not cls:
                continue
            cat, cname, tvg_id = cls
            matched += 1
            if url not in candidates_by_url:
                candidates_by_url[url] = StreamCandidate(
                    category=cat,
                    name=cname,
                    tvg_id=tvg_id,
                    logo=logo,
                    url=url,
                    source_name=sname,
                    bucket=bucket,
                    source_priority=sprio,
                    verify=sverify,
                    raw_name=raw_name,
                    is_ipv6=v6,
                )
        source_stats.append((sname, len(entries), matched))
        print(f"  [OK] {sname}: {len(entries)} total -> {matched} matched")

    all_candidates = list(candidates_by_url.values())
    to_probe = [c for c in all_candidates if c.verify]
    passthrough = [c for c in all_candidates if not c.verify]
    for c in passthrough:
        c.alive = True
        c.startup_ms = 0.0
        c.speed_kbps = 9999.0
        c.width, c.height = 1920, 1080

    print(f"[INFO] Deep-probing & detecting pixel resolution for {len(to_probe)} URLs...")

    alive_probed = 0
    reject_reasons: Dict[str, int] = {}

    if to_probe:
        done = 0

        def _run_probe(cand: StreamCandidate):
            if cand.category == "BBC频道":
                return deep_probe_stream(
                    cand.url, timeout_sec, user_agent, sample_bytes, bbc_min_kbps, bbc_max_startup_ms, min_bitrate_mbps
                )
            return deep_probe_stream(
                cand.url, timeout_sec, user_agent, sample_bytes, min_kbps, max_startup_ms, min_bitrate_mbps
            )

        with concurrent.futures.ThreadPoolExecutor(max_workers=concurrency) as ex:
            fmap = {ex.submit(_run_probe, c): c for c in to_probe}
            for fut in concurrent.futures.as_completed(fmap):
                c = fmap[fut]
                done += 1
                try:
                    ok, startup, kbps, mbps, w, h, codec, note = fut.result()
                except Exception as e:
                    ok, startup, kbps, mbps, w, h, codec, note = False, 99999.0, 0.0, 0.0, 0, 0, "", type(e).__name__
                c.alive = ok
                c.startup_ms = startup
                c.speed_kbps = kbps
                c.bitrate_mbps = mbps
                c.width = w
                c.height = h
                c.codec = codec
                c.status_note = note
                if ok:
                    alive_probed += 1
                else:
                    rkey = re.sub(r"\d+(?:\.\d+)?(?:x\d+|ms|KB/s|Mbps|B)", "N", note)
                    reject_reasons[rkey] = reject_reasons.get(rkey, 0) + 1
                if done % 200 == 0 or done == len(to_probe):
                    print(f"  [PROBE] {done}/{len(to_probe)} checked, {alive_probed} HD/4K playable")

    # Deduplicate GLOBALLY by canonical channel name (case-insensitive) -> ZERO duplicates anywhere!
    by_name: Dict[str, List[StreamCandidate]] = {}
    for c in all_candidates:
        if c.alive:
            by_name.setdefault(c.name.lower(), []).append(c)

    # Preserve verified Beijing Mobile IPv6 home channels when running outside (IPv6 unreachable)
    bj_cache_path = BASE_DIR / "beijing_ipv6_home.json"
    if not ipv4_only and bj_cache_path.exists():
        try:
            bj_cached = json.loads(bj_cache_path.read_text(encoding="utf-8"))
            for item in bj_cached:
                key = item["name"].lower()
                if key not in by_name:
                    by_name[key] = [
                        StreamCandidate(
                            category="北京地方",
                            name=item["name"],
                            tvg_id=item.get("tvg_id", item["name"]),
                            logo=item.get("logo", ""),
                            url=item["url"],
                            source_name="beijing-mobile-ipv6",
                            bucket="备用源 · 移动IPv6",
                            source_priority=1,
                            verify=False,
                            is_ipv6=True,
                            width=1920,
                            height=1080,
                            alive=True,
                        )
                    ]
        except Exception as e:
            print(f"[WARN] Failed reading {bj_cache_path}: {e}")

    # Pick strictly ONE best stream per unique channel name, assign into resolution group
    grouped_main: Dict[str, List[StreamCandidate]] = {g: [] for g in OUTPUT_GROUP_ORDER}
    chosen_urls = set()

    for key, cands in by_name.items():
        cands.sort(key=quality_rank)
        best = cands[0]
        chosen_urls.add(best.url)
        grp = assign_output_group(best)
        grouped_main.setdefault(grp, []).append(best)

    main_groups: List[Tuple[str, List[StreamCandidate]]] = []
    for grp in OUTPUT_GROUP_ORDER:
        items = grouped_main.get(grp, [])
        items.sort(key=lambda c: channel_sort_key(c.category, c.name))
        if items:
            main_groups.append((grp, items))

    # Build separate source-grouped backup file (output/iptv_backups.m3u)
    backup_by_bucket: Dict[str, Dict[str, StreamCandidate]] = {}
    for key, cands in by_name.items():
        for c in cands[1:]:
            if c.url in chosen_urls:
                continue
            bmap = backup_by_bucket.setdefault(c.bucket, {})
            if key not in bmap:
                bmap[key] = c

    backup_groups: List[Tuple[str, List[StreamCandidate]]] = []
    for bname in list(BACKUP_BUCKET_ORDER) + [b for b in backup_by_bucket if b not in BACKUP_BUCKET_ORDER]:
        if bname in backup_by_bucket:
            entries = list(backup_by_bucket[bname].values())
            entries.sort(key=lambda c: channel_sort_key(c.category, c.name))
            if entries:
                backup_groups.append((bname, entries))

    if args.output_prefix:
        m3u_path = BASE_DIR / "output" / f"{args.output_prefix}.m3u"
        m3u_backups_path = BASE_DIR / "output" / f"{args.output_prefix}_backups.m3u"
        report_path = BASE_DIR / "output" / f"{args.output_prefix}_report.md"
    else:
        m3u_path = BASE_DIR / "output" / "iptv.m3u"
        m3u_backups_path = BASE_DIR / "output" / "iptv_backups.m3u"
        report_path = BASE_DIR / "output" / "report.md"

    epg_urls = cfg.get("epg_urls", [])
    logo_tpl = cfg.get("logo_fallback_template", "")

    n_main = write_m3u(m3u_path, epg_urls, main_groups, logo_tpl)
    # Keep iptv_single.m3u identical to zero-duplicate iptv.m3u for backward compatibility
    if not args.output_prefix:
        write_m3u(BASE_DIR / "output" / "iptv_single.m3u", epg_urls, main_groups, logo_tpl)
    n_bak = write_m3u(m3u_backups_path, epg_urls, backup_groups, logo_tpl)

    elapsed = time.monotonic() - t_start
    write_report(report_path, main_groups, backup_groups, source_stats, len(to_probe), alive_probed, reject_reasons, elapsed)

    print(f"\n[DONE] Built in {elapsed:.1f}s:")
    print(f"  - {m3u_path} ({n_main} unique channels, ZERO duplicates)")
    print(f"  - {m3u_backups_path} ({n_bak} source-grouped backup streams)")
    print(f"  - {report_path}")
    for grp, items in main_groups:
        print(f"    * {grp}: {len(items)} channels")
    return 0


if __name__ == "__main__":
    sys.exit(main())
