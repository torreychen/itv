# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-20 21:22:51`
- **耗时**: `134.5s`
- **真播 + 清晰度通过率**: `534 / 1819` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 26 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV5、CCTV5+、CCTV6、CCTV7 等 (26 个) |
| 全国卫视 | 37 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (37 个) |
| 河北地方 | 1 | 河北4K |
| 港台频道 | 22 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (22 个) |
| HBO频道 | 12 | HBO Family Latin America HD、HBO Signature Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO (Czech Republic) 等 (12 个) |
| BBC频道 | 18 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth US、BBC First Turkiye 等 (18 个) |
| 欧美新闻财经 | 62 | ABC News、ABC News (Australia)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg 等 (62 个) |
| 日本频道 | 7 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 15 | ABN、Arirang TV、Arirang UN、Arirang World、EBS Cinema、EBS Musika、EbS、EbS+ 等 (15 个) |

## 淘汰原因统计

- `URLError`: 491 条
- `SD N`: 124 条
- `HTTP 404`: 123 条
- `HTTP 403`: 110 条
- `slow speed N`: 67 条
- `HTML page`: 65 条
- `TimeoutError`: 64 条
- `low bitrate N`: 49 条
- `HTTP 429`: 43 条
- `HTTP 500`: 40 条
- `slow startup N`: 17 条
- `VOD/loop playlist`: 16 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 49 |
| 备用源 · 移动IPv6 | 3 |
| 备用源 · 国内公网(vbskycn) | 11 |
| 备用源 · 国内公网(suxuang) | 7 |
| 备用源 · 国内公网(ChinaIPTV) | 2 |
| 备用源 · 国内公网(Guovin) | 48 |
| 备用源 · 海外官方(Free-TV) | 13 |
| 备用源 · 海外(iptv-org) | 7 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (26)
- **CCTV1** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `270ms` / 速度 `2760 KB/s` (`best-fan-all`)
- **CCTV2** — `1920x1080` / `8.73 Mbps` / `IPv4` / 起播 `1038ms` / 速度 `431 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `3.83 Mbps` / `IPv4` / 起播 `269ms` / 速度 `2669 KB/s` (`best-fan-all`)
- **CCTV4** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `275ms` / 速度 `2761 KB/s` (`Guovin-iptv-api`)
- **CCTV5** — `1920x1080` / `3.13 Mbps` / `IPv4` / 起播 `331ms` / 速度 `2505 KB/s` (`Guovin-iptv-api`)
- **CCTV5+** — `1920x1080` / `13.39 Mbps` / `IPv4` / 起播 `1004ms` / 速度 `612 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `9.33 Mbps` / `IPv4` / 起播 `1157ms` / 速度 `378 KB/s` (`best-fan-all`)
- **CCTV7** — `1920x1080` / `3.18 Mbps` / `IPv4` / 起播 `280ms` / 速度 `2756 KB/s` (`best-fan-all`)
- **CCTV8** — `1920x1080` / `8.87 Mbps` / `IPv4` / 起播 `1097ms` / 速度 `548 KB/s` (`best-fan-all`)
- **CCTV9** — `1920x1080` / `3.16 Mbps` / `IPv4` / 起播 `264ms` / 速度 `2741 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `3.15 Mbps` / `IPv4` / 起播 `289ms` / 速度 `2885 KB/s` (`Guovin-iptv-api`)
- **CCTV11** — `1920x1080` / `2.99 Mbps` / `IPv4` / 起播 `261ms` / 速度 `2744 KB/s` (`best-fan-all`)
- **CCTV12** — `1920x1080` / `8.79 Mbps` / `IPv4` / 起播 `1039ms` / 速度 `566 KB/s` (`best-fan-all`)
- **CCTV13** — `1920x1080` / `3.02 Mbps` / `IPv4` / 起播 `259ms` / 速度 `2713 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1035ms` / 速度 `424 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1034ms` / 速度 `428 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `3.86 Mbps` / `IPv4` / 起播 `314ms` / 速度 `2648 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `10.46 Mbps` / `IPv4` / 起播 `1021ms` / 速度 `434 KB/s` (`best-fan-all`)
- **CCTV央视高网** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1177ms` / 速度 `325 KB/s` (`suxuang-ipv6`)
- **CGTN** — `1920x1080` / `4.89 Mbps` / `IPv4` / 起播 `444ms` / 速度 `8230 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `514ms` / 速度 `6204 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.44 Mbps` / `IPv4` / 起播 `245ms` / 速度 `7549 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `904ms` / 速度 `7971 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `137ms` / 速度 `7234 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `314ms` / 速度 `6700 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `516ms` / 速度 `5561 KB/s` (`iptv-org-index`)

### 全国卫视 (37)
- **北京卫视** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `269ms` / 速度 `2823 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `8.63 Mbps` / `IPv4` / 起播 `1116ms` / 速度 `508 KB/s` (`best-fan-all`)
- **浙江卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `270ms` / 速度 `2722 KB/s` (`Guovin-iptv-api`)
- **江苏卫视** — `3840x2160` / `5.61 Mbps` / `IPv4` / 起播 `2814ms` / 速度 `519 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `280ms` / 速度 `2710 KB/s` (`Guovin-iptv-api`)
- **深圳卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1044ms` / 速度 `433 KB/s` (`best-fan-all`)
- **广东卫视** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `273ms` / 速度 `2719 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `3.70 Mbps` / `IPv4` / 起播 `264ms` / 速度 `2609 KB/s` (`Guovin-iptv-api`)
- **河北卫视** — `3840x2160` / `7.47 Mbps` / `IPv4` / 起播 `2103ms` / 速度 `457 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `10.46 Mbps` / `IPv4` / 起播 `1197ms` / 速度 `385 KB/s` (`best-fan-all`)
- **安徽卫视** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `306ms` / 速度 `3005 KB/s` (`Guovin-iptv-api`)
- **湖北卫视** — `1920x1080` / `3.06 Mbps` / `IPv4` / 起播 `288ms` / 速度 `2724 KB/s` (`Guovin-iptv-api`)
- **黑龙江卫视** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `271ms` / 速度 `2632 KB/s` (`best-fan-all`)
- **辽宁卫视** — `1920x1080` / `8.90 Mbps` / `IPv4` / 起播 `1029ms` / 速度 `436 KB/s` (`best-fan-all`)
- **四川卫视** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `265ms` / 速度 `2726 KB/s` (`Guovin-iptv-api`)
- **河南卫视** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `263ms` / 速度 `2702 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — `1920x1080` / `3.50 Mbps` / `IPv4` / 起播 `267ms` / 速度 `2727 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `275ms` / 速度 `2840 KB/s` (`best-fan-all`)
- **东南卫视** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `299ms` / 速度 `2955 KB/s` (`Guovin-iptv-api`)
- **云南卫视** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `224ms` / 速度 `2981 KB/s` (`Guovin-iptv-api`)
- **贵州卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1483ms` / 速度 `430 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `3.57 Mbps` / `IPv4` / 起播 `215ms` / 速度 `2980 KB/s` (`best-fan-all`)
- **山西卫视** — `1920x1080` / `10.09 Mbps` / `IPv4` / 起播 `1117ms` / 速度 `408 KB/s` (`vbskycn-ipv4`)
- **陕西卫视** — `1920x1080` / `3.20 Mbps` / `IPv4` / 起播 `225ms` / 速度 `2942 KB/s` (`Guovin-iptv-api`)
- **吉林卫视** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `269ms` / 速度 `2683 KB/s` (`Guovin-iptv-api`)
- **内蒙古卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `234ms` / 速度 `2986 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `2.87 Mbps` / `IPv4` / 起播 `270ms` / 速度 `2724 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `9.50 Mbps` / `IPv4` / 起播 `1049ms` / 速度 `562 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `314ms` / 速度 `2661 KB/s` (`Guovin-iptv-api`)
- **新疆卫视** — `1920x1080` / `3.69 Mbps` / `IPv4` / 起播 `319ms` / 速度 `2708 KB/s` (`best-fan-all`)
- **西藏卫视** — `1920x1080` / `7.98 Mbps` / `IPv4` / 起播 `1092ms` / 速度 `402 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `2616ms` / 速度 `437 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `223ms` / 速度 `2982 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `4.23 Mbps` / `IPv4` / 起播 `261ms` / 速度 `2683 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.14 Mbps` / `IPv4` / 起播 `269ms` / 速度 `2766 KB/s` (`best-fan-all`)
- **延边卫视** — `1920x1080` / `1.86 Mbps` / `IPv4` / 起播 `2912ms` / 速度 `3558 KB/s` (`best-fan-all`)
- **金鹰卡通** — `720P` / `3.67 Mbps` / `IPv4` / 起播 `1364ms` / 速度 `325 KB/s` (`best-fan-all`)

