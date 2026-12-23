# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-23 05:35:46`
- **耗时**: `133.5s`
- **真播 + 清晰度通过率**: `463 / 1712` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 27 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (27 个) |
| 全国卫视 | 36 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (36 个) |
| 河北地方 | 6 | 河北4K、邯郸新闻、邯郸科技教育、邯郸公共频道、邢台生活、邢台综合 |
| 港台频道 | 23 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (23 个) |
| HBO频道 | 11 | HBO Family Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO (Czech Republic)、HBO Comedy 等 (11 个) |
| BBC频道 | 19 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth Middle East、BBC Earth US 等 (19 个) |
| 欧美新闻财经 | 66 | ABC News (Australia)、ABC News (India)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg 等 (66 个) |
| 日本频道 | 7 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、Sakuranbo TV、TV-U Yamagata、Weathernews |
| 韩国频道 | 13 | Arirang TV、Arirang World、EBS Cinema、EBS Musika、EbS、EbS+、Gugbang TV、KBS TV 等 (13 个) |

## 淘汰原因统计

- `URLError`: 497 条
- `HTTP 404`: 117 条
- `HTTP 403`: 99 条
- `slow speed N`: 82 条
- `HTML page`: 64 条
- `SD N`: 61 条
- `TimeoutError`: 61 条
- `slow startup N`: 49 条
- `HTTP 429`: 43 条
- `HTTP 500`: 41 条
- `low bitrate N`: 31 条
- `VOD/loop playlist`: 14 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 40 |
| 备用源 · 移动IPv6 | 5 |
| 备用源 · 国内公网(vbskycn) | 7 |
| 备用源 · 国内公网(suxuang) | 9 |
| 备用源 · 国内公网(ChinaIPTV) | 4 |
| 备用源 · 国内公网(Guovin) | 52 |
| 备用源 · 海外官方(Free-TV) | 8 |
| 备用源 · 海外(iptv-org) | 7 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (27)
- **CCTV1** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `342ms` / 速度 `2733 KB/s` (`Guovin-iptv-api`)
- **CCTV2** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `281ms` / 速度 `2700 KB/s` (`Guovin-iptv-api`)
- **CCTV3** — `1920x1080` / `3.50 Mbps` / `IPv4` / 起播 `259ms` / 速度 `2722 KB/s` (`Guovin-iptv-api`)
- **CCTV4** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1011ms` / 速度 `346 KB/s` (`best-fan-all`)
- **CCTV4K** — `1920x1080` / `3.07 Mbps` / `IPv4` / 起播 `224ms` / 速度 `3929 KB/s` (`best-fan-all`)
- **CCTV5** — `1920x1080` / `3.43 Mbps` / `IPv4` / 起播 `314ms` / 速度 `2701 KB/s` (`Guovin-iptv-api`)
- **CCTV5+** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `307ms` / 速度 `2671 KB/s` (`Guovin-iptv-api`)
- **CCTV6** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1246ms` / 速度 `353 KB/s` (`best-fan-all`)
- **CCTV7** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `263ms` / 速度 `2707 KB/s` (`Guovin-iptv-api`)
- **CCTV8** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1243ms` / 速度 `432 KB/s` (`best-fan-all`)
- **CCTV8K** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `270ms` / 速度 `2720 KB/s` (`iptv-org-index`)
- **CCTV9** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `270ms` / 速度 `2690 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `10.43 Mbps` / `IPv4` / 起播 `1217ms` / 速度 `507 KB/s` (`best-fan-all`)
- **CCTV11** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1518ms` / 速度 `408 KB/s` (`best-fan-all`)
- **CCTV12** — `1920x1080` / `8.01 Mbps` / `IPv4` / 起播 `1343ms` / 速度 `482 KB/s` (`best-fan-all`)
- **CCTV13** — `1920x1080` / `3.42 Mbps` / `IPv4` / 起播 `332ms` / 速度 `2680 KB/s` (`Guovin-iptv-api`)
- **CCTV14** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `275ms` / 速度 `2699 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `339ms` / 速度 `2721 KB/s` (`Guovin-iptv-api`)
- **CCTV16** — `1920x1080` / `3.18 Mbps` / `IPv4` / 起播 `323ms` / 速度 `1206 KB/s` (`Guovin-iptv-api`)
- **CCTV17** — `1280x720` / `1.58 Mbps` / `IPv4` / 起播 `323ms` / 速度 `2998 KB/s` (`Guovin-iptv-api`)
- **CGTN** — `1920x1080` / `5.19 Mbps` / `IPv4` / 起播 `452ms` / 速度 `8829 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `527ms` / 速度 `3294 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.50 Mbps` / `IPv4` / 起播 `477ms` / 速度 `7627 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.23 Mbps` / `IPv4` / 起播 `440ms` / 速度 `3026 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.60 Mbps` / `IPv4` / 起播 `225ms` / 速度 `8144 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `531ms` / 速度 `6575 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.09 Mbps` / `IPv4` / 起播 `339ms` / 速度 `3712 KB/s` (`iptv-org-index`)

