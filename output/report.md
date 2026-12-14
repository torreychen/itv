# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-14 12:38:57`
- **耗时**: `116.3s`
- **真播 + 清晰度通过率**: `323 / 1525` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 4K 超清 | 7 | CCTV4K、湖南卫视4K、江苏卫视4K、河北4K、苏州4K、湖南卫视、河北卫视 |
| 1080P · 央视频道 | 25 | CCTV8K、南国都市4K、CCTV1、CCTV3、CCTV4、CCTV5、CCTV6、CCTV7 等 (25 个) |
| 1080P · 全国卫视 | 34 | 东方卫视4K、北京卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (34 个) |
| 1080P · 港台频道 | 8 | TVB翡翠台、TVB明珠台、HOY TV、港台电视31、港台电视32、TVBS亚洲、东森超视、台视新闻 |
| 1080P · BBC与HBO | 10 | BBC Drama、BBC News North America、HBO 2 (Poland)、HBO 2 Central Europe HD、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO 3 Central Europe HD 等 (10 个) |
| 1080P · 欧美新闻财经 | 45 | ABC News Live、ABC News Live 1、Al Jazeera、Bloomberg Originals、Bloomberg TV、Bloomberg TV+、CBS News、CNA 等 (45 个) |
| 1080P · 日韩频道 | 16 | CNNj、Cartoon Network (Japan)、Disney Channel (Japan)、MTV (Japan)、NHK General TV、NHK World-Japan、Sakuranbo TV、TV-U Yamagata 等 (16 个) |
| 720P · 国内与港台 | 8 | TVB无线新闻、凤凰资讯、凤凰香港、TVBS新闻台、三立戏剧、纬来体育、纬来精采、人间卫视 |
| 720P · 海外频道 | 28 | BBC News、CBeebies Asia Vietnam、HBO Asia、ABC News、ABC News (Australia)、Bloomberg、Bloomberg Asia、Bloomberg TV Australia (270p) 等 (28 个) |
| 北京地方 · IPv6(家里/移动5G) | 8 | BRTV体育休闲、BRTV新闻、BRTV文艺、BRTV纪实科教、BRTV影视、BRTV财经、BRTV生活、BRTV国际 |

## 淘汰原因统计

- `RemoteDisconnected`: 284 条
- `URLError`: 222 条
- `HTTP 404`: 115 条
- `HTTP 403`: 112 条
- `HTTP 503`: 99 条
- `HTML page`: 68 条
- `slow speed N`: 55 条
- `timeout`: 43 条
- `HTTP 429`: 42 条
- `HTTP 500`: 41 条
- `slow startup N`: 38 条
- `low bitrate N`: 15 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 移动IPv6 | 1 |
| 备用源 · 国内公网(vbskycn) | 5 |
| 备用源 · 国内公网(suxuang) | 3 |
| 备用源 · 国内公网(Guovin) | 53 |
| 备用源 · 海外官方(Free-TV) | 12 |
| 备用源 · 海外(iptv-org) | 5 |

## 详细频道与实测分辨率/码率/速度

### 4K 超清 (7)
- **CCTV4K** — `4K` / `37.90 Mbps` / `IPv4` / 起播 `425ms` / 速度 `1113 KB/s` (`vbskycn-ipv4`)
- **湖南卫视4K** — `4K` / `IPv4` / 起播 `2905ms` / 速度 `286 KB/s` (`suxuang-ipv4`)
- **江苏卫视4K** — `3840x2160` / `5.90 Mbps` / `IPv4` / 起播 `678ms` / 速度 `1285 KB/s` (`suxuang-ipv4`)
- **河北4K** — `3840x2160` / `7.40 Mbps` / `IPv4` / 起播 `1057ms` / 速度 `341 KB/s` (`suxuang-ipv4`)
- **苏州4K** — `3840x2160` / `8.78 Mbps` / `IPv4` / 起播 `1088ms` / 速度 `417 KB/s` (`vbskycn-ipv4`)
- **湖南卫视** — `3840x2160` / `1.48 Mbps` / `IPv4` / 起播 `91ms` / 速度 `3579 KB/s` (`vbskycn-ipv4`)
- **河北卫视** — `3840x2160` / `7.16 Mbps` / `IPv4` / 起播 `844ms` / 速度 `823 KB/s` (`Guovin-iptv-api`)