### 河北地方 (1)
- **河北4K** — `3840x2160` / `7.44 Mbps` / `IPv4` / 起播 `1505ms` / 速度 `421 KB/s` (`suxuang-ipv4`)

### 港台频道 (22)
- **TVB翡翠台** — `3840x2160` / `15.60 Mbps` / `IPv4` / 起播 `730ms` / 速度 `3573 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `2.60 Mbps` / `IPv4` / 起播 `664ms` / 速度 `2481 KB/s` (`suxuang-ipv6`)
- **TVB Plus** — `1920x1080` / `1.23 Mbps` / `IPv4` / 起播 `846ms` / 速度 `1717 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `3.89 Mbps` / `IPv4` / 起播 `366ms` / 速度 `3197 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.58 Mbps` / `IPv4` / 起播 `458ms` / 速度 `3446 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `3.25 Mbps` / `IPv4` / 起播 `546ms` / 速度 `3265 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `673ms` / 速度 `2710 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `519ms` / 速度 `2610 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.17 Mbps` / `IPv4` / 起播 `339ms` / 速度 `2701 KB/s` (`suxuang-ipv4`)
- **港台电视32** — `1920x1080` / `5.24 Mbps` / `IPv4` / 起播 `451ms` / 速度 `2488 KB/s` (`suxuang-ipv4`)
- **TVBS亚洲** — `1920x1080` / `2.70 Mbps` / `IPv4` / 起播 `432ms` / 速度 `1951 KB/s` (`ChinaIPTV`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `949ms` / 速度 `268 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `969ms` / 速度 `248 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.05 Mbps` / `IPv4` / 起播 `301ms` / 速度 `1601 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `946ms` / 速度 `267 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.18 Mbps` / `IPv4` / 起播 `308ms` / 速度 `381 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.22 Mbps` / `IPv4` / 起播 `305ms` / 速度 `824 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.26 Mbps` / `IPv4` / 起播 `1681ms` / 速度 `299 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `473ms` / 速度 `2825 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `600ms` / 速度 `2238 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.74 Mbps` / `IPv4` / 起播 `539ms` / 速度 `2902 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `502ms` / 速度 `2933 KB/s` (`suxuang-ipv4`)