### 全国卫视 (36)
- **北京卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `299ms` / 速度 `3441 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `263ms` / 速度 `2691 KB/s` (`Guovin-iptv-api`)
- **浙江卫视** — `1920x1080` / `7.99 Mbps` / `IPv4` / 起播 `1211ms` / 速度 `275 KB/s` (`best-fan-all`)
- **江苏卫视** — `3840x2160` / `6.41 Mbps` / `IPv4` / 起播 `2833ms` / 速度 `532 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `7.97 Mbps` / `IPv4` / 起播 `1260ms` / 速度 `443 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `261ms` / 速度 `2637 KB/s` (`Guovin-iptv-api`)
- **广东卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `269ms` / 速度 `2675 KB/s` (`best-fan-all`)
- **山东卫视** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `270ms` / 速度 `2693 KB/s` (`Guovin-iptv-api`)
- **河北卫视** — `3840x2160` / `7.67 Mbps` / `IPv4` / 起播 `1967ms` / 速度 `586 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `8.98 Mbps` / `IPv4` / 起播 `1216ms` / 速度 `248 KB/s` (`best-fan-all`)
- **安徽卫视** — `1920x1080` / `9.50 Mbps` / `IPv4` / 起播 `1478ms` / 速度 `544 KB/s` (`best-fan-all`)
- **湖北卫视** — `1920x1080` / `3.39 Mbps` / `IPv4` / 起播 `264ms` / 速度 `2707 KB/s` (`Guovin-iptv-api`)
- **黑龙江卫视** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1020ms` / 速度 `440 KB/s` (`best-fan-all`)
- **辽宁卫视** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `263ms` / 速度 `2688 KB/s` (`best-fan-all`)
- **四川卫视** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `261ms` / 速度 `2699 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1057ms` / 速度 `562 KB/s` (`best-fan-all`)
- **江西卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `267ms` / 速度 `2705 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `265ms` / 速度 `2698 KB/s` (`Guovin-iptv-api`)
- **东南卫视** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `270ms` / 速度 `2678 KB/s` (`Guovin-iptv-api`)
- **云南卫视** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `219ms` / 速度 `3312 KB/s` (`best-fan-all`)
- **贵州卫视** — `1920x1080` / `2.78 Mbps` / `IPv4` / 起播 `260ms` / 速度 `2696 KB/s` (`Guovin-iptv-api`)
- **广西卫视** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `262ms` / 速度 `2709 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `3.70 Mbps` / `IPv4` / 起播 `225ms` / 速度 `3445 KB/s` (`Guovin-iptv-api`)
- **陕西卫视** — `1920x1080` / `3.75 Mbps` / `IPv4` / 起播 `218ms` / 速度 `3434 KB/s` (`Guovin-iptv-api`)
- **吉林卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1053ms` / 速度 `414 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `278ms` / 速度 `2677 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `293ms` / 速度 `3464 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `3.47 Mbps` / `IPv4` / 起播 `265ms` / 速度 `2687 KB/s` (`Guovin-iptv-api`)
- **甘肃卫视** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `336ms` / 速度 `2676 KB/s` (`best-fan-all`)
- **新疆卫视** — `1920x1080` / `3.16 Mbps` / `IPv4` / 起播 `280ms` / 速度 `2851 KB/s` (`Guovin-iptv-api`)
- **西藏卫视** — `1920x1080` / `3.01 Mbps` / `IPv4` / 起播 `266ms` / 速度 `2676 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `4084ms` / 速度 `532 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `271ms` / 速度 `2729 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `3.82 Mbps` / `IPv4` / 起播 `260ms` / 速度 `2679 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.17 Mbps` / `IPv4` / 起播 `261ms` / 速度 `2687 KB/s` (`Guovin-iptv-api`)
- **延边卫视** — `1920x1080` / `1.87 Mbps` / `IPv4` / 起播 `2787ms` / 速度 `4746 KB/s` (`best-fan-all`)