### 1080P · 央视频道 (25)
- **CCTV8K** — `1920x1080` / `4.33 Mbps` / `IPv4` / 起播 `1832ms` / 速度 `540 KB/s` (`iptv-org-index`)
- **南国都市4K** — `1920x1080` / `1.37 Mbps` / `IPv4` / 起播 `1391ms` / 速度 `531 KB/s` (`suxuang-ipv4`)
- **CCTV1** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `1688ms` / 速度 `506 KB/s` (`Free-TV-IPTV`)
- **CCTV3** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `1680ms` / 速度 `499 KB/s` (`Free-TV-IPTV`)
- **CCTV4** — `1920x1080` / `3.10 Mbps` / `IPv4` / 起播 `1785ms` / 速度 `490 KB/s` (`Guovin-iptv-api`)
- **CCTV5** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `1940ms` / 速度 `528 KB/s` (`Guovin-iptv-api`)
- **CCTV6** — `1920x1080` / `4.69 Mbps` / `IPv4` / 起播 `1718ms` / 速度 `525 KB/s` (`Guovin-iptv-api`)
- **CCTV7** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `1706ms` / 速度 `532 KB/s` (`Guovin-iptv-api`)
- **CCTV8** — `1920x1080` / `4.23 Mbps` / `IPv4` / 起播 `2220ms` / 速度 `530 KB/s` (`Guovin-iptv-api`)
- **CCTV9** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `1713ms` / 速度 `524 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `1696ms` / 速度 `527 KB/s` (`Guovin-iptv-api`)
- **CCTV11** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `1654ms` / 速度 `538 KB/s` (`Guovin-iptv-api`)
- **CCTV12** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `1658ms` / 速度 `546 KB/s` (`Guovin-iptv-api`)
- **CCTV13** — `1920x1080` / `2.14 Mbps` / `IPv4` / 起播 `59ms` / 速度 `6921 KB/s` (`vbskycn-ipv4`)
- **CCTV14** — `1920x1080` / `3.06 Mbps` / `IPv4` / 起播 `1684ms` / 速度 `441 KB/s` (`Free-TV-IPTV`)
- **CCTV15** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `1692ms` / 速度 `460 KB/s` (`Free-TV-IPTV`)
- **CCTV16** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `1847ms` / 速度 `424 KB/s` (`Guovin-iptv-api`)
- **CCTV17** — `1920x1080` / `3.42 Mbps` / `IPv4` / 起播 `1673ms` / 速度 `431 KB/s` (`Free-TV-IPTV`)
- **CGTN** — `1920x1080` / `4.98 Mbps` / `IPv4` / 起播 `1570ms` / 速度 `2465 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `338ms` / 速度 `1209 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.31 Mbps` / `IPv4` / 起播 `2236ms` / 速度 `3724 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.01 Mbps` / `IPv4` / 起播 `578ms` / 速度 `1511 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.49 Mbps` / `IPv4` / 起播 `1873ms` / 速度 `4116 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.09 Mbps` / `IPv4` / 起播 `1025ms` / 速度 `878 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.23 Mbps` / `IPv4` / 起播 `767ms` / 速度 `1040 KB/s` (`iptv-org-index`)

