#!/usr/bin/env python3
"""
Custom IPTV M3U Aggregator & Deep Segment Verifier for APTV (v2).
Zero third-party dependencies (Python 3.9+ stdlib only).

Features:
  - Deep HLS playability verification: follows master -> media playlist -> real video segment,
    rejects DRM, HTML error pages, dead segments, slow startup, and low-throughput streams.
  - Strictly ONE fastest verified stream per channel in each curated primary group (no duplicates!).
  - Backup verified streams organized into separate groups by upstream source ("备用源 · ...").
  - Curated groups: 国内4K, 北京地方, 央视频道, 全国卫视, 港台频道, BBC频道, HBO频道,
    欧美新闻与财经, 日本频道, 韩国频道.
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

GROUP_ORDER = [
    "国内4K",
    "北京地方",
    "央视频道",
    "全国卫视",
    "港台频道",
    "BBC频道",
    "HBO频道",
    "欧美新闻与财经",
    "日本频道",
    "韩国频道",
]

BACKUP_BUCKET_ORDER = [
    "备用源 · 移动IPv6",
    "备用源 · 国内公网(vbskycn)",
    "备用源 · 国内公网(suxuang)",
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

DOMESTIC_4K_ORDER = [
    "CCTV4K",
    "CCTV8K",
    "北京卫视4K",
    "北京4K超清",
    "BRTV纪实科教8K",
    "湖南卫视4K",
    "浙江卫视4K",
    "江苏卫视4K",
    "东方卫视4K",
    "广东卫视4K",
    "深圳卫视4K",
    "山东卫视4K",
    "四川卫视4K",
    "华数4K",
    "爱上4K",
    "欢笑剧场4K",
    "纯享4K",
    "南国都市4K",
    "河北4K",
    "苏州4K",
]

WEISHI_ORDER = [
    "北京卫视", "湖南卫视", "浙江卫视", "江苏卫视", "东方卫视",
    "深圳卫视", "广东卫视", "山东卫视", "安徽卫视", "天津卫视",
    "湖北卫视", "黑龙江卫视", "辽宁卫视", "四川卫视", "河南卫视",
    "江西卫视", "河北卫视", "重庆卫视", "东南卫视", "云南卫视",
    "贵州卫视", "广西卫视", "山西卫视", "陕西卫视", "吉林卫视",
    "内蒙古卫视", "宁夏卫视", "青海卫视", "甘肃卫视", "新疆卫视",
    "西藏卫视", "海南卫视", "旅游卫视", "兵团卫视", "农林卫视",
    "海峡卫视", "大湾区卫视", "三沙卫视", "康巴卫视", "安多卫视",
    "厦门卫视", "延边卫视", "南方卫视", "炫动卡通", "金鹰卡通",
]
WEISHI_SET = set(WEISHI_ORDER)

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

# Curated Western / International News, Finance & Major Networks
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

# Shopping / Spam / Religious filter for JP & KR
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
    group: str
    name: str
    tvg_id: str
    logo: str
    url: str
    source_name: str
    bucket: str
    source_priority: int
    verify: bool
    raw_name: str = ""
    startup_ms: float = 99999.0
    speed_kbps: float = 0.0
    alive: bool = False
    status_note: str = ""


def make_ssl_context() -> ssl.SSLContext:
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    return ctx


SSL_CTX = make_ssl_context()


def is_ipv6_url(url: str) -> bool:
    try:
        parsed = urllib.parse.urlparse(url)
        host = parsed.hostname or ""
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
    s = unicodedata.normalize("NFKC", raw).strip()
    return re.sub(r"\s+", " ", s)


def strip_noise(name: str) -> str:
    s = NOISE_RE.sub("", name)
    s = re.sub(r"[\s\-_]+$", "", s)
    s = re.sub(r"^[\s\-_]+", "", s)
    s = re.sub(r"\s{2,}", " ", s)
    return s.strip()


def clean_intl_name(raw: str) -> str:
    s = re.sub(r"\s*\((?:2160p|1080p|1080i|720p|576p|576i|540p|480p|400p|360p|352p|SD|HD)\)", "", raw, flags=re.IGNORECASE)
    s = re.sub(r"\s*\[[^\]]*\]", "", s)
    # Strip Free-TV-IPTV trailing flags like " G", " S", " Y"
    s = re.sub(r"\s+[GSY]$", "", s)
    s = re.sub(r"\s{2,}", " ", s).strip()
    return s


def classify_and_normalize(
    raw_name: str,
    raw_group: str = "",
    country_hint: str = "",
) -> Optional[Tuple[str, str, str]]:
    """
    Returns (group, canonical_name, tvg_id) or None if not in target categories.
    """
    norm = clean_display_name(raw_name)
    low = norm.lower()

    # Reject announcements / audio / radio / shopping
    if any(bad in norm for bad in ("公告", "授权IP", "有效期", "封禁", "微信", "Q群", "更新时间", "失效", "春晚")):
        return None
    if re.search(r"\b(radio|fm\s*\d|am\s*\d|广播|音乐广播)\b", low):
        return None

    # 1. 国内4K / 8K 专区 (Chinese 4K/8K channels)
    if re.search(r"(4K|8K)", norm, re.IGNORECASE):
        # Skip non-Chinese foreign 4K spam like 4Kids / 4Kurd / Travel Mix 4K / M3U World 4K
        if re.search(r"^(?:CCTV|中央)[-\s]*(4K|8K)\b", norm, re.IGNORECASE):
            m4k = re.search(r"(4K|8K)", norm, re.IGNORECASE)
            cname = f"CCTV{m4k.group(1).upper()}"
            return ("国内4K", cname, cname)
        if re.search(r"[\u4e00-\u9fff]", norm) and not HKTW_PATTERNS.search(norm) and "咪咕" not in norm:
            # Chinese domestic 4K/8K channel!
            base = strip_noise(norm).replace(" ", "")
            # Normalize Beijing 4K / 8K
            if "纪实科教" in base and "8K" in base.upper():
                return ("国内4K", "BRTV纪实科教8K", "BRTV纪实科教8K")
            if "北京卫视" in base and "4K" in base.upper():
                return ("国内4K", "北京卫视4K", "北京卫视4K")
            if "北京" in base and "4K" in base.upper():
                return ("国内4K", "北京4K超清", "北京4K超清")
            # Normalize provincial 4K satellite channels
            for ws in WEISHI_ORDER:
                if ws in base:
                    cname = f"{ws}4K"
                    return ("国内4K", cname, cname)
            # Other domestic 4K channels (华数4K, 爱上4K, 欢笑剧场4K, 纯享4K, 南国都市4K, 河北4K, 苏州4K)
            if re.search(r"(华数|爱上|欢笑|纯享|南国|河北|苏州|咪咕|求索|百视通|睛彩)", base):
                base = re.sub(r"4k", "4K", base, flags=re.IGNORECASE)
                base = re.sub(r"8k", "8K", base, flags=re.IGNORECASE)
                return ("国内4K", base, base)

    # 2. HBO 频道
    if re.search(r"\bhbo\b", low):
        cname = clean_intl_name(norm)
        if not cname:
            cname = "HBO"
        return ("HBO频道", cname, cname)

    # 3. BBC 频道 (skip BBC Red Button 2..24 and BBC local micro-regional spam)
    if re.search(r"\b(bbc|cbbc|cbeebies)\b", low):
        if re.search(r"red button\s*(?:[2-9]|\d{2})", low):
            return None
        if re.search(r"\b(pashto|persian|arabic|urdu)\b", low):
            return None
        cname = clean_intl_name(norm)
        # Normalize minor suffix differences like "BBC Two HD" -> "BBC Two"
        cname = re.sub(r"\s+HD$", "", cname, flags=re.IGNORECASE)
        return ("BBC频道", cname, cname)

    # 4. 北京地方频道 (require CJK after BRTV/BTV/北京, excluding 北京卫视)
    if re.match(r"^(?:BRTV|BTV|北京)[-\s]*[\u4e00-\u9fff]", norm, re.IGNORECASE) and "卫视" not in norm:
        base = strip_noise(norm)
        if re.search(r"体育休闲", base):
            return ("北京地方", "BRTV体育休闲", "BRTV体育休闲")
        if re.search(r"冬奥纪实", base):
            return ("北京地方", "BRTV冬奥纪实", "BRTV冬奥纪实")
        if re.search(r"纪实科教", base):
            return ("北京地方", "BRTV纪实科教", "BRTV纪实科教")
        if re.search(r"科教", base):
            return ("北京地方", "BRTV科教", "BRTV科教")
        if re.search(r"文艺", base):
            return ("北京地方", "BRTV文艺", "BRTV文艺")
        if re.search(r"影视", base):
            return ("北京地方", "BRTV影视", "BRTV影视")
        if re.search(r"财经", base):
            return ("北京地方", "BRTV财经", "BRTV财经")
        if re.search(r"生活", base):
            return ("北京地方", "BRTV生活", "BRTV生活")
        if re.search(r"青年", base):
            return ("北京地方", "BRTV青年", "BRTV青年")
        if re.search(r"新闻", base):
            return ("北京地方", "BRTV新闻", "BRTV新闻")
        if re.search(r"卡酷", base):
            return ("北京地方", "BRTV卡酷少儿", "BRTV卡酷少儿")
        if re.search(r"国际", base):
            return ("北京地方", "BRTV国际", "BRTV国际")
        base = re.sub(r"^(?:BTV|北京)[-\s]*", "BRTV", base, flags=re.IGNORECASE)
        base = re.sub(r"频道$", "", base)
        return ("北京地方", base, base)

    # 5. 央视频道 (CCTV & CGTN)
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
            return ("国内4K", f"CCTV{num}", f"CCTV{num}")
        elif sub and num == "4" and sub in ("欧洲", "美洲"):
            cname = f"CCTV4{sub}"
        else:
            cname = f"CCTV{num}"
        return ("央视频道", cname, cname)

    if re.match(r"^CCTV[-\s]*(?:风云|第一剧场|怀旧剧场|高尔夫|世界地理|兵器|女性|台球|文化|卫生|电视指南|老故事|发现之旅|中学生|央视)", norm, re.IGNORECASE):
        cname = strip_noise(norm).replace("-", "").replace(" ", "")
        return ("央视频道", cname, cname)

    if re.match(r"^CGTN\b", norm, re.IGNORECASE):
        cname = clean_intl_name(norm)
        return ("央视频道", cname, cname)

    # 6. 港台频道 (BEFORE 全国卫视 so 凤凰卫视/星空卫视 go here)
    if HKTW_PATTERNS.search(norm) and not MAINLAND_FALSE_HKTW.search(norm):
        if re.search(r"vietnam", low):
            return None
        cname = strip_noise(norm)
        cname = re.sub(r"\s+[GSY]$", "", cname)
        cname = re.sub(r"^TVB\s*翡翠台.*$", "TVB翡翠台", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^翡翠台(?:\s*4K)?$", "TVB翡翠台", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^TVB\s*明珠台.*$", "TVB明珠台", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^明珠台$", "TVB明珠台", cname)
        cname = re.sub(r"^(?:TVB\s*)?无线新闻(?:台)?$", "TVB无线新闻", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^TVB\s*Plus$", "TVB Plus", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^ViuTV\s*$", "ViuTV", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^TVBS[-\s]*Asia$", "TVBS亚洲", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^凤凰(?:卫视)?中文(?:台)?$", "凤凰中文", cname)
        cname = re.sub(r"^凤凰(?:卫视)?资讯(?:台)?$", "凤凰资讯", cname)
        cname = re.sub(r"^凤凰(?:卫视)?香港(?:台)?$", "凤凰香港", cname)
        cname = re.sub(r"^RTHK\s*TV\s*(\d+)$", r"港台电视\1", cname, flags=re.IGNORECASE)
        return ("港台频道", cname, cname)

    # 7. 全国卫视
    if "卫视" in norm or "卡通" in norm:
        cname = strip_noise(norm)
        cname = re.sub(r"\s+", "", cname)
        cname_no_4k = re.sub(r"4K$", "", cname, flags=re.IGNORECASE)
        if cname in WEISHI_SET:
            return ("全国卫视", cname, cname)
        if cname_no_4k in WEISHI_SET:
            return ("全国卫视", cname_no_4k, cname_no_4k)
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
        cname = re.sub(r"^NHK\s+World[-\s]*Japan$", "NHK World-Japan", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^NHK\s+World$", "NHK World-Japan", cname, flags=re.IGNORECASE)
        return ("日本频道", cname, cname)

    # 9. 韩国频道 (trust country_hint=KR or explicit Korean networks; exclude Middle East MBC & Polish/Chilean TVN)
    if country_hint == "KR" or (country_hint == "" and KR_CHANNEL_RE.search(norm)):
        if JPKR_SPAM_RE.search(norm):
            return None
        if re.match(r"^HL[A-Z]{2}-DTV", norm, re.IGNORECASE):
            return None
        cname = clean_intl_name(norm)
        cname = re.sub(r"\s+HD$", "", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^Arirang(?:\s+TV)?$", "Arirang TV", cname, flags=re.IGNORECASE)
        return ("韩国频道", cname, cname)

    # 10. 欧美新闻与财经 (English-focused CNN, FOX, Bloomberg, CNBC, Sky News, ABC/NBC/CBS, Al Jazeera, Euronews, France 24, DW, Reuters, CNA, PBS, Discovery, NatGeo)
    if WESTERN_NEWS_RE.search(norm):
        if re.search(r"ABC\s+News\s+Live\s+[2-9]|ABC\s+News\s+Live\s+1\d", norm, re.IGNORECASE):
            return None
        if re.search(r"CBS\s+News\s+(?!24/7)", norm, re.IGNORECASE):
            return None
        # Filter out non-English regional editions (Arabic, Hindi, Mongolian, Indonesian, Spanish, Czech, Hungary, Poland, Brazil, Colombia, etc.)
        if re.search(
            r"(العربية|Español|A2\s+CNN|CNN\s+Brasil|CNN\s+Chile|CNN\s+Indonesia|CNN\s+Portugal|CNN\s+Turk|CNN\s+Prima|CNN\s+en\s+Espanol|CNN\s+News\s*18|"
            r"CNBC\s+(?:Arabiya|Awaaz|Bajar|Indonesia|MGL|TV18)|Bloomberg\s+TV\s+Mongolia|"
            r"Sky\s+News\s+Arabia|Al\s+Jazeera\s+(?:Mubasher|Balkans)|"
            r"France\s+24\s+(?:Arabic|French|Spanish|Español)|"
            r"Euronews\s+(?:French|German|Italian|Russian|Spanish|Arabic|Greek|Hungarian|Portuguese|Romanian|Turkish|Albanian|Bulgarian|Serbian)|"
            r"DW\s+(?:Arabic|Deutsch|Espanol|Español)|"
            r"Asharq|Czech|Hungary|Italy|Brazil|Colombia|Latin\s+America|Middle\s+East|FOX\s+Sports\s+(?:Argentina|Mexico)|"
            r"PBS\s+Kids\s+(?:Alaska|Hawaii)|Live\s+Event)",
            norm,
            re.IGNORECASE,
        ):
            return None
        cname = clean_intl_name(norm)
        cname = re.sub(r"\s+HD$", "", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^Fox\s+LiveNow$", "LiveNOW from FOX", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^Bloomberg\s+(?:TV\s+)?Asia$", "Bloomberg Asia", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^CNA\s*\(Singapore\)$", "CNA", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^DW$", "DW English", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^HOY\s+TV$", "HOY TV", cname, flags=re.IGNORECASE)
        return ("欧美新闻与财经", cname, cname)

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
) -> Tuple[int, str, str, bytes, float, float]:
    """
    Fetches up to max_bytes from url.
    Returns (status, final_url, content_type, data, ttfb_ms, stream_kbps).
    stream_kbps measures actual transfer throughput cleanly (excluding TCP/TLS handshake when multi-chunk).
    """
    req = urllib.request.Request(
        sanitize_url(url),
        headers={"User-Agent": user_agent, "Accept": "*/*"},
    )
    t0 = time.monotonic()
    with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
        status = getattr(resp, "status", 200)
        final_url = resp.geturl()
        ctype = (resp.headers.get("Content-Type") or "").lower()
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
        # Compute pure transfer rate after first chunk if multi-chunk and >= 50ms elapsed,
        # otherwise use total time to avoid inflated tiny-chunk rates
        if t_first is not None and (t_end - t_first) >= 0.05 and (total - first_len) >= 32768:
            kbps = ((total - first_len) / 1024.0) / (t_end - t_first)
        else:
            kbps = (total / 1024.0) / max(t_end - t0, 0.005)
        return status, final_url, ctype, data, ttfb_ms, kbps


def deep_probe_stream(
    url: str,
    timeout: float,
    user_agent: str,
    sample_bytes: int = 262144,
    min_kbps: float = 250.0,
    max_startup_ms: float = 3000.0,
) -> Tuple[bool, float, float, str]:
    """
    Deep playability probe:
    - For HLS (.m3u8): follows master -> sub-playlist -> first real media segment,
      checks DRM, downloads real video bytes, measures total startup_ms & speed_kbps.
    - For direct stream: downloads real media bytes, checks non-HTML & speed_kbps.
    Returns (is_alive, startup_ms, speed_kbps, note).
    """
    try:
        st, furl, ctype, data, ttfb, kbps = _http_read_sample(
            url, max_bytes=131072, timeout=timeout, user_agent=user_agent
        )
        if st not in (200, 206) or not data:
            return (False, 99999.0, 0.0, f"HTTP {st}")

        head_str = data[:512].decode("utf-8", errors="ignore")
        head_low = head_str.lstrip().lower()
        if "text/html" in ctype or head_low.startswith(("<!doctype", "<html", "<head", "<body")):
            return (False, 99999.0, 0.0, "HTML page")

        # HLS stream
        if "#EXTM3U" in head_str:
            text = data.decode("utf-8", errors="ignore")
            if DRM_RE.search(text):
                return (False, 99999.0, 0.0, "DRM")

            total_startup = ttfb

            # Follow master playlist -> media sub-playlist
            if "#EXT-X-STREAM-INF" in text:
                sub_url = None
                lines = [l.strip() for l in text.splitlines() if l.strip()]
                for i, l in enumerate(lines):
                    if l.startswith("#EXT-X-STREAM-INF") and i + 1 < len(lines) and not lines[i + 1].startswith("#"):
                        sub_url = urllib.parse.urljoin(furl, lines[i + 1])
                        break
                if not sub_url:
                    return (False, 99999.0, 0.0, "empty master")
                st2, furl2, ctype2, data2, ttfb2, _ = _http_read_sample(
                    sub_url, max_bytes=131072, timeout=timeout, user_agent=user_agent
                )
                if st2 not in (200, 206) or not data2:
                    return (False, 99999.0, 0.0, f"sub HTTP {st2}")
                text = data2.decode("utf-8", errors="ignore")
                if "#EXTM3U" not in text[:512]:
                    return (False, 99999.0, 0.0, "invalid sub-m3u8")
                if DRM_RE.search(text):
                    return (False, 99999.0, 0.0, "DRM sub")
                furl = furl2
                total_startup += ttfb2

            # Pick first real media segment
            seg_url = None
            for l in text.splitlines():
                ls = l.strip()
                if ls and not ls.startswith("#"):
                    seg_url = urllib.parse.urljoin(furl, ls)
                    break
            if not seg_url:
                return (False, 99999.0, 0.0, "no segments")

            st3, _, ctype3, data3, ttfb3, kbps3 = _http_read_sample(
                seg_url, max_bytes=sample_bytes, timeout=timeout, user_agent=user_agent
            )
            total_startup += ttfb3
            if st3 not in (200, 206) or len(data3) < 16384:
                return (False, total_startup, kbps3, f"seg HTTP {st3} {len(data3)}B")
            if "text/html" in ctype3 or data3[:64].lstrip().lower().startswith((b"<!doctype", b"<html")):
                return (False, total_startup, 0.0, "seg HTML")
            if total_startup > max_startup_ms:
                return (False, total_startup, kbps3, f"slow startup {int(total_startup)}ms")
            if kbps3 < min_kbps:
                return (False, total_startup, kbps3, f"slow speed {int(kbps3)}KB/s")

            return (True, round(total_startup, 1), round(kbps3, 1), f"HLS {int(total_startup)}ms {int(kbps3)}KB/s")

        # Direct non-HLS stream (.ts / .flv / raw MPEG-TS)
        if ".m3u8" in url.lower() or "mpegurl" in ctype:
            return (False, 99999.0, 0.0, "invalid m3u8")
        if len(data) < 32768:
            return (False, ttfb, kbps, f"tiny body {len(data)}B")
        if ttfb > max_startup_ms:
            return (False, ttfb, kbps, f"slow startup {int(ttfb)}ms")
        if kbps < min_kbps:
            return (False, ttfb, kbps, f"slow speed {int(kbps)}KB/s")

        return (True, round(ttfb, 1), round(kbps, 1), f"DIRECT {int(ttfb)}ms {int(kbps)}KB/s")

    except urllib.error.HTTPError as e:
        return (False, 99999.0, 0.0, f"HTTP {e.code}")
    except Exception as e:
        return (False, 99999.0, 0.0, type(e).__name__)


def channel_sort_key(group: str, name: str) -> Tuple:
    if group == "国内4K":
        idx = DOMESTIC_4K_ORDER.index(name) if name in DOMESTIC_4K_ORDER else 999
        return (idx, name)
    if group == "北京地方":
        idx = BEIJING_ORDER.index(name) if name in BEIJING_ORDER else 999
        return (idx, name)
    if group == "央视频道":
        m = re.match(r"^CCTV(\d+)(\+)?(.*)$", name, re.IGNORECASE)
        if m:
            return (0, int(m.group(1)), 1 if m.group(2) else 0, m.group(3))
        if name.upper().startswith("CCTV"):
            return (1, 0, 0, name)
        return (2, 0, 0, name)
    if group == "全国卫视":
        idx = WEISHI_ORDER.index(name) if name in WEISHI_ORDER else 999
        return (idx, name)
    if group == "港台频道":
        prefixes = [
            "TVB翡翠台", "TVB明珠台", "TVB Plus", "TVB无线新闻", "ViuTV", "HOY TV",
            "凤凰中文", "凤凰资讯", "凤凰香港", "港台电视", "TVBS", "东森", "中天", "三立", "民视", "纬来",
        ]
        for i, p in enumerate(prefixes):
            if name.startswith(p):
                return (i, name)
        return (999, name)
    if group == "BBC频道":
        prefixes = ["BBC One", "BBC Two", "BBC Three", "BBC Four", "BBC News", "BBC Earth", "BBC Drama", "BBC First", "BBC Food", "BBC Home"]
        for i, p in enumerate(prefixes):
            if name.lower().startswith(p.lower()):
                return (i, name)
        return (999, name)
    if group == "HBO频道":
        prefixes = ["HBO Asia", "HBO (United States)", "HBO Hits", "HBO Family", "HBO Signature", "HBO 2", "HBO 3"]
        for i, p in enumerate(prefixes):
            if name.lower().startswith(p.lower()):
                return (i, name)
        return (999, name)
    if group == "欧美新闻与财经":
        prefixes = ["CNN", "LiveNOW from FOX", "Fox News", "Fox Business", "Fox Weather", "Bloomberg", "CNBC", "Sky News", "ABC News", "NBC News", "CBS News", "Al Jazeera", "Euronews", "France 24", "DW", "Reuters", "CNA"]
        for i, p in enumerate(prefixes):
            if name.lower().startswith(p.lower()):
                return (i, name)
        return (999, name)
    if group == "日本频道":
        prefixes = ["NHK World-Japan", "NHK", "Nippon TV", "Fuji TV", "TV Asahi", "TV Tokyo", "TBS", "CNNj", "Weathernews"]
        for i, p in enumerate(prefixes):
            if name.lower().startswith(p.lower()):
                return (i, name)
        return (999, name)
    if group == "韩国频道":
        prefixes = ["KBS", "MBC", "SBS", "YTN", "Arirang", "EBS", "JTBC", "MBN", "Channel A", "TV Chosun"]
        for i, p in enumerate(prefixes):
            if name.lower().startswith(p.lower()):
                return (i, name)
        return (999, name)
    return (0, name)


def quality_score(c: StreamCandidate) -> Tuple:
    """Lower is better: prefers passthrough, then fast startup + high throughput."""
    if not c.verify:
        return (0, 0.0)
    # Reward high throughput and fast startup
    speed_penalty = max(0.0, 2000.0 - min(c.speed_kbps, 2000.0)) * 0.4
    return (1, c.startup_ms + speed_penalty + c.source_priority * 50.0)


def build_logo(candidate: StreamCandidate, fallback_template: str) -> str:
    if candidate.logo and candidate.logo.startswith(("http://", "https://")):
        return candidate.logo
    if candidate.group in ("国内4K", "央视频道", "全国卫视", "北京地方"):
        encoded = urllib.parse.quote(candidate.tvg_id)
        return fallback_template.format(tvg_id=encoded)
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
            attrs = [
                f'tvg-id="{c.tvg_id}"',
                f'tvg-name="{c.name}"',
            ]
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
    primary_groups: List[Tuple[str, List[StreamCandidate]]],
    backup_groups: List[Tuple[str, List[StreamCandidate]]],
    source_stats: List[Tuple[str, int, int]],
    total_probed: int,
    total_alive: int,
    reject_reasons: Dict[str, int],
    elapsed_sec: float,
) -> None:
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = [
        "# IPTV 深度真播测速构建报告 (v2)",
        "",
        f"- **更新时间**: `{now}`",
        f"- **耗时**: `{elapsed_sec:.1f}s`",
        f"- **切片级真播通过率**: `{total_alive} / {total_probed}` 条候选流（已自动剔除死切片、DRM、慢台）",
        "",
        "## 精选主分组（每频道严格唯一，绝不重复）",
        "",
        "| 主分组 | 可用频道数 | 代表频道 |",
        "| :--- | :---: | :--- |",
    ]
    for grp, items in primary_groups:
        sample = "、".join(c.name for c in items[:8])
        if len(items) > 8:
            sample += f" 等 ({len(items)} 个)"
        lines.append(f"| {grp} | {len(items)} | {sample or '暂无可用高速源'} |")

    lines += [
        "",
        "## 按数据源分组的备用线路（位于 `iptv.m3u` 后半段）",
        "",
        "| 备用源分组 | 可用备用频道数 |",
        "| :--- | :---: |",
    ]
    for bgrp, items in backup_groups:
        lines.append(f"| {bgrp} | {len(items)} |")

    lines += [
        "",
        "## 淘汰原因统计",
        "",
    ]
    for reason, cnt in sorted(reject_reasons.items(), key=lambda x: -x[1])[:12]:
        lines.append(f"- `{reason}`: {cnt} 条")

    lines += [
        "",
        "## 上游源拉取情况",
        "",
        "| 上游源 | 解析总条目 | 匹配目标分类 |",
        "| :--- | :---: | :---: |",
    ]
    for sname, raw_cnt, matched_cnt in source_stats:
        lines.append(f"| {sname} | {raw_cnt} | {matched_cnt} |")

    lines += ["", "## 详细频道与实测速度（主分组最快线路）", ""]
    for grp, items in primary_groups:
        lines.append(f"### {grp} ({len(items)})")
        if not items:
            lines.append("- *暂无满足速度阈值的可用源*")
        else:
            for c in items:
                if c.verify:
                    stat = f"起播 `{int(c.startup_ms)}ms` / 速度 `{int(c.speed_kbps)} KB/s`"
                else:
                    stat = "未测速(直通)"
                lines.append(f"- **{c.name}** — {stat} (`{c.source_name}`)")
        lines.append("")

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build verified, deduplicated APTV M3U subscriptions.")
    parser.add_argument("--config", default=str(BASE_DIR / "config.json"), help="Path to config.json")
    parser.add_argument("--no-verify", action="store_true", help="Skip deep stream verification")
    parser.add_argument("--ipv4-only", action="store_true", help="Filter out IPv6 URLs")
    parser.add_argument("--output-prefix", default="", help="Optional output filename prefix (e.g. iptv_cloud_v4)")
    args = parser.parse_args()

    t_start = time.monotonic()
    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))

    net = cfg.get("network", {})
    ipv4_only = bool(net.get("ipv4_only", False)) or args.ipv4_only
    timeout_sec = float(net.get("timeout_sec", 5))
    concurrency = int(net.get("concurrency", 45))
    min_kbps = float(net.get("min_speed_kbps", 250))
    max_startup_ms = float(net.get("max_startup_ms", 3000))
    bbc_max_startup_ms = float(net.get("bbc_max_startup_ms", 2200))
    bbc_min_kbps = float(net.get("bbc_min_speed_kbps", 350))
    sample_bytes = int(net.get("segment_sample_bytes", 262144))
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
                print(f"[INFO] Loaded {len(local_sources)} entries from {lp.name}")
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
            if surl.startswith(("http://", "https://")):
                text = fetch_text(surl, timeout=15, user_agent=user_agent)
            else:
                text = Path(surl).read_text(encoding="utf-8", errors="ignore")
            entries = parse_playlist(text)
        except Exception as e:
            print(f"  [WARN] Failed to fetch {sname}: {e}")
            source_stats.append((sname, 0, 0))
            continue

        matched = 0
        for raw_name, raw_group, logo, url in entries:
            if ipv4_only and is_ipv6_url(url):
                continue
            cls = classify_and_normalize(raw_name, raw_group, country_hint=country_hint)
            if not cls:
                continue
            grp, cname, tvg_id = cls
            matched += 1
            if url not in candidates_by_url:
                candidates_by_url[url] = StreamCandidate(
                    group=grp,
                    name=cname,
                    tvg_id=tvg_id,
                    logo=logo,
                    url=url,
                    source_name=sname,
                    bucket=bucket,
                    source_priority=sprio,
                    verify=sverify,
                    raw_name=raw_name,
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
        c.status_note = "passthrough"

    print(f"[INFO] Deep-probing {len(to_probe)} unique URLs (min {int(min_kbps)} KB/s, max {int(max_startup_ms)}ms startup)...")

    alive_probed = 0
    reject_reasons: Dict[str, int] = {}

    if to_probe:
        done = 0

        def _run_probe(cand: StreamCandidate):
            # Stricter threshold for BBC channels so slow BBC mirrors are strictly eliminated
            if cand.group == "BBC频道":
                return deep_probe_stream(
                    cand.url,
                    timeout=timeout_sec,
                    user_agent=user_agent,
                    sample_bytes=sample_bytes,
                    min_kbps=bbc_min_kbps,
                    max_startup_ms=bbc_max_startup_ms,
                )
            return deep_probe_stream(
                cand.url,
                timeout=timeout_sec,
                user_agent=user_agent,
                sample_bytes=sample_bytes,
                min_kbps=min_kbps,
                max_startup_ms=max_startup_ms,
            )

        with concurrent.futures.ThreadPoolExecutor(max_workers=concurrency) as ex:
            future_map = {ex.submit(_run_probe, c): c for c in to_probe}
            for fut in concurrent.futures.as_completed(future_map):
                c = future_map[fut]
                done += 1
                try:
                    ok, startup, kbps, note = fut.result()
                except Exception as e:
                    ok, startup, kbps, note = False, 99999.0, 0.0, type(e).__name__
                c.alive = ok
                c.startup_ms = startup
                c.speed_kbps = kbps
                c.status_note = note
                if ok:
                    alive_probed += 1
                else:
                    bucket_reason = re.sub(r"\d+(?:ms|KB/s|B)", "N", note)
                    reject_reasons[bucket_reason] = reject_reasons.get(bucket_reason, 0) + 1
                if done % 200 == 0 or done == len(to_probe):
                    print(f"  [DEEP-PROBE] {done}/{len(to_probe)} checked, {alive_probed} fast & playable")

    # 1. Build Primary Groups: strictly 1 best verified stream per (group, canonical_name)
    by_channel: Dict[Tuple[str, str], List[StreamCandidate]] = {}
    for c in all_candidates:
        if c.alive:
            by_channel.setdefault((c.group, c.name), []).append(c)

    primary_groups: List[Tuple[str, List[StreamCandidate]]] = []
    chosen_urls = set()

    for grp in GROUP_ORDER:
        ch_names = sorted(
            [name for (g, name) in by_channel.keys() if g == grp],
            key=lambda n: channel_sort_key(grp, n),
        )
        items: List[StreamCandidate] = []
        for name in ch_names:
            cands = by_channel[(grp, name)]
            cands.sort(key=quality_score)
            best = cands[0]
            items.append(best)
            chosen_urls.add(best.url)
        primary_groups.append((grp, items))

    # 2. Build Backup Groups by upstream source bucket (strictly 1 best backup per channel per bucket!)
    backup_by_bucket: Dict[str, Dict[Tuple[str, str], StreamCandidate]] = {}
    for (grp, name), cands in by_channel.items():
        cands.sort(key=quality_score)
        for c in cands[1:]:  # only backups not already selected as primary
            if c.url in chosen_urls:
                continue
            bmap = backup_by_bucket.setdefault(c.bucket, {})
            key = (grp, name)
            if key not in bmap:
                bmap[key] = c

    backup_groups: List[Tuple[str, List[StreamCandidate]]] = []
    all_buckets = list(BACKUP_BUCKET_ORDER) + [b for b in backup_by_bucket.keys() if b not in BACKUP_BUCKET_ORDER]
    for bname in all_buckets:
        if bname not in backup_by_bucket:
            continue
        entries = list(backup_by_bucket[bname].values())
        entries.sort(key=lambda c: (GROUP_ORDER.index(c.group) if c.group in GROUP_ORDER else 99, channel_sort_key(c.group, c.name)))
        if entries:
            backup_groups.append((bname, entries))

    out_cfg = cfg.get("output", {})
    if args.output_prefix:
        m3u_path = BASE_DIR / "output" / f"{args.output_prefix}.m3u"
        m3u_single_path = BASE_DIR / "output" / f"{args.output_prefix}_single.m3u"
        report_path = BASE_DIR / "output" / f"{args.output_prefix}_report.md"
    else:
        m3u_path = BASE_DIR / out_cfg.get("m3u", "output/iptv.m3u")
        m3u_single_path = BASE_DIR / out_cfg.get("m3u_single", "output/iptv_single.m3u")
        report_path = BASE_DIR / out_cfg.get("report", "output/report.md")

    epg_urls = cfg.get("epg_urls", [])
    logo_tpl = cfg.get("logo_fallback_template", "")

    n_single = write_m3u(m3u_single_path, epg_urls, primary_groups, logo_tpl)
    n_full = write_m3u(m3u_path, epg_urls, primary_groups + backup_groups, logo_tpl)

    elapsed = time.monotonic() - t_start
    write_report(report_path, primary_groups, backup_groups, source_stats, len(to_probe), alive_probed, reject_reasons, elapsed)

    print(f"\n[DONE] Built in {elapsed:.1f}s:")
    print(f"  - {m3u_single_path} ({n_single} unique channels, 0 duplicates)")
    print(f"  - {m3u_path} ({n_single} primary + {n_full - n_single} source-grouped backups = {n_full} total)")
    print(f"  - {report_path}")
    for grp, items in primary_groups:
        print(f"    * {grp}: {len(items)} channels")
    for bgrp, items in backup_groups:
        print(f"    + {bgrp}: {len(items)} backups")
    return 0


if __name__ == "__main__":
    sys.exit(main())