### 河北地方 (6)
- **河北4K** — `3840x2160` / `7.42 Mbps` / `IPv4` / 起播 `1542ms` / 速度 `588 KB/s` (`suxuang-ipv4`)
- **邯郸新闻** — `1920x1080` / `1.04 Mbps` / `IPv4` / 起播 `2680ms` / 速度 `637 KB/s` (`vbskycn-ipv4`)
- **邯郸科技教育** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `2586ms` / 速度 `660 KB/s` (`vbskycn-ipv4`)
- **邯郸公共频道** — `1920x1080` / `0.86 Mbps` / `IPv4` / 起播 `2674ms` / 速度 `612 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `1.04 Mbps` / `IPv4` / 起播 `2861ms` / 速度 `617 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.73 Mbps` / `IPv4` / 起播 `1117ms` / 速度 `567 KB/s` (`suxuang-ipv4`)

### 港台频道 (23)
- **TVB翡翠台** — `3840x2160` / `15.75 Mbps` / `IPv4` / 起播 `322ms` / 速度 `5365 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `281ms` / 速度 `3382 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `4.55 Mbps` / `IPv4` / 起播 `303ms` / 速度 `3108 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `4.26 Mbps` / `IPv4` / 起播 `284ms` / 速度 `6188 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.87 Mbps` / `IPv4` / 起播 `236ms` / 速度 `5201 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `319ms` / 速度 `8309 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `343ms` / 速度 `2820 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `247ms` / 速度 `5794 KB/s` (`suxuang-ipv4`)
- **凤凰香港** — `720P` / `IPv4` / 起播 `516ms` / 速度 `385 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.27 Mbps` / `IPv4` / 起播 `530ms` / 速度 `6820 KB/s` (`suxuang-ipv6`)
- **港台电视32** — `1920x1080` / `4.91 Mbps` / `IPv4` / 起播 `303ms` / 速度 `2741 KB/s` (`suxuang-ipv4`)
- **TVBS亚洲** — `1920x1080` / `2.76 Mbps` / `IPv4` / 起播 `310ms` / 速度 `1874 KB/s` (`Guovin-iptv-api`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `957ms` / 速度 `302 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `954ms` / 速度 `246 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.19 Mbps` / `IPv4` / 起播 `307ms` / 速度 `1432 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `955ms` / 速度 `265 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.44 Mbps` / `IPv4` / 起播 `308ms` / 速度 `1954 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.17 Mbps` / `IPv4` / 起播 `301ms` / 速度 `279 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.24 Mbps` / `IPv4` / 起播 `1643ms` / 速度 `309 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `270ms` / 速度 `6522 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.89 Mbps` / `IPv4` / 起播 `426ms` / 速度 `2735 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `232ms` / 速度 `8677 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.35 Mbps` / `IPv4` / 起播 `452ms` / 速度 `2930 KB/s` (`suxuang-ipv4`)

### HBO频道 (11)
- **HBO Family Latin America** — `1920x1080` / `3.02 Mbps` / `IPv4` / 起播 `375ms` / 速度 `1778 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.11 Mbps` / `IPv4` / 起播 `549ms` / 速度 `1044 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.17 Mbps` / `IPv4` / 起播 `643ms` / 速度 `977 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.57 Mbps` / `IPv4` / 起播 `447ms` / 速度 `1776 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `529ms` / 速度 `1111 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.12 Mbps` / `IPv4` / 起播 `649ms` / 速度 `1204 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `541ms` / 速度 `1079 KB/s` (`iptv-org-index`)
- **HBO Comedy** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `704ms` / 速度 `1068 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.64 Mbps` / `IPv4` / 起播 `798ms` / 速度 `3436 KB/s` (`iptv-org-index`)
- **HBO Pop Latin America** — `1920x1080` / `1.02 Mbps` / `IPv4` / 起播 `55ms` / 速度 `8806 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `2.65 Mbps` / `IPv4` / 起播 `65ms` / 速度 `9049 KB/s` (`iptv-org-index`)