### 1080P · 全国卫视 (34)
- **东方卫视4K** — `1920x1080` / `5.54 Mbps` / `IPv4` / 起播 `340ms` / 速度 `3171 KB/s` (`suxuang-ipv4`)
- **北京卫视** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `1674ms` / 速度 `563 KB/s` (`Guovin-iptv-api`)
- **浙江卫视** — `1920x1080` / `1.82 Mbps` / `IPv4` / 起播 `82ms` / 速度 `6857 KB/s` (`suxuang-ipv6`)
- **江苏卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `1745ms` / 速度 `522 KB/s` (`Guovin-iptv-api`)
- **东方卫视** — `1920x1080` / `3.89 Mbps` / `IPv4` / 起播 `95ms` / 速度 `2531 KB/s` (`vbskycn-ipv4`)
- **深圳卫视** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `1701ms` / 速度 `519 KB/s` (`Guovin-iptv-api`)
- **广东卫视** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `1866ms` / 速度 `518 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `1710ms` / 速度 `524 KB/s` (`Guovin-iptv-api`)
- **安徽卫视** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `1727ms` / 速度 `540 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `1696ms` / 速度 `521 KB/s` (`Guovin-iptv-api`)
- **湖北卫视** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `1745ms` / 速度 `518 KB/s` (`Guovin-iptv-api`)
- **黑龙江卫视** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `1682ms` / 速度 `528 KB/s` (`Guovin-iptv-api`)
- **辽宁卫视** — `1920x1080` / `3.47 Mbps` / `IPv4` / 起播 `1690ms` / 速度 `511 KB/s` (`Guovin-iptv-api`)
- **四川卫视** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `1698ms` / 速度 `522 KB/s` (`Guovin-iptv-api`)
- **河南卫视** — `1920x1080` / `3.18 Mbps` / `IPv4` / 起播 `1720ms` / 速度 `514 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — `1920x1080` / `3.21 Mbps` / `IPv4` / 起播 `273ms` / 速度 `751 KB/s` (`Guovin-iptv-api`)
- **重庆卫视** — `1920x1080` / `3.47 Mbps` / `IPv4` / 起播 `1714ms` / 速度 `518 KB/s` (`Guovin-iptv-api`)
- **东南卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `1565ms` / 速度 `584 KB/s` (`Guovin-iptv-api`)
- **云南卫视** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `1507ms` / 速度 `559 KB/s` (`Guovin-iptv-api`)
- **贵州卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `1747ms` / 速度 `525 KB/s` (`Guovin-iptv-api`)
- **广西卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `1739ms` / 速度 `512 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `1544ms` / 速度 `539 KB/s` (`Guovin-iptv-api`)
- **陕西卫视** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `1507ms` / 速度 `584 KB/s` (`Guovin-iptv-api`)
- **吉林卫视** — `1920x1080` / `13.01 Mbps` / `IPv4` / 起播 `520ms` / 速度 `845 KB/s` (`vbskycn-ipv4`)
- **内蒙古卫视** — `1920x1080` / `4.68 Mbps` / `IPv4` / 起播 `895ms` / 速度 `2127 KB/s` (`vbskycn-ipv4`)
- **宁夏卫视** — `1920x1080` / `2.88 Mbps` / `IPv4` / 起播 `1535ms` / 速度 `581 KB/s` (`Guovin-iptv-api`)
- **青海卫视** — `1920x1080` / `2.95 Mbps` / `IPv4` / 起播 `1750ms` / 速度 `525 KB/s` (`Guovin-iptv-api`)
- **甘肃卫视** — `1920x1080` / `2.99 Mbps` / `IPv4` / 起播 `1748ms` / 速度 `521 KB/s` (`Guovin-iptv-api`)
- **新疆卫视** — `1920x1080` / `3.69 Mbps` / `IPv4` / 起播 `1687ms` / 速度 `526 KB/s` (`Guovin-iptv-api`)
- **西藏卫视** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `1710ms` / 速度 `526 KB/s` (`Guovin-iptv-api`)
- **海峡卫视** — `1920x1080` / `4.90 Mbps` / `IPv4` / 起播 `633ms` / 速度 `1098 KB/s` (`suxuang-ipv4`)
- **大湾区卫视** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `1670ms` / 速度 `499 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.17 Mbps` / `IPv4` / 起播 `1747ms` / 速度 `528 KB/s` (`Guovin-iptv-api`)
- **延边卫视** — `1920x1080` / `1.87 Mbps` / `IPv4` / 起播 `432ms` / 速度 `863 KB/s` (`Guovin-iptv-api`)