### HBO频道 (12)
- **HBO Family Latin America HD** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `2125ms` / 速度 `1543 KB/s` (`iptv-org-index`)
- **HBO Signature Latin America** — `1920x1080` / `4.33 Mbps` / `IPv4` / 起播 `2233ms` / 速度 `1207 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `545ms` / 速度 `819 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.19 Mbps` / `IPv4` / 起播 `691ms` / 速度 `947 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.81 Mbps` / `IPv4` / 起播 `445ms` / 速度 `1633 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `546ms` / 速度 `833 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.15 Mbps` / `IPv4` / 起播 `656ms` / 速度 `979 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.20 Mbps` / `IPv4` / 起播 `538ms` / 速度 `842 KB/s` (`iptv-org-index`)
- **HBO Latin America** — `1920x1080` / `3.15 Mbps` / `IPv4` / 起播 `2120ms` / 速度 `1330 KB/s` (`iptv-org-index`)
- **HBO Pop Latin America** — `1920x1080` / `3.71 Mbps` / `IPv4` / 起播 `1444ms` / 速度 `1241 KB/s` (`iptv-org-index`)
- **HBO Xtreme Latin America** — `1920x1080` / `3.50 Mbps` / `IPv4` / 起播 `1831ms` / 速度 `1443 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `3.07 Mbps` / `IPv4` / 起播 `1296ms` / 速度 `1387 KB/s` (`iptv-org-index`)

### BBC频道 (18)
- **BBC America** — `1920x1080` / `4.84 Mbps` / `IPv4` / 起播 `321ms` / 速度 `2078 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.71 Mbps` / `IPv4` / 起播 `167ms` / 速度 `7442 KB/s` (`iptv-org-index`)
- **BBC Drama US** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `368ms` / 速度 `7888 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.21 Mbps` / `IPv4` / 起播 `120ms` / 速度 `7182 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `517ms` / 速度 `881 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.79 Mbps` / `IPv4` / 起播 `527ms` / 速度 `1115 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `3.37 Mbps` / `IPv4` / 起播 `305ms` / 速度 `3313 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.18 Mbps` / `IPv4` / 起播 `524ms` / 速度 `1036 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.58 Mbps` / `IPv4` / 起播 `389ms` / 速度 `3227 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.21 Mbps` / `IPv4` / 起播 `287ms` / 速度 `5837 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.22 Mbps` / `IPv4` / 起播 `249ms` / 速度 `3895 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `6.28 Mbps` / `IPv4` / 起播 `189ms` / 速度 `3452 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.27 Mbps` / `IPv4` / 起播 `807ms` / 速度 `490 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `3.35 Mbps` / `IPv4` / 起播 `307ms` / 速度 `2838 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.45 Mbps` / `IPv4` / 起播 `1340ms` / 速度 `1256 KB/s` (`iptv-org-index`)
- **BBC One** — `1280x720` / `5.37 Mbps` / `IPv4` / 起播 `1550ms` / 速度 `1258 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.52 Mbps` / `IPv4` / 起播 `1136ms` / 速度 `8856 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.55 Mbps` / `IPv4` / 起播 `1000ms` / 速度 `1217 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (62)
- **ABC News** — `1280x720` / `3.31 Mbps` / `IPv4` / 起播 `1194ms` / 速度 `3337 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `4.07 Mbps` / `IPv4` / 起播 `1019ms` / 速度 `3646 KB/s` (`iptv-org-index`)
- **ABC News Live** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `923ms` / 速度 `2713 KB/s` (`suxuang-ipv6`)
- **ABC News Live 1** — `1920x1080` / `5.05 Mbps` / `IPv4` / 起播 `591ms` / 速度 `838 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.44 Mbps` / `IPv4` / 起播 `210ms` / 速度 `3190 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.30 Mbps` / `IPv4` / 起播 `728ms` / 速度 `3379 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.85 Mbps` / `IPv4` / 起播 `945ms` / 速度 `657 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.77 Mbps` / `IPv4` / 起播 `280ms` / 速度 `3550 KB/s` (`Free-TV-IPTV`)
- **Bloomberg HT** — `1280x720` / `0.87 Mbps` / `IPv4` / 起播 `2145ms` / 速度 `1443 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `253ms` / 速度 `3784 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `3.71 Mbps` / `IPv4` / 起播 `224ms` / 速度 `5302 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1920x1080` / `2.76 Mbps` / `IPv4` / 起播 `303ms` / 速度 `2076 KB/s` (`iptv-org-index`)
- **Bloomberg TV +** — `3840x2160` / `10.04 Mbps` / `IPv4` / 起播 `340ms` / 速度 `4494 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `3.10 Mbps` / `IPv4` / 起播 `292ms` / 速度 `4275 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `4.89 Mbps` / `IPv4` / 起播 `974ms` / 速度 `2105 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.49 Mbps` / `IPv4` / 起播 `463ms` / 速度 `7673 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `4.99 Mbps` / `IPv4` / 起播 `126ms` / 速度 `7637 KB/s` (`suxuang-ipv6`)
- **CNBC Asia** — `1920x1080` / `5.33 Mbps` / `IPv4` / 起播 `4097ms` / 速度 `505 KB/s` (`iptv-org-index`)
- **CNBC Europe** — `1920x1080` / `4.34 Mbps` / `IPv4` / 起播 `496ms` / 速度 `2755 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `359ms` / 速度 `7062 KB/s` (`iptv-org-index`)
- **CNBC-e** — `1920x1080` / `1.25 Mbps` / `IPv4` / 起播 `2969ms` / 速度 `883 KB/s` (`iptv-org-index`)
- **CNN** — `1920x1080` / `1.08 Mbps` / `IPv4` / 起播 `874ms` / 速度 `361 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.49 Mbps` / `IPv4` / 起播 `403ms` / 速度 `4546 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.19 Mbps` / `IPv4` / 起播 `706ms` / 速度 `2637 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.35 Mbps` / `IPv4` / 起播 `864ms` / 速度 `4959 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.29 Mbps` / `IPv4` / 起播 `396ms` / 速度 `2960 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `7.95 Mbps` / `IPv4` / 起播 `808ms` / 速度 `5203 KB/s` (`iptv-org-index`)
- **DW English** — `1920x1080` / `5.29 Mbps` / `IPv4` / 起播 `459ms` / 速度 `4140 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `5.58 Mbps` / `IPv4` / 起播 `587ms` / 速度 `2018 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (Norway)** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `807ms` / 速度 `1055 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.89 Mbps` / `IPv4` / 起播 `643ms` / 速度 `1373 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `5.10 Mbps` / `IPv4` / 起播 `307ms` / 速度 `1735 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `305ms` / 速度 `2811 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `2.29 Mbps` / `IPv4` / 起播 `1433ms` / 速度 `420 KB/s` (`iptv-org-index`)
- **Discovery World** — `1920x1080` / `2.61 Mbps` / `IPv4` / 起播 `538ms` / 速度 `432 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.49 Mbps` / `IPv4` / 起播 `1077ms` / 速度 `1198 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `2.07 Mbps` / `IPv4` / 起播 `865ms` / 速度 `863 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.21 Mbps` / `IPv4` / 起播 `118ms` / 速度 `7548 KB/s` (`Free-TV-IPTV`)
- **Fox Soul** — `1920x1080` / `4.77 Mbps` / `IPv4` / 起播 `246ms` / 速度 `5503 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1920x1080` / `6.99 Mbps` / `IPv4` / 起播 `682ms` / 速度 `1102 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `4.72 Mbps` / `IPv4` / 起播 `371ms` / 速度 `3483 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.71 Mbps` / `IPv4` / 起播 `732ms` / 速度 `1336 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `5.31 Mbps` / `IPv4` / 起播 `257ms` / 速度 `4725 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.54 Mbps` / `IPv4` / 起播 `599ms` / 速度 `1634 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.46 Mbps` / `IPv4` / 起播 `243ms` / 速度 `3817 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.78 Mbps` / `IPv4` / 起播 `213ms` / 速度 `5255 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.53 Mbps` / `IPv4` / 起播 `369ms` / 速度 `2871 KB/s` (`Free-TV-IPTV`)
- **National Geographic (Bulgaria)** — `720P` / `IPv4` / 起播 `1774ms` / 速度 `383 KB/s` (`iptv-org-index`)
- **National Geographic (Sweden)** — `1920x1080` / `5.85 Mbps` / `IPv4` / 起播 `719ms` / 速度 `1107 KB/s` (`iptv-org-index`)
- **National Geographic (United States)** — `1280x720` / `1.02 Mbps` / `IPv4` / 起播 `861ms` / 速度 `722 KB/s` (`iptv-org-index`)
- **National Geographic Wild (Bulgaria)** — `720P` / `IPv4` / 起播 `882ms` / 速度 `374 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `2.22 Mbps` / `IPv4` / 起播 `306ms` / 速度 `2134 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `4.08 Mbps` / `IPv4` / 起播 `382ms` / 速度 `7814 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `111ms` / 速度 `7995 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `3.23 Mbps` / `IPv4` / 起播 `268ms` / 速度 `8465 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `1.42 Mbps` / `IPv4` / 起播 `238ms` / 速度 `7350 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `2.43 Mbps` / `IPv4` / 起播 `250ms` / 速度 `5899 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.31 Mbps` / `IPv4` / 起播 `439ms` / 速度 `3224 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `230ms` / 速度 `7948 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `278ms` / 速度 `6797 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.78 Mbps` / `IPv4` / 起播 `512ms` / 速度 `1488 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `420ms` / 速度 `2572 KB/s` (`Free-TV-IPTV`)

### 日本频道 (7)
- **Animax Asia India** — `1920x1080` / `4.88 Mbps` / `IPv4` / 起播 `500ms` / 速度 `1441 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.52 Mbps` / `IPv4` / 起播 `2029ms` / 速度 `2921 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.54 Mbps` / `IPv4` / 起播 `739ms` / 速度 `5331 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `2257ms` / 速度 `530 KB/s` (`iptv-org-index`)
- **TV-U Yamagata** — `1440x1080` / `16.40 Mbps` / `IPv4` / 起播 `1334ms` / 速度 `1201 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.39 Mbps` / `IPv4` / 起播 `1494ms` / 速度 `648 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `16.08 Mbps` / `IPv4` / 起播 `1379ms` / 速度 `3075 KB/s` (`iptv-org-jp`)

### 韩国频道 (15)
- **ABN** — `1280x720` / `1.21 Mbps` / `IPv4` / 起播 `2551ms` / 速度 `678 KB/s` (`iptv-org-kr`)
- **Arirang TV** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `1538ms` / 速度 `501 KB/s` (`suxuang-ipv6`)
- **Arirang UN** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `2581ms` / 速度 `568 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.93 Mbps` / `IPv4` / 起播 `1620ms` / 速度 `469 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.49 Mbps` / `IPv4` / 起播 `383ms` / 速度 `6039 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.44 Mbps` / `IPv4` / 起播 `1376ms` / 速度 `6178 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `10.36 Mbps` / `IPv4` / 起播 `1188ms` / 速度 `1278 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `9.93 Mbps` / `IPv4` / 起播 `1176ms` / 速度 `1994 KB/s` (`iptv-org-index`)
- **KBS TV** — `1280x720` / `3.84 Mbps` / `IPv4` / 起播 `1098ms` / 速度 `1580 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `4.24 Mbps` / `IPv4` / 起播 `1644ms` / 速度 `324 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.10 Mbps` / `IPv4` / 起播 `1830ms` / 速度 `506 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.67 Mbps` / `IPv4` / 起播 `759ms` / 速度 `1767 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `4.75 Mbps` / `IPv4` / 起播 `2859ms` / 速度 `548 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.13 Mbps` / `IPv4` / 起播 `3008ms` / 速度 `522 KB/s` (`iptv-org-kr`)
- **WBC TV** — `1920x1080` / `2.86 Mbps` / `IPv4` / 起播 `4123ms` / 速度 `674 KB/s` (`iptv-org-kr`)