### BBC频道 (19)
- **BBC America** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `317ms` / 速度 `1968 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.38 Mbps` / `IPv4` / 起播 `435ms` / 速度 `2402 KB/s` (`Free-TV-IPTV`)
- **BBC Drama US** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `196ms` / 速度 `9441 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.51 Mbps` / `IPv4` / 起播 `124ms` / 速度 `5373 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `507ms` / 速度 `1138 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.83 Mbps` / `IPv4` / 起播 `542ms` / 速度 `1136 KB/s` (`iptv-org-index`)
- **BBC Earth Middle East** — `1920x1080` / `7.04 Mbps` / `IPv4` / 起播 `774ms` / 速度 `1002 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.49 Mbps` / `IPv4` / 起播 `726ms` / 速度 `1582 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.21 Mbps` / `IPv4` / 起播 `519ms` / 速度 `1142 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `525ms` / 速度 `3032 KB/s` (`iptv-org-index`)
- **BBC Four** — `1280x720` / `8.05 Mbps` / `IPv4` / 起播 `1609ms` / 速度 `1213 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.59 Mbps` / `IPv4` / 起播 `318ms` / 速度 `1591 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `302ms` / 速度 `3250 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.40 Mbps` / `IPv4` / 起播 `196ms` / 速度 `2612 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.11 Mbps` / `IPv4` / 起播 `732ms` / 速度 `1129 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `315ms` / 速度 `2774 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.28 Mbps` / `IPv4` / 起播 `1063ms` / 速度 `1278 KB/s` (`iptv-org-index`)
- **BBC One** — `1280x720` / `5.27 Mbps` / `IPv4` / 起播 `1361ms` / 速度 `1158 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.38 Mbps` / `IPv4` / 起播 `969ms` / 速度 `1169 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (66)
- **ABC News (Australia)** — `1280x720` / `1.89 Mbps` / `IPv4` / 起播 `353ms` / 速度 `5258 KB/s` (`iptv-org-index`)
- **ABC News (India)** — `1280x720` / `1.32 Mbps` / `IPv4` / 起播 `1291ms` / 速度 `6072 KB/s` (`iptv-org-index`)
- **ABC News Live** — `720P` / `2.46 Mbps` / `IPv4` / 起播 `300ms` / 速度 `5208 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `5.13 Mbps` / `IPv4` / 起播 `321ms` / 速度 `2662 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.28 Mbps` / `IPv4` / 起播 `168ms` / 速度 `5936 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.29 Mbps` / `IPv4` / 起播 `291ms` / 速度 `4281 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `5.05 Mbps` / `IPv4` / 起播 `910ms` / 速度 `675 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.36 Mbps` / `IPv4` / 起播 `180ms` / 速度 `7738 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.36 Mbps` / `IPv4` / 起播 `227ms` / 速度 `4272 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `0.89 Mbps` / `IPv4` / 起播 `2325ms` / 速度 `1420 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `3.65 Mbps` / `IPv4` / 起播 `170ms` / 速度 `8757 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `5.71 Mbps` / `IPv4` / 起播 `314ms` / 速度 `5045 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1280x720` / `1.39 Mbps` / `IPv4` / 起播 `296ms` / 速度 `7756 KB/s` (`Free-TV-IPTV`)
- **Bloomberg TV +** — `3840x2160` / `10.61 Mbps` / `IPv4` / 起播 `211ms` / 速度 `5886 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.27 Mbps` / `IPv4` / 起播 `226ms` / 速度 `7294 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `221ms` / 速度 `8560 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `4.64 Mbps` / `IPv4` / 起播 `437ms` / 速度 `2024 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.64 Mbps` / `IPv4` / 起播 `313ms` / 速度 `5601 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `4.74 Mbps` / `IPv4` / 起播 `80ms` / 速度 `8422 KB/s` (`iptv-org-index`)
- **CNBC Europe** — `1920x1080` / `4.22 Mbps` / `IPv4` / 起播 `405ms` / 速度 `2956 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `284ms` / 速度 `9906 KB/s` (`iptv-org-index`)
- **CNBC-e** — `1920x1080` / `1.70 Mbps` / `IPv4` / 起播 `2779ms` / 速度 `922 KB/s` (`iptv-org-index`)
- **CNN** — `1920x1080` / `1.09 Mbps` / `IPv4` / 起播 `860ms` / 速度 `414 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.33 Mbps` / `IPv4` / 起播 `410ms` / 速度 `3078 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `4.87 Mbps` / `IPv4` / 起播 `562ms` / 速度 `6766 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `604ms` / 速度 `3144 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.29 Mbps` / `IPv4` / 起播 `389ms` / 速度 `4900 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `4.59 Mbps` / `IPv4` / 起播 `323ms` / 速度 `5889 KB/s` (`Free-TV-IPTV`)
- **DW English** — `1920x1080` / `5.75 Mbps` / `IPv4` / 起播 `407ms` / 速度 `1189 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `6.12 Mbps` / `IPv4` / 起播 `733ms` / 速度 `1726 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (France)** — `1280x720` / `2.17 Mbps` / `IPv4` / 起播 `740ms` / 速度 `1033 KB/s` (`iptv-org-index`)
- **Discovery Channel (Norway)** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `702ms` / 速度 `1074 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.85 Mbps` / `IPv4` / 起播 `620ms` / 速度 `1372 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `4.88 Mbps` / `IPv4` / 起播 `302ms` / 速度 `2845 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `2.62 Mbps` / `IPv4` / 起播 `323ms` / 速度 `2157 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `2.53 Mbps` / `IPv4` / 起播 `1429ms` / 速度 `570 KB/s` (`iptv-org-index`)
- **Discovery World** — `1920x1080` / `2.59 Mbps` / `IPv4` / 起播 `730ms` / 速度 `276 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.57 Mbps` / `IPv4` / 起播 `1065ms` / 速度 `897 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `1.29 Mbps` / `IPv4` / 起播 `838ms` / 速度 `1130 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.51 Mbps` / `IPv4` / 起播 `119ms` / 速度 `5626 KB/s` (`Free-TV-IPTV`)
- **Fox News International** — `1920x1080` / `5.32 Mbps` / `IPv4` / 起播 `384ms` / 速度 `1974 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `5.34 Mbps` / `IPv4` / 起播 `236ms` / 速度 `6750 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1920x1080` / `4.31 Mbps` / `IPv4` / 起播 `659ms` / 速度 `1092 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `8.89 Mbps` / `IPv4` / 起播 `306ms` / 速度 `2876 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `4.63 Mbps` / `IPv4` / 起播 `363ms` / 速度 `4584 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.19 Mbps` / `IPv4` / 起播 `610ms` / 速度 `1957 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `5.23 Mbps` / `IPv4` / 起播 `366ms` / 速度 `5397 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `4.83 Mbps` / `IPv4` / 起播 `578ms` / 速度 `1484 KB/s` (`iptv-org-index`)
- **Investigation Discovery Europe** — `1280x720` / `3.49 Mbps` / `IPv4` / 起播 `676ms` / 速度 `1076 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.59 Mbps` / `IPv4` / 起播 `217ms` / 速度 `5996 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.75 Mbps` / `IPv4` / 起播 `220ms` / 速度 `4320 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.75 Mbps` / `IPv4` / 起播 `398ms` / 速度 `4837 KB/s` (`Free-TV-IPTV`)
- **National Geographic (Sweden)** — `1920x1080` / `5.07 Mbps` / `IPv4` / 起播 `737ms` / 速度 `1027 KB/s` (`iptv-org-index`)
- **National Geographic (United States)** — `1280x720` / `1.00 Mbps` / `IPv4` / 起播 `843ms` / 速度 `240 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `3.52 Mbps` / `IPv4` / 起播 `310ms` / 速度 `2597 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `4.09 Mbps` / `IPv4` / 起播 `337ms` / 速度 `8900 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `222ms` / 速度 `8464 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `1.04 Mbps` / `IPv4` / 起播 `316ms` / 速度 `8563 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `1.51 Mbps` / `IPv4` / 起播 `279ms` / 速度 `7852 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `1.18 Mbps` / `IPv4` / 起播 `199ms` / 速度 `8760 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.46 Mbps` / `IPv4` / 起播 `330ms` / 速度 `5807 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.59 Mbps` / `IPv4` / 起播 `219ms` / 速度 `7942 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.35 Mbps` / `IPv4` / 起播 `344ms` / 速度 `3957 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.46 Mbps` / `IPv4` / 起播 `427ms` / 速度 `1965 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.04 Mbps` / `IPv4` / 起播 `439ms` / 速度 `2914 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `4.27 Mbps` / `IPv4` / 起播 `1009ms` / 速度 `1568 KB/s` (`Free-TV-IPTV`)

### 日本频道 (7)
- **Animax Asia India** — `1920x1080` / `3.93 Mbps` / `IPv4` / 起播 `562ms` / 速度 `1266 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.01 Mbps` / `IPv4` / 起播 `1317ms` / 速度 `1290 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.56 Mbps` / `IPv4` / 起播 `1277ms` / 速度 `1274 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `4.08 Mbps` / `IPv4` / 起播 `2660ms` / 速度 `481 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `16.87 Mbps` / `IPv4` / 起播 `1420ms` / 速度 `1592 KB/s` (`iptv-org-jp`)
- **TV-U Yamagata** — `1440x1080` / `16.43 Mbps` / `IPv4` / 起播 `1118ms` / 速度 `1159 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `2.37 Mbps` / `IPv4` / 起播 `1129ms` / 速度 `669 KB/s` (`iptv-org-jp`)