### 1080P · 港台频道 (8)
- **TVB翡翠台** — `1920x1080` / `4.96 Mbps` / `IPv4` / 起播 `1476ms` / 速度 `4126 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `1.51 Mbps` / `IPv4` / 起播 `3878ms` / 速度 `3003 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `3.95 Mbps` / `IPv4` / 起播 `979ms` / 速度 `3291 KB/s` (`Free-TV-IPTV`)
- **港台电视31** — `1920x1080` / `6.09 Mbps` / `IPv4` / 起播 `1057ms` / 速度 `2447 KB/s` (`Free-TV-IPTV`)
- **港台电视32** — `1920x1080` / `5.97 Mbps` / `IPv4` / 起播 `1254ms` / 速度 `3334 KB/s` (`Free-TV-IPTV`)
- **TVBS亚洲** — `1920x1080` / `2.75 Mbps` / `IPv4` / 起播 `1399ms` / 速度 `828 KB/s` (`iptv-org-index`)
- **东森超视** — `1920x1080` / `1.19 Mbps` / `IPv4` / 起播 `1716ms` / 速度 `380 KB/s` (`Guovin-iptv-api`)
- **台视新闻** — `1920x1080` / `1.03 Mbps` / `IPv4` / 起播 `1853ms` / 速度 `788 KB/s` (`suxuang-ipv4`)

