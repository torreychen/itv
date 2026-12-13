#!/usr/bin/env python3
"""
Custom IPTV M3U Aggregator & Verifier for APTV.
Zero third-party dependencies (Python 3.9+ stdlib only).

Fetches public open-source M3U playlists (plus optional git-ignored local_sources.json),
normalizes & filters channels into 7 tailored groups:
  1. 北京地方 (BRTV体育休闲 pinned first)
  2. 央视频道 (CCTV1..17, CCTV5+, CCTV4K/8K, CGTN)
  3. 全国卫视 (All Chinese provincial satellite channels)
  4. 咪咕体育 (Migu Sports channels)
  5. 港台频道 (Major Hong Kong & Taiwan channels)
  6. BBC频道  (BBC channels)
  7. HBO频道  (HBO channels)

Verifies stream playability & latency concurrently and outputs APTV-ready M3U files.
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
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

BASE_DIR = Path(__file__).resolve().parent

GROUP_ORDER = [
    "北京地方",
    "央视频道",
    "全国卫视",
    "咪咕体育",
    "港台频道",
    "BBC频道",
    "HBO频道",
]

# Preferred ordering within 北京地方
BEIJING_ORDER = [
    "BRTV体育休闲",
    "BRTV新闻",
    "BRTV文艺",
    "BRTV科教",
    "BRTV纪实科教",
    "BRTV影视",
    "BRTV财经",
    "BRTV生活",
    "BRTV青年",
    "BRTV卡酷少儿",
    "BRTV冬奥纪实",
    "BRTV国际",
]

# Chinese provincial satellite TVs (ordered nicely)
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

# Noise patterns stripped from channel display names
NOISE_RE = re.compile(
    r"(\[[^\]]*\]|\([^)]*(?:备用|高清|超清|普清|标清|1080p|720p|576p|576i|540p|480p|360p|1080i|4k|uhd|hd|sd|ipv6|ipv4|测试|移动|联通|电信|not\s*24/7|geo-blocked)[^)]*\)|"
    r"「[^」]*」|【[^】]*】|\b(?:1080P|720P|576P|480P|HD|FHD|UHD|SD)\b|高清|超清|标清|蓝光)",
    re.IGNORECASE,
)

# Reject obvious mainland local channels containing words like "明珠"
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


@dataclass
class StreamCandidate:
    group: str
    name: str
    tvg_id: str
    logo: str
    url: str
    source_name: str
    source_priority: int
    verify: bool
    raw_name: str = ""
    latency_ms: float = 99999.0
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


def clean_display_name(raw: str) -> str:
    s = unicodedata.normalize("NFKC", raw).strip()
    # Replace full-width spaces and collapse whitespace
    s = re.sub(r"\s+", " ", s)
    return s


def strip_noise(name: str) -> str:
    s = NOISE_RE.sub("", name)
    s = re.sub(r"[\s\-_]+$", "", s)
    s = re.sub(r"^[\s\-_]+", "", s)
    s = re.sub(r"\s{2,}", " ", s)
    return s.strip()


def classify_and_normalize(raw_name: str, raw_group: str = "") -> Optional[Tuple[str, str, str]]:
    """
    Returns (group, canonical_name, tvg_id) or None if the channel does not belong
    to any of the 7 target categories.
    """
    norm = clean_display_name(raw_name)
    low = norm.lower()

    # Ignore obvious announcement / placeholder / radio / audio-only entries
    if any(bad in norm for bad in ("公告", "授权IP", "有效期", "封禁", "微信", "Q群", "更新时间", "失效")):
        return None
    if re.search(r"\b(radio|fm\s*\d|广播|音乐广播)\b", low):
        return None

    # 1. HBO channels
    if re.search(r"\bhbo\b", low):
        cname = strip_noise(norm)
        # Keep regional qualifier for HBO if present, just strip resolution/geo tags
        cname = re.sub(r"\s*\((?:720p|1080p|576p|576i|480p|SD|HD)\)", "", norm, flags=re.IGNORECASE)
        cname = re.sub(r"\s*\[[^\]]*\]", "", cname).strip()
        if not cname:
            cname = "HBO"
        return ("HBO频道", cname, cname)

    # 2. BBC channels
    if re.search(r"\b(bbc|cbbc|cbeebies)\b", low):
        # Skip obscure Red Button / regional sub-variants if there are too many duplicates?
        # Keep all real BBC channels cleanly named; skip Red Button 2..24 clutter
        if re.search(r"red button\s*(?:[2-9]|\d{2})", low):
            return None
        cname = re.sub(r"\s*\((?:720p|1080p|576p|576i|540p|480p|360p|SD|HD)\)", "", norm, flags=re.IGNORECASE)
        cname = re.sub(r"\s*\[[^\]]*\]", "", cname).strip()
        # Collapse repetitive regional BBC One/Two feeds into cleaner names if desired,
        # keep all named BBC channels
        return ("BBC频道", cname, cname)

    # 3. 咪咕体育 / 咪咕直播
    if "咪咕" in norm:
        cname = strip_noise(norm)
        # Normalize "咪咕直播 1" -> "咪咕直播1", "咪咕体育 1" -> "咪咕体育1"
        cname = re.sub(r"\s+", "", cname)
        return ("咪咕体育", cname, cname)

    # 4. 北京地方频道 (excluding 北京卫视 which goes to 全国卫视; require CJK so foreign bTV/BRTV don't match)
    if re.match(r"^(?:BRTV|BTV|北京)[-\s]*[\u4e00-\u9fff]", norm, re.IGNORECASE) and "卫视" not in norm:
        base = strip_noise(norm)
        # Unify BTV / 北京 -> BRTV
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
        # Other Beijing district/local channels (e.g. 昌平, 通州, 海淀)
        base = re.sub(r"^(?:BTV|北京)[-\s]*", "BRTV", base, flags=re.IGNORECASE)
        base = re.sub(r"频道$", "", base)
        return ("北京地方", base, base)

    # 5. 央视频道 (CCTV & CGTN) — match 4K/8K BEFORE single digits!
    cctv_m = re.match(
        r"^(?:CCTV|中央)[-\s]*(4K|8K|\d+\+?)(?:[-\s]*(欧洲|美洲|国际|高尔夫网球|风云足球|风云音乐|风云剧场|第一剧场|怀旧剧场|国防军事|世界地理|兵器科技|女性时尚|央视台球|文化精品|卫生健康|电视指南|老故事|中学生|发现之旅))?",
        norm,
        re.IGNORECASE,
    )
    if cctv_m:
        num = cctv_m.group(1).upper()
        sub = cctv_m.group(2) or ""
        # Normalize CCTV01 -> CCTV1
        if re.fullmatch(r"0\d", num):
            num = num[1:]
        if num in ("4K", "8K"):
            cname = f"CCTV{num}"
        elif sub and num == "4" and sub in ("欧洲", "美洲"):
            cname = f"CCTV4{sub}"
        else:
            cname = f"CCTV{num}"
        return ("央视频道", cname, cname)

    if re.match(r"^CCTV[-\s]*(?:风云|第一剧场|怀旧剧场|高尔夫|世界地理|兵器|女性|台球|文化|卫生|电视指南|老故事|发现之旅|中学生|央视)", norm, re.IGNORECASE):
        cname = strip_noise(norm).replace("-", "").replace(" ", "")
        return ("央视频道", cname, cname)

    if re.match(r"^CGTN\b", norm, re.IGNORECASE):
        cname = strip_noise(norm)
        return ("央视频道", cname, cname)

    # 6. 港台主要频道 (check BEFORE 全国卫视 so 凤凰卫视/星空卫视/莲花卫视 go here!)
    if HKTW_PATTERNS.search(norm) and not MAINLAND_FALSE_HKTW.search(norm):
        if re.search(r"vietnam", low):
            return None
        cname = strip_noise(norm)
        # Canonicalize common HK/TW variants
        cname = re.sub(r"^TVB\s*翡翠台.*$", "TVB翡翠台", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^翡翠台$", "TVB翡翠台", cname)
        cname = re.sub(r"^TVB\s*明珠台.*$", "TVB明珠台", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^明珠台$", "TVB明珠台", cname)
        cname = re.sub(r"^(?:TVB\s*)?无线新闻(?:台)?$", "TVB无线新闻", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^TVB\s*Plus$", "TVB Plus", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^ViuTV\s*$", "ViuTV", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^TVBS[-\s]*Asia$", "TVBS亚洲", cname, flags=re.IGNORECASE)
        cname = re.sub(r"^凤凰(?:卫视)?中文(?:台)?$", "凤凰中文", cname)
        cname = re.sub(r"^凤凰(?:卫视)?资讯(?:台)?$", "凤凰资讯", cname)
        cname = re.sub(r"^凤凰(?:卫视)?香港(?:台)?$", "凤凰香港", cname)
        return ("港台频道", cname, cname)

    # 7. 全国卫视
    if "卫视" in norm or "卡通" in norm:
        cname = strip_noise(norm)
        cname = re.sub(r"\s+", "", cname)
        # Remove trailing 4K/HD tags except keep clean name
        cname_no_4k = re.sub(r"4K$", "", cname, flags=re.IGNORECASE)
        if cname in WEISHI_SET:
            return ("全国卫视", cname, cname)
        if cname_no_4k in WEISHI_SET:
            return ("全国卫视", cname, cname_no_4k)
        # Also catch e.g. "福建东南卫视" -> "东南卫视", "上海东方卫视" -> "东方卫视"
        for ws in WEISHI_ORDER:
            if ws in cname:
                return ("全国卫视", ws, ws)

    return None


def fetch_text(url: str, timeout: int, user_agent: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": user_agent})
    with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
        raw = resp.read()
        return raw.decode("utf-8", errors="ignore")


def parse_playlist(text: str) -> List[Tuple[str, str, str, str]]:
    """
    Parses M3U or TXT (Genre/#genre# + Name,URL) playlists.
    Returns list of (raw_name, raw_group, logo, url).
    """
    results: List[Tuple[str, str, str, str]] = []
    lines = [l.strip() for l in text.splitlines() if l.strip()]

    if any(l.startswith("#EXTINF") for l in lines[:50]):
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
                # Find next URL line (skipping #EXTVLCOPT / #KODIPROP)
                j = i + 1
                while j < n and lines[j].startswith("#"):
                    j += 1
                if j < n and re.match(r"^https?://", lines[j], re.IGNORECASE):
                    results.append((name, grp, logo, lines[j]))
                i = j + 1
            else:
                i += 1
    else:
        # TXT format: Name,http://...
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


def sanitize_url(url: str) -> str:
    """Percent-encode non-ASCII characters in URL path/query so urllib won't raise UnicodeEncodeError."""
    parts = urllib.parse.urlsplit(url)
    path = urllib.parse.quote(parts.path, safe="/:@!$&'()*+,;=-._~%")
    query = urllib.parse.quote(parts.query, safe="/?:@!$&'()*+,;=-._~%=")
    return urllib.parse.urlunsplit((parts.scheme, parts.netloc, path, query, parts.fragment))


def probe_stream(url: str, timeout: int, user_agent: str) -> Tuple[bool, float, str]:
    """
    Lightweight playability probe:
    - Fetches first chunk (up to 4KB) and checks HTTP status + content-type / payload.
    - Rejects HTML error pages, 403/404, empty responses, and timeouts.
    Returns (is_alive, latency_ms, note).
    """
    t0 = time.monotonic()
    safe_url = sanitize_url(url)
    headers = {
        "User-Agent": user_agent,
        "Accept": "*/*",
    }
    try:
        req = urllib.request.Request(safe_url, headers=headers)
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
            status = getattr(resp, "status", 200)
            if status not in (200, 206):
                return (False, 99999.0, f"HTTP {status}")
            ctype = (resp.headers.get("Content-Type") or "").lower()
            chunk = resp.read(4096)
            dt_ms = (time.monotonic() - t0) * 1000.0
            if not chunk:
                return (False, 99999.0, "empty body")

            head_text = chunk[:256].decode("utf-8", errors="ignore").strip().lower()
            # Reject HTML error pages masquerading as 200 OK
            if "text/html" in ctype or head_text.startswith(("<!doctype html", "<html", "<head", "<body")):
                return (False, 99999.0, "html page")

            # If it's an HLS playlist (.m3u8), check it actually starts with #EXTM3U
            if ".m3u8" in url.lower() or "mpegurl" in ctype:
                if "#extm3u" not in head_text:
                    return (False, 99999.0, "invalid m3u8")
                # Make sure playlist has at least one stream/segment reference
                body_str = chunk.decode("utf-8", errors="ignore")
                if not any(
                    l.strip() and not l.strip().startswith("#")
                    for l in body_str.splitlines()
                ):
                    return (False, 99999.0, "empty m3u8")

            return (True, round(dt_ms, 1), f"OK {int(dt_ms)}ms")
    except urllib.error.HTTPError as e:
        return (False, 99999.0, f"HTTP {e.code}")
    except Exception as e:
        return (False, 99999.0, type(e).__name__)


def channel_sort_key(group: str, name: str) -> Tuple:
    if group == "北京地方":
        idx = BEIJING_ORDER.index(name) if name in BEIJING_ORDER else 999
        return (idx, name)
    if group == "央视频道":
        m = re.match(r"^CCTV(\d+)(\+)?(.*)$", name, re.IGNORECASE)
        if m:
            num = int(m.group(1))
            plus = 1 if m.group(2) else 0
            tail = m.group(3)
            return (0, num, plus, tail)
        if name.upper().startswith("CCTV4K"):
            return (1, 4, 0, name)
        if name.upper().startswith("CCTV8K"):
            return (1, 8, 0, name)
        if name.upper().startswith("CCTV"):
            return (2, 0, 0, name)
        return (3, 0, 0, name)
    if group == "全国卫视":
        base = re.sub(r"4K$", "", name, flags=re.IGNORECASE)
        idx = WEISHI_ORDER.index(base) if base in WEISHI_ORDER else 999
        return (idx, name)
    if group == "咪咕体育":
        m = re.search(r"(\d+)", name)
        num = int(m.group(1)) if m else 9999
        is_4k = 0 if "4K" in name.upper() else 1
        return (is_4k, num, name)
    if group == "港台频道":
        # Pin top HK/TW channels
        priority_prefixes = [
            "TVB翡翠台", "TVB明珠台", "TVB Plus", "TVB无线新闻", "ViuTV",
            "凤凰中文", "凤凰资讯", "凤凰香港", "TVBS", "东森", "中天", "三立", "民视", "纬来",
        ]
        for i, p in enumerate(priority_prefixes):
            if name.startswith(p):
                return (i, name)
        return (999, name)
    if group == "BBC频道":
        priority_bbc = ["BBC One", "BBC Two", "BBC Three", "BBC Four", "BBC News", "BBC Earth", "BBC Drama", "BBC First", "BBC Food"]
        for i, p in enumerate(priority_bbc):
            if name.lower().startswith(p.lower()):
                return (i, name)
        return (999, name)
    if group == "HBO频道":
        priority_hbo = ["HBO Asia", "HBO (United States)", "HBO Hits", "HBO Family", "HBO Signature", "HBO 2", "HBO 3"]
        for i, p in enumerate(priority_hbo):
            if name.lower().startswith(p.lower()):
                return (i, name)
        return (999, name)
    return (0, name)


def build_logo(candidate: StreamCandidate, fallback_template: str) -> str:
    if candidate.logo and candidate.logo.startswith(("http://", "https://")):
        return candidate.logo
    # Use fanmingming logo template for CN channels (CCTV / 卫视 / BRTV)
    if candidate.group in ("央视频道", "全国卫视", "北京地方"):
        encoded = urllib.parse.quote(candidate.tvg_id)
        return fallback_template.format(tvg_id=encoded)
    return ""


def write_m3u(path: Path, epg_urls: List[str], grouped: Dict[str, List[StreamCandidate]], fallback_logo: str) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    epg_str = ",".join(epg_urls)
    lines = [f'#EXTM3U x-tvg-url="{epg_str}" tvg-url="{epg_str}"']
    total = 0
    for grp in GROUP_ORDER:
        items = grouped.get(grp, [])
        for c in items:
            logo = build_logo(c, fallback_logo)
            attrs = [
                f'tvg-id="{c.tvg_id}"',
                f'tvg-name="{c.name}"',
            ]
            if logo:
                attrs.append(f'tvg-logo="{logo}"')
            attrs.append(f'group-title="{c.group}"')
            lines.append(f'#EXTINF:-1 {" ".join(attrs)},{c.name}')
            lines.append(c.url)
            total += 1
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return total


def write_report(
    path: Path,
    grouped_multi: Dict[str, List[StreamCandidate]],
    grouped_single: Dict[str, List[StreamCandidate]],
    source_stats: List[Tuple[str, int, int]],
    total_probed: int,
    total_alive: int,
    elapsed_sec: float,
) -> None:
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = [
        "# IPTV 自动构建报告",
        "",
        f"- **更新时间**: `{now}`",
        f"- **耗时**: `{elapsed_sec:.1f}s`",
        f"- **测速连通率**: `{total_alive} / {total_probed}` 条候选流可用",
        "",
        "## 各分组频道统计",
        "",
        "| 分组 | 去重频道数 (`iptv_single.m3u`) | 含备用线路数 (`iptv.m3u`) | 代表频道 |",
        "| :--- | :---: | :---: | :--- |",
    ]
    for grp in GROUP_ORDER:
        singles = grouped_single.get(grp, [])
        multis = grouped_multi.get(grp, [])
        sample = "、".join(c.name for c in singles[:8])
        if len(singles) > 8:
            sample += f" 等 ({len(singles)} 个)"
        lines.append(f"| {grp} | {len(singles)} | {len(multis)} | {sample or '暂无可用源'} |")

    lines += [
        "",
        "## 上游源拉取情况",
        "",
        "| 上游源 | 解析总条目 | 匹配目标分类 |",
        "| :--- | :---: | :---: |",
    ]
    for sname, raw_cnt, matched_cnt in source_stats:
        lines.append(f"| {sname} | {raw_cnt} | {matched_cnt} |")

    lines += ["", "## 详细频道列表（每频道最快线路）", ""]
    for grp in GROUP_ORDER:
        singles = grouped_single.get(grp, [])
        lines.append(f"### {grp} ({len(singles)})")
        if not singles:
            lines.append("- *当前公开源中暂无可用线路（可在 `local_sources.json` 中补充自有源）*")
        else:
            for c in singles:
                lat = f"{int(c.latency_ms)}ms" if c.verify else "未测速(直通)"
                lines.append(f"- **{c.name}** — `{lat}` (`{c.source_name}`)")
        lines.append("")

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build custom APTV M3U subscription from open-source playlists.")
    parser.add_argument("--config", default=str(BASE_DIR / "config.json"), help="Path to config.json")
    parser.add_argument("--no-verify", action="store_true", help="Skip HTTP stream health checks")
    parser.add_argument("--ipv4-only", action="store_true", help="Force IPv4-only filtering (useful on IPv4-only CI runners)")
    args = parser.parse_args()

    t_start = time.monotonic()
    cfg_path = Path(args.config)
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))

    net = cfg.get("network", {})
    ipv4_only = bool(net.get("ipv4_only", False)) or args.ipv4_only
    timeout_sec = int(net.get("timeout_sec", 6))
    concurrency = int(net.get("concurrency", 40))
    max_per_ch = int(net.get("max_sources_per_channel", 2))
    verify_global = bool(net.get("verify_streams", True)) and not args.no_verify
    user_agent = net.get("user_agent", "Mozilla/5.0 APTV/1.0")

    sources = [s for s in cfg.get("sources", []) if s.get("enabled", True)]

    # Load optional private/local sources (git-ignored)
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
        surl = src["url"]
        sprio = int(src.get("priority", 50))
        sverify = bool(src.get("verify", True)) and verify_global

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
            cls = classify_and_normalize(raw_name, raw_group)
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
        c.latency_ms = 0.0
        c.status_note = "passthrough"

    print(f"[INFO] Unique matched URLs: {len(all_candidates)} (probing {len(to_probe)}, passthrough {len(passthrough)})")

    alive_count = len(passthrough)
    if to_probe:
        done = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=concurrency) as ex:
            future_map = {
                ex.submit(probe_stream, c.url, timeout_sec, user_agent): c
                for c in to_probe
            }
            for fut in concurrent.futures.as_completed(future_map):
                c = future_map[fut]
                done += 1
                try:
                    ok, lat, note = fut.result()
                except Exception as e:
                    ok, lat, note = False, 99999.0, str(e)
                c.alive = ok
                c.latency_ms = lat
                c.status_note = note
                if ok:
                    alive_count += 1
                if done % 150 == 0 or done == len(to_probe):
                    print(f"  [PROBE] {done}/{len(to_probe)} checked, {alive_count} alive")

    # Group alive streams by (group, canonical_name) and pick fastest
    by_channel: Dict[Tuple[str, str], List[StreamCandidate]] = {}
    for c in all_candidates:
        if not c.alive:
            continue
        by_channel.setdefault((c.group, c.name), []).append(c)

    grouped_multi: Dict[str, List[StreamCandidate]] = {g: [] for g in GROUP_ORDER}
    grouped_single: Dict[str, List[StreamCandidate]] = {g: [] for g in GROUP_ORDER}

    for grp in GROUP_ORDER:
        ch_names = sorted(
            [name for (g, name) in by_channel.keys() if g == grp],
            key=lambda n: channel_sort_key(grp, n),
        )
        for name in ch_names:
            cands = by_channel[(grp, name)]
            # Sort by passthrough first, then latency + mild priority preference
            cands.sort(key=lambda x: (0 if not x.verify else 1, x.latency_ms + x.source_priority * 40))
            grouped_single[grp].append(cands[0])
            grouped_multi[grp].extend(cands[:max_per_ch])

    out_cfg = cfg.get("output", {})
    m3u_path = BASE_DIR / out_cfg.get("m3u", "output/iptv.m3u")
    m3u_single_path = BASE_DIR / out_cfg.get("m3u_single", "output/iptv_single.m3u")
    report_path = BASE_DIR / out_cfg.get("report", "output/report.md")
    epg_urls = cfg.get("epg_urls", [])
    logo_tpl = cfg.get("logo_fallback_template", "")

    n_multi = write_m3u(m3u_path, epg_urls, grouped_multi, logo_tpl)
    n_single = write_m3u(m3u_single_path, epg_urls, grouped_single, logo_tpl)

    elapsed = time.monotonic() - t_start
    write_report(report_path, grouped_multi, grouped_single, source_stats, len(to_probe), alive_count - len(passthrough), elapsed)

    print(f"\n[DONE] Built in {elapsed:.1f}s:")
    print(f"  - {m3u_path} ({n_multi} streams across {n_single} unique channels)")
    print(f"  - {m3u_single_path} ({n_single} channels, 1 fastest stream each)")
    print(f"  - {report_path}")
    for grp in GROUP_ORDER:
        print(f"    * {grp}: {len(grouped_single[grp])} channels ({len(grouped_multi[grp])} streams)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