### 韩国频道 (13)
- **Arirang TV** — `1920x1080` / `3.73 Mbps` / `IPv4` / 起播 `1888ms` / 速度 `482 KB/s` (`Free-TV-IPTV`)
- **Arirang World** — `1280x720` / `2.34 Mbps` / `IPv4` / 起播 `304ms` / 速度 `7199 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.54 Mbps` / `IPv4` / 起播 `343ms` / 速度 `2443 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.76 Mbps` / `IPv4` / 起播 `374ms` / 速度 `2669 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `9.93 Mbps` / `IPv4` / 起播 `1224ms` / 速度 `1894 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `9.99 Mbps` / `IPv4` / 起播 `1097ms` / 速度 `1794 KB/s` (`iptv-org-index`)
- **Gugbang TV** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `2329ms` / 速度 `390 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.16 Mbps` / `IPv4` / 起播 `1190ms` / 速度 `1898 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `3.88 Mbps` / `IPv4` / 起播 `1822ms` / 速度 `371 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.21 Mbps` / `IPv4` / 起播 `1840ms` / 速度 `509 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.68 Mbps` / `IPv4` / 起播 `558ms` / 速度 `11795 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `5.17 Mbps` / `IPv4` / 起播 `2538ms` / 速度 `515 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.09 Mbps` / `IPv4` / 起播 `2555ms` / 速度 `527 KB/s` (`iptv-org-kr`)