### 1080P · BBC与HBO (10)
- **BBC Drama** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `1996ms` / 速度 `2713 KB/s` (`Free-TV-IPTV`)
- **BBC News North America** — `1920x1080` / `3.85 Mbps` / `IPv4` / 起播 `1828ms` / 速度 `574 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.14 Mbps` / `IPv4` / 起播 `1757ms` / 速度 `1008 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Central Europe HD** — `1920x1080` / `2.84 Mbps` / `IPv4` / 起播 `1624ms` / 速度 `423 KB/s` (`iptv-org-index`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.60 Mbps` / `IPv4` / 起播 `2178ms` / 速度 `368 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `2586ms` / 速度 `464 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.13 Mbps` / `IPv4` / 起播 `1729ms` / 速度 `1076 KB/s` (`Free-TV-IPTV`)
- **HBO 3 Central Europe HD** — `1920x1080` / `3.88 Mbps` / `IPv4` / 起播 `1578ms` / 速度 `664 KB/s` (`iptv-org-index`)
- **HBO Central Europe HD** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `1551ms` / 速度 `367 KB/s` (`iptv-org-index`)
- **HBO Family Latin America** — `1920x1080` / `2.42 Mbps` / `IPv4` / 起播 `2291ms` / 速度 `341 KB/s` (`iptv-org-index`)

### 1080P · 欧美新闻财经 (45)
- **ABC News Live** — `1920x1080` / `4.85 Mbps` / `IPv4` / 起播 `2546ms` / 速度 `1255 KB/s` (`suxuang-ipv6`)
- **ABC News Live 1** — `1920x1080` / `4.90 Mbps` / `IPv4` / 起播 `4122ms` / 速度 `471 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.39 Mbps` / `IPv4` / 起播 `1203ms` / 速度 `4368 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `2.26 Mbps` / `IPv4` / 起播 `2498ms` / 速度 `2826 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1920x1080` / `3.97 Mbps` / `IPv4` / 起播 `1799ms` / 速度 `526 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `2652ms` / 速度 `2306 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `5.60 Mbps` / `IPv4` / 起播 `1913ms` / 速度 `3229 KB/s` (`Free-TV-IPTV`)
- **CNA** — `1920x1080` / `4.69 Mbps` / `IPv4` / 起播 `592ms` / 速度 `4176 KB/s` (`suxuang-ipv6`)
- **CNA International** — `1920x1080` / `5.34 Mbps` / `IPv4` / 起播 `2829ms` / 速度 `1605 KB/s` (`iptv-org-index`)
- **CNA Originals** — `1920x1080` / `4.31 Mbps` / `IPv4` / 起播 `2647ms` / 速度 `3890 KB/s` (`iptv-org-index`)
- **CNBC Asia** — `1920x1080` / `5.41 Mbps` / `IPv4` / 起播 `2859ms` / 速度 `1946 KB/s` (`iptv-org-index`)
- **CNBC UK** — `1920x1080` / `4.22 Mbps` / `IPv4` / 起播 `2759ms` / 速度 `1722 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.31 Mbps` / `IPv4` / 起播 `1976ms` / 速度 `4631 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `3023ms` / 速度 `2845 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.08 Mbps` / `IPv4` / 起播 `3363ms` / 速度 `520 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `7.77 Mbps` / `IPv4` / 起播 `4179ms` / 速度 `543 KB/s` (`iptv-org-index`)
- **DW English** — `1920x1080` / `5.53 Mbps` / `IPv4` / 起播 `1298ms` / 速度 `4408 KB/s` (`Free-TV-IPTV`)
- **DW Russian** — `1920x1080` / `4.97 Mbps` / `IPv4` / 起播 `2130ms` / 速度 `4160 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `5.43 Mbps` / `IPv4` / 起播 `1932ms` / 速度 `645 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1920x1080` / `6.40 Mbps` / `IPv4` / 起播 `2386ms` / 速度 `393 KB/s` (`iptv-org-index`)
- **Fox (United States) KCPQ** — `1920x1080` / `4.61 Mbps` / `IPv4` / 起播 `3367ms` / 速度 `516 KB/s` (`iptv-org-index`)
- **Fox (United States) KDFW** — `1920x1080` / `5.98 Mbps` / `IPv4` / 起播 `3262ms` / 速度 `506 KB/s` (`iptv-org-index`)
- **Fox (United States) KRIV** — `1920x1080` / `5.26 Mbps` / `IPv4` / 起播 `3466ms` / 速度 `537 KB/s` (`iptv-org-index`)
- **Fox (United States) KSAZ-TV** — `1920x1080` / `5.03 Mbps` / `IPv4` / 起播 `3760ms` / 速度 `541 KB/s` (`iptv-org-index`)
- **Fox (United States) KSTU** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `3341ms` / 速度 `554 KB/s` (`iptv-org-index`)
- **Fox (United States) KTBC** — `1920x1080` / `5.20 Mbps` / `IPv4` / 起播 `3715ms` / 速度 `550 KB/s` (`iptv-org-index`)
- **Fox (United States) KTTV** — `1920x1080` / `5.20 Mbps` / `IPv4` / 起播 `3687ms` / 速度 `557 KB/s` (`iptv-org-index`)
- **Fox (United States) WAGA-TV** — `1920x1080` / `5.14 Mbps` / `IPv4` / 起播 `3425ms` / 速度 `626 KB/s` (`iptv-org-index`)
- **Fox (United States) WITI** — `1920x1080` / `5.14 Mbps` / `IPv4` / 起播 `3409ms` / 速度 `543 KB/s` (`iptv-org-index`)
- **Fox (United States) WJBK** — `1920x1080` / `6.18 Mbps` / `IPv4` / 起播 `3917ms` / 速度 `542 KB/s` (`iptv-org-index`)
- **Fox (United States) WNYW** — `1920x1080` / `5.21 Mbps` / `IPv4` / 起播 `3594ms` / 速度 `535 KB/s` (`iptv-org-index`)
- **Fox (United States) WTTG** — `1920x1080` / `5.16 Mbps` / `IPv4` / 起播 `3985ms` / 速度 `516 KB/s` (`iptv-org-index`)
- **Fox (United States) WTVT** — `1920x1080` / `4.76 Mbps` / `IPv4` / 起播 `3442ms` / 速度 `562 KB/s` (`iptv-org-index`)
- **Fox (United States) WXMI** — `1920x1080` / `4.92 Mbps` / `IPv4` / 起播 `3837ms` / 速度 `540 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `5.14 Mbps` / `IPv4` / 起播 `3432ms` / 速度 `543 KB/s` (`iptv-org-index`)
- **Fox Sports News** — `1920x1080` / `3.89 Mbps` / `IPv4` / 起播 `1846ms` / 速度 `311 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `4.89 Mbps` / `IPv4` / 起播 `3149ms` / 速度 `595 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.21 Mbps` / `IPv4` / 起播 `3195ms` / 速度 `529 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.08 Mbps` / `IPv4` / 起播 `2771ms` / 速度 `531 KB/s` (`iptv-org-index`)
- **France 24 English** — `1920x1080` / `5.68 Mbps` / `IPv4` / 起播 `2322ms` / 速度 `1195 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `3.87 Mbps` / `IPv4` / 起播 `3199ms` / 速度 `617 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.86 Mbps` / `IPv4` / 起播 `2581ms` / 速度 `2698 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.86 Mbps` / `IPv4` / 起播 `2245ms` / 速度 `1855 KB/s` (`Free-TV-IPTV`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.38 Mbps` / `IPv4` / 起播 `2816ms` / 速度 `539 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.54 Mbps` / `IPv4` / 起播 `2726ms` / 速度 `1883 KB/s` (`Free-TV-IPTV`)

### 1080P · 日韩频道 (16)
- **CNNj** — `1920x1080` / `1.38 Mbps` / `IPv4` / 起播 `483ms` / 速度 `726 KB/s` (`iptv-org-jp`)
- **Cartoon Network (Japan)** — `1920x1080` / `2.19 Mbps` / `IPv4` / 起播 `479ms` / 速度 `734 KB/s` (`iptv-org-jp`)
- **Disney Channel (Japan)** — `1920x1080` / `2.17 Mbps` / `IPv4` / 起播 `484ms` / 速度 `717 KB/s` (`iptv-org-jp`)
- **MTV (Japan)** — `1920x1080` / `1.40 Mbps` / `IPv4` / 起播 `470ms` / 速度 `742 KB/s` (`iptv-org-jp`)
- **NHK General TV** — `1440x1080` / `16.48 Mbps` / `IPv4` / 起播 `1632ms` / 速度 `2065 KB/s` (`iptv-org-jp`)
- **NHK World-Japan** — `1920x1080` / `5.43 Mbps` / `IPv4` / 起播 `2324ms` / 速度 `2020 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `17.34 Mbps` / `IPv4` / 起播 `1310ms` / 速度 `1462 KB/s` (`iptv-org-jp`)
- **TV-U Yamagata** — `1440x1080` / `15.93 Mbps` / `IPv4` / 起播 `1245ms` / 速度 `1912 KB/s` (`iptv-org-jp`)
- **Arirang TV** — `1920x1080` / `3.01 Mbps` / `IPv4` / 起播 `749ms` / 速度 `1750 KB/s` (`suxuang-ipv6`)
- **Arirang UN** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `1731ms` / 速度 `1290 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `10.43 Mbps` / `IPv4` / 起播 `3861ms` / 速度 `665 KB/s` (`iptv-org-index`)
- **Gugak TV** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `1950ms` / 速度 `2370 KB/s` (`iptv-org-kr`)
- **Gugbang TV** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `1090ms` / 速度 `1399 KB/s` (`iptv-org-kr`)
- **KTV (South Korea)** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `1863ms` / 速度 `1934 KB/s` (`iptv-org-kr`)
- **OUN** — `1920x1080` / `2.22 Mbps` / `IPv4` / 起播 `1638ms` / 速度 `298 KB/s` (`iptv-org-kr`)
- **TBS TV** — `1920x1080` / `5.07 Mbps` / `IPv4` / 起播 `1709ms` / 速度 `1229 KB/s` (`iptv-org-kr`)

### 720P · 国内与港台 (8)
- **TVB无线新闻** — `1280x720` / `1.72 Mbps` / `IPv4` / 起播 `2010ms` / 速度 `1178 KB/s` (`Guovin-iptv-api`)
- **凤凰资讯** — `720P` / `IPv4` / 起播 `322ms` / 速度 `428 KB/s` (`suxuang-ipv4`)
- **凤凰香港** — `720P` / `IPv4` / 起播 `321ms` / 速度 `1159 KB/s` (`suxuang-ipv4`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `391ms` / 速度 `2182 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `426ms` / 速度 `1412 KB/s` (`suxuang-ipv4`)
- **纬来体育** — `1280x720` / `1.04 Mbps` / `IPv4` / 起播 `2507ms` / 速度 `341 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `416ms` / 速度 `2202 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.33 Mbps` / `IPv4` / 起播 `441ms` / 速度 `2565 KB/s` (`suxuang-ipv6`)

### 720P · 海外频道 (28)
- **BBC News** — `1280x720` / `4.95 Mbps` / `IPv4` / 起播 `1127ms` / 速度 `2774 KB/s` (`Free-TV-IPTV`)
- **CBeebies Asia Vietnam** — `720P` / `IPv4` / 起播 `620ms` / 速度 `507 KB/s` (`iptv-org-index`)
- **HBO Asia** — `720P` / `IPv4` / 起播 `366ms` / 速度 `250 KB/s` (`iptv-org-index`)
- **ABC News** — `1280x720` / `1.16 Mbps` / `IPv4` / 起播 `1546ms` / 速度 `3398 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `1.27 Mbps` / `IPv4` / 起播 `907ms` / 速度 `2826 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.03 Mbps` / `IPv4` / 起播 `2804ms` / 速度 `1524 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.35 Mbps` / `IPv4` / 起播 `2645ms` / 速度 `2664 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.32 Mbps` / `IPv4` / 起播 `2738ms` / 速度 `3079 KB/s` (`iptv-org-index`)
- **Discovery Channel Southeast Asia** — `720P` / `IPv4` / 起播 `3969ms` / 速度 `251 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.45 Mbps` / `IPv4` / 起播 `3395ms` / 速度 `573 KB/s` (`Free-TV-IPTV`)
- **FOX Live Now** — `1280x720` / `2.43 Mbps` / `IPv4` / 起播 `2115ms` / 速度 `3059 KB/s` (`Free-TV-IPTV`)
- **Fox (United States) KBSI** — `1280x720` / `10.41 Mbps` / `IPv4` / 起播 `2262ms` / 速度 `4609 KB/s` (`iptv-org-index`)
- **Fox (United States) WFTX-TV** — `1280x720` / `1.65 Mbps` / `IPv4` / 起播 `2300ms` / 速度 `3450 KB/s` (`iptv-org-index`)
- **Fox (United States) WXXV-TV** — `1280x720` / `3.29 Mbps` / `IPv4` / 起播 `2607ms` / 速度 `2638 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `3.96 Mbps` / `IPv4` / 起播 `1773ms` / 速度 `510 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `1.43 Mbps` / `IPv4` / 起播 `3343ms` / 速度 `479 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `4.11 Mbps` / `IPv4` / 起播 `3306ms` / 速度 `623 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `3243ms` / 速度 `468 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.83 Mbps` / `IPv4` / 起播 `4011ms` / 速度 `551 KB/s` (`iptv-org-index`)
- **NHK World Premium** — `1280x720` / `1.51 Mbps` / `IPv4` / 起播 `1588ms` / 速度 `1846 KB/s` (`iptv-org-index`)
- **Weathernews** — `1280x720` / `1.55 Mbps` / `IPv4` / 起播 `1064ms` / 速度 `1356 KB/s` (`iptv-org-jp`)
- **Arirang World** — `1280x720` / `2.27 Mbps` / `IPv4` / 起播 `922ms` / 速度 `497 KB/s` (`Free-TV-IPTV`)
- **KBS TV** — `1280x720` / `3.06 Mbps` / `IPv4` / 起播 `3063ms` / 速度 `953 KB/s` (`iptv-org-index`)
- **NBS** — `1280x720` / `1.63 Mbps` / `IPv4` / 起播 `1934ms` / 速度 `1784 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.22 Mbps` / `IPv4` / 起播 `1243ms` / 速度 `2239 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.73 Mbps` / `IPv4` / 起播 `741ms` / 速度 `4044 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `4.18 Mbps` / `IPv4` / 起播 `754ms` / 速度 `2392 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `1.82 Mbps` / `IPv4` / 起播 `696ms` / 速度 `1932 KB/s` (`iptv-org-kr`)

### 北京地方 · IPv6(家里/移动5G) (8)
- **BRTV体育休闲** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV新闻** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV文艺** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV纪实科教** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV影视** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV财经** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV生活** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV国际** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
