# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-22 22:54:43`
- **耗时**: `133.5s`
- **真播 + 清晰度通过率**: `474 / 1742` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 26 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (26 个) |
| 全国卫视 | 36 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (36 个) |
| 河北地方 | 7 | 河北4K、河北农民、邯郸新闻、邯郸科技教育、邯郸公共频道、邢台生活、邢台综合 |
| 港台频道 | 23 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (23 个) |
| HBO频道 | 10 | HBO Asia、HBO Family Latin America、HBO 2、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3、HBO 3 (Poland)、HBO 等 (10 个) |
| BBC频道 | 18 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth US、BBC First Turkiye 等 (18 个) |
| 欧美新闻财经 | 60 | ABC News、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg、Bloomberg Asia 等 (60 个) |
| 日本频道 | 8 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、Sakuranbo TV、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 17 | ABN、Arirang TV、Arirang UN、Arirang World、EBS Cinema、EBS Musika、EbS、EbS+ 等 (17 个) |

## 淘汰原因统计

- `URLError`: 493 条
- `HTTP 404`: 122 条
- `HTTP 403`: 116 条
- `TimeoutError`: 79 条
- `SD N`: 77 条
- `low bitrate N`: 74 条
- `HTML page`: 64 条
- `slow speed N`: 48 条
- `HTTP 500`: 42 条
- `HTTP 429`: 41 条
- `VOD/loop playlist`: 14 条
- `slow startup N`: 13 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 50 |
| 备用源 · 移动IPv6 | 3 |
| 备用源 · 国内公网(vbskycn) | 9 |
| 备用源 · 国内公网(suxuang) | 9 |
| 备用源 · 国内公网(ChinaIPTV) | 3 |
| 备用源 · 国内公网(Guovin) | 39 |
| 备用源 · 海外官方(Free-TV) | 12 |
| 备用源 · 海外(iptv-org) | 14 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (26)
- **CCTV1** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `370ms` / 速度 `1855 KB/s` (`Guovin-iptv-api`)
- **CCTV2** — `720P` / `9.00 Mbps` / `IPv4` / 起播 `2082ms` / 速度 `594 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `381ms` / 速度 `1993 KB/s` (`Guovin-iptv-api`)
- **CCTV4** — `1920x1080` / `3.50 Mbps` / `IPv4` / 起播 `371ms` / 速度 `1858 KB/s` (`Free-TV-IPTV`)
- **CCTV4K** — `1920x1080` / `3.42 Mbps` / `IPv4` / 起播 `575ms` / 速度 `1488 KB/s` (`best-fan-all`)
- **CCTV5** — `720P` / `9.64 Mbps` / `IPv4` / 起播 `1165ms` / 速度 `502 KB/s` (`best-fan-all`)
- **CCTV5+** — `1280x720` / `1.92 Mbps` / `IPv4` / 起播 `294ms` / 速度 `1846 KB/s` (`Guovin-iptv-api`)
- **CCTV6** — `1920x1080` / `2.65 Mbps` / `IPv4` / 起播 `375ms` / 速度 `1874 KB/s` (`Guovin-iptv-api`)
- **CCTV7** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `375ms` / 速度 `1990 KB/s` (`Guovin-iptv-api`)
- **CCTV8** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `475ms` / 速度 `1880 KB/s` (`Guovin-iptv-api`)
- **CCTV8K** — `1920x1080` / `4.22 Mbps` / `IPv4` / 起播 `378ms` / 速度 `1879 KB/s` (`iptv-org-index`)
- **CCTV9** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `477ms` / 速度 `1857 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `10.38 Mbps` / `IPv4` / 起播 `1105ms` / 速度 `543 KB/s` (`best-fan-all`)
- **CCTV11** — `1920x1080` / `8.81 Mbps` / `IPv4` / 起播 `981ms` / 速度 `446 KB/s` (`best-fan-all`)
- **CCTV12** — `1920x1080` / `8.19 Mbps` / `IPv4` / 起播 `1172ms` / 速度 `506 KB/s` (`best-fan-all`)
- **CCTV13** — `1920x1080` / `3.17 Mbps` / `IPv4` / 起播 `372ms` / 速度 `1879 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `372ms` / 速度 `1893 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `372ms` / 速度 `1873 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `375ms` / 速度 `1877 KB/s` (`best-fan-all`)
- **CGTN** — `1920x1080` / `5.25 Mbps` / `IPv4` / 起播 `535ms` / 速度 `10698 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.02 Mbps` / `IPv4` / 起播 `690ms` / 速度 `2285 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.17 Mbps` / `IPv4` / 起播 `882ms` / 速度 `1650 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `499ms` / 速度 `2367 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `528ms` / 速度 `7112 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.52 Mbps` / `IPv4` / 起播 `1245ms` / 速度 `741 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `3.95 Mbps` / `IPv4` / 起播 `637ms` / 速度 `2873 KB/s` (`iptv-org-index`)

### 全国卫视 (36)
- **北京卫视** — `1920x1080` / `3.39 Mbps` / `IPv4` / 起播 `227ms` / 速度 `2316 KB/s` (`Guovin-iptv-api`)
- **湖南卫视** — `1920x1080` / `9.12 Mbps` / `IPv4` / 起播 `1022ms` / 速度 `423 KB/s` (`best-fan-all`)
- **浙江卫视** — `1920x1080` / `8.05 Mbps` / `IPv4` / 起播 `1060ms` / 速度 `410 KB/s` (`best-fan-all`)
- **江苏卫视** — `3840x2160` / `6.14 Mbps` / `IPv4` / 起播 `2853ms` / 速度 `619 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `8.02 Mbps` / `IPv4` / 起播 `1184ms` / 速度 `529 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `3.72 Mbps` / `IPv4` / 起播 `476ms` / 速度 `1882 KB/s` (`Guovin-iptv-api`)
- **广东卫视** — `1920x1080` / `8.05 Mbps` / `IPv4` / 起播 `1102ms` / 速度 `539 KB/s` (`best-fan-all`)
- **山东卫视** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `412ms` / 速度 `2373 KB/s` (`Guovin-iptv-api`)
- **河北卫视** — `3840x2160` / `7.60 Mbps` / `IPv4` / 起播 `2043ms` / 速度 `582 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `378ms` / 速度 `1915 KB/s` (`Guovin-iptv-api`)
- **安徽卫视** — `1920x1080` / `9.50 Mbps` / `IPv4` / 起播 `1306ms` / 速度 `595 KB/s` (`best-fan-all`)
- **湖北卫视** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `476ms` / 速度 `1881 KB/s` (`Guovin-iptv-api`)
- **黑龙江卫视** — `1920x1080` / `3.43 Mbps` / `IPv4` / 起播 `418ms` / 速度 `2335 KB/s` (`Guovin-iptv-api`)
- **辽宁卫视** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `376ms` / 速度 `1863 KB/s` (`best-fan-all`)
- **四川卫视** — `1920x1080` / `8.73 Mbps` / `IPv4` / 起播 `1290ms` / 速度 `610 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1051ms` / 速度 `552 KB/s` (`best-fan-all`)
- **江西卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1121ms` / 速度 `383 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `408ms` / 速度 `2330 KB/s` (`Guovin-iptv-api`)
- **东南卫视** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `374ms` / 速度 `1840 KB/s` (`Guovin-iptv-api`)
- **云南卫视** — `1920x1080` / `3.19 Mbps` / `IPv4` / 起播 `307ms` / 速度 `2326 KB/s` (`best-fan-all`)
- **贵州卫视** — `1920x1080` / `3.50 Mbps` / `IPv4` / 起播 `413ms` / 速度 `2383 KB/s` (`Guovin-iptv-api`)
- **广西卫视** — `1920x1080` / `3.50 Mbps` / `IPv4` / 起播 `411ms` / 速度 `2388 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `3.08 Mbps` / `IPv4` / 起播 `319ms` / 速度 `2452 KB/s` (`Guovin-iptv-api`)
- **陕西卫视** — `1920x1080` / `3.01 Mbps` / `IPv4` / 起播 `371ms` / 速度 `1876 KB/s` (`Guovin-iptv-api`)
- **吉林卫视** — `1920x1080` / `12.75 Mbps` / `IPv4` / 起播 `1032ms` / 速度 `574 KB/s` (`vbskycn-ipv4`)
- **内蒙古卫视** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `383ms` / 速度 `1859 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `2.95 Mbps` / `IPv4` / 起播 `410ms` / 速度 `2359 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `308ms` / 速度 `2392 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `9.17 Mbps` / `IPv4` / 起播 `1112ms` / 速度 `330 KB/s` (`best-fan-all`)
- **新疆卫视** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `298ms` / 速度 `1930 KB/s` (`best-fan-all`)
- **西藏卫视** — `1920x1080` / `7.98 Mbps` / `IPv4` / 起播 `1029ms` / 速度 `439 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `1630ms` / 速度 `434 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `307ms` / 速度 `2337 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `292ms` / 速度 `1852 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `479ms` / 速度 `1892 KB/s` (`Guovin-iptv-api`)
- **延边卫视** — `1920x1080` / `1.87 Mbps` / `IPv4` / 起播 `3596ms` / 速度 `1914 KB/s` (`best-fan-all`)

### 河北地方 (7)
- **河北4K** — `3840x2160` / `7.69 Mbps` / `IPv4` / 起播 `1417ms` / 速度 `638 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.33 Mbps` / `IPv4` / 起播 `2619ms` / 速度 `659 KB/s` (`vbskycn-ipv4`)
- **邯郸新闻** — `1920x1080` / `2.04 Mbps` / `IPv4` / 起播 `2519ms` / 速度 `583 KB/s` (`vbskycn-ipv4`)
- **邯郸科技教育** — `1920x1080` / `2.35 Mbps` / `IPv4` / 起播 `2356ms` / 速度 `632 KB/s` (`vbskycn-ipv4`)
- **邯郸公共频道** — `1920x1080` / `2.37 Mbps` / `IPv4` / 起播 `2361ms` / 速度 `635 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `0.98 Mbps` / `IPv4` / 起播 `2572ms` / 速度 `669 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.99 Mbps` / `IPv4` / 起播 `2164ms` / 速度 `639 KB/s` (`vbskycn-ipv4`)

### 港台频道 (23)
- **TVB翡翠台** — `3840x2160` / `15.48 Mbps` / `IPv4` / 起播 `813ms` / 速度 `5035 KB/s` (`suxuang-ipv6`)
- **TVB明珠台** — `1920x1080` / `2.55 Mbps` / `IPv4` / 起播 `225ms` / 速度 `6076 KB/s` (`suxuang-ipv6`)
- **TVB Plus** — `1920x1080` / `4.50 Mbps` / `IPv4` / 起播 `224ms` / 速度 `5714 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `230ms` / 速度 `4761 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.66 Mbps` / `IPv4` / 起播 `1284ms` / 速度 `4497 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `283ms` / 速度 `5330 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.74 Mbps` / `IPv4` / 起播 `369ms` / 速度 `5104 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `260ms` / 速度 `5270 KB/s` (`suxuang-ipv4`)
- **凤凰香港** — `720P` / `IPv4` / 起播 `440ms` / 速度 `461 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.70 Mbps` / `IPv4` / 起播 `243ms` / 速度 `2719 KB/s` (`suxuang-ipv4`)
- **港台电视32** — `1920x1080` / `6.11 Mbps` / `IPv4` / 起播 `379ms` / 速度 `2652 KB/s` (`suxuang-ipv4`)
- **TVBS亚洲** — `1920x1080` / `2.73 Mbps` / `IPv4` / 起播 `84ms` / 速度 `4722 KB/s` (`ChinaIPTV`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `747ms` / 速度 `384 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `726ms` / 速度 `321 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.19 Mbps` / `IPv4` / 起播 `258ms` / 速度 `5395 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `729ms` / 速度 `401 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.16 Mbps` / `IPv4` / 起播 `319ms` / 速度 `6723 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.20 Mbps` / `IPv4` / 起播 `57ms` / 速度 `5711 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.26 Mbps` / `IPv4` / 起播 `1307ms` / 速度 `383 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.74 Mbps` / `IPv4` / 起播 `267ms` / 速度 `4897 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.70 Mbps` / `IPv4` / 起播 `285ms` / 速度 `4511 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.81 Mbps` / `IPv4` / 起播 `244ms` / 速度 `5554 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.11 Mbps` / `IPv4` / 起播 `342ms` / 速度 `5125 KB/s` (`suxuang-ipv4`)

### HBO频道 (10)
- **HBO Asia** — `720P` / `IPv4` / 起播 `662ms` / 速度 `264 KB/s` (`iptv-org-index`)
- **HBO Family Latin America** — `1920x1080` / `2.61 Mbps` / `IPv4` / 起播 `523ms` / 速度 `1202 KB/s` (`iptv-org-index`)
- **HBO 2** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `748ms` / 速度 `780 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.17 Mbps` / `IPv4` / 起播 `942ms` / 速度 `808 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.83 Mbps` / `IPv4` / 起播 `530ms` / 速度 `1189 KB/s` (`iptv-org-index`)
- **HBO 3** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `742ms` / 速度 `795 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.13 Mbps` / `IPv4` / 起播 `941ms` / 速度 `650 KB/s` (`Free-TV-IPTV`)
- **HBO** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `743ms` / 速度 `598 KB/s` (`iptv-org-index`)
- **HBO Comedy** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `1022ms` / 速度 `715 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.66 Mbps` / `IPv4` / 起播 `2473ms` / 速度 `2336 KB/s` (`iptv-org-index`)

### BBC频道 (18)
- **BBC America** — `1920x1080` / `3.88 Mbps` / `IPv4` / 起播 `461ms` / 速度 `1391 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.34 Mbps` / `IPv4` / 起播 `477ms` / 速度 `1998 KB/s` (`Free-TV-IPTV`)
- **BBC Drama US** — `1920x1080` / `4.00 Mbps` / `IPv4` / 起播 `159ms` / 速度 `20020 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.38 Mbps` / `IPv4` / 起播 `283ms` / 速度 `17164 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `725ms` / 速度 `738 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.72 Mbps` / `IPv4` / 起播 `728ms` / 速度 `797 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `3.39 Mbps` / `IPv4` / 起播 `282ms` / 速度 `3922 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.12 Mbps` / `IPv4` / 起播 `725ms` / 速度 `815 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `293ms` / 速度 `7458 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.38 Mbps` / `IPv4` / 起播 `483ms` / 速度 `2149 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.38 Mbps` / `IPv4` / 起播 `235ms` / 速度 `5039 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.59 Mbps` / `IPv4` / 起播 `92ms` / 速度 `7124 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.21 Mbps` / `IPv4` / 起播 `1007ms` / 速度 `803 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `3.69 Mbps` / `IPv4` / 起播 `452ms` / 速度 `1654 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.49 Mbps` / `IPv4` / 起播 `1676ms` / 速度 `791 KB/s` (`iptv-org-index`)
- **BBC One** — `1280x720` / `5.34 Mbps` / `IPv4` / 起播 `2261ms` / 速度 `793 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.18 Mbps` / `IPv4` / 起播 `1003ms` / 速度 `2862 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.34 Mbps` / `IPv4` / 起播 `1591ms` / 速度 `791 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (60)
- **ABC News** — `1280x720` / `3.02 Mbps` / `IPv4` / 起播 `523ms` / 速度 `25279 KB/s` (`iptv-org-index`)
- **ABC News Live** — `720P` / `2.46 Mbps` / `IPv4` / 起播 `351ms` / 速度 `22035 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `4.98 Mbps` / `IPv4` / 起播 `309ms` / 速度 `20439 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.33 Mbps` / `IPv4` / 起播 `118ms` / 速度 `5372 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.36 Mbps` / `IPv4` / 起播 `1004ms` / 速度 `4327 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.98 Mbps` / `IPv4` / 起播 `1252ms` / 速度 `1049 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.65 Mbps` / `IPv4` / 起播 `514ms` / 速度 `2742 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.32 Mbps` / `IPv4` / 起播 `1536ms` / 速度 `1361 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `1.31 Mbps` / `IPv4` / 起播 `3283ms` / 速度 `846 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `6.03 Mbps` / `IPv4` / 起播 `552ms` / 速度 `2936 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `5.89 Mbps` / `IPv4` / 起播 `991ms` / 速度 `2008 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1280x720` / `1.55 Mbps` / `IPv4` / 起播 `724ms` / 速度 `3131 KB/s` (`Free-TV-IPTV`)
- **Bloomberg TV +** — `3840x2160` / `10.33 Mbps` / `IPv4` / 起播 `476ms` / 速度 `5661 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.40 Mbps` / `IPv4` / 起播 `1524ms` / 速度 `800 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `2.53 Mbps` / `IPv4` / 起播 `440ms` / 速度 `3998 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `1.82 Mbps` / `IPv4` / 起播 `1217ms` / 速度 `1929 KB/s` (`Free-TV-IPTV`)
- **CNA** — `1920x1080` / `4.83 Mbps` / `IPv4` / 起播 `247ms` / 速度 `24365 KB/s` (`suxuang-ipv6`)
- **CNBC Europe** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `299ms` / 速度 `6707 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `672ms` / 速度 `17896 KB/s` (`iptv-org-index`)
- **CNBC-e** — `1920x1080` / `1.42 Mbps` / `IPv4` / 起播 `4158ms` / 速度 `718 KB/s` (`iptv-org-index`)
- **CNN** — `1920x1080` / `1.07 Mbps` / `IPv4` / 起播 `1142ms` / 速度 `357 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `516ms` / 速度 `2508 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.48 Mbps` / `IPv4` / 起播 `532ms` / 速度 `3493 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.50 Mbps` / `IPv4` / 起播 `1335ms` / 速度 `6829 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `224ms` / 速度 `4420 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `7.66 Mbps` / `IPv4` / 起播 `1194ms` / 速度 `993 KB/s` (`iptv-org-index`)
- **DW English** — `1920x1080` / `5.40 Mbps` / `IPv4` / 起播 `383ms` / 速度 `19205 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `4.87 Mbps` / `IPv4` / 起播 `449ms` / 速度 `1373 KB/s` (`iptv-org-index`)
- **Discovery Channel Southeast Asia** — `720P` / `IPv4` / 起播 `702ms` / 速度 `263 KB/s` (`iptv-org-index`)
- **Discovery Science** — `1920x1080` / `4.09 Mbps` / `IPv4` / 起播 `455ms` / 速度 `1792 KB/s` (`iptv-org-index`)
- **Discovery Turbo** — `1920x1080` / `5.43 Mbps` / `IPv4` / 起播 `1329ms` / 速度 `891 KB/s` (`iptv-org-index`)
- **Discovery World** — `1920x1080` / `2.59 Mbps` / `IPv4` / 起播 `672ms` / 速度 `642 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.44 Mbps` / `IPv4` / 起播 `1468ms` / 速度 `715 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `2.43 Mbps` / `IPv4` / 起播 `1014ms` / 速度 `828 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.38 Mbps` / `IPv4` / 起播 `175ms` / 速度 `28745 KB/s` (`Free-TV-IPTV`)
- **Fox Soul** — `1920x1080` / `5.05 Mbps` / `IPv4` / 起播 `414ms` / 速度 `3136 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `3.74 Mbps` / `IPv4` / 起播 `1001ms` / 速度 `706 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `8.29 Mbps` / `IPv4` / 起播 `464ms` / 速度 `1918 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `4.61 Mbps` / `IPv4` / 起播 `635ms` / 速度 `12952 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.29 Mbps` / `IPv4` / 起播 `2579ms` / 速度 `2443 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `5.27 Mbps` / `IPv4` / 起播 `389ms` / 速度 `3234 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.22 Mbps` / `IPv4` / 起播 `356ms` / 速度 `2752 KB/s` (`iptv-org-index`)
- **Investigation Discovery** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `742ms` / 速度 `786 KB/s` (`iptv-org-index`)
- **Investigation Discovery Europe** — `1280x720` / `3.30 Mbps` / `IPv4` / 起播 `1044ms` / 速度 `713 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.54 Mbps` / `IPv4` / 起播 `904ms` / 速度 `1831 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.83 Mbps` / `IPv4` / 起播 `305ms` / 速度 `10224 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.83 Mbps` / `IPv4` / 起播 `459ms` / 速度 `4401 KB/s` (`Free-TV-IPTV`)
- **National Geographic** — `1920x1080` / `3.71 Mbps` / `IPv4` / 起播 `711ms` / 速度 `814 KB/s` (`iptv-org-index`)
- **National Geographic Wild** — `1920x1080` / `3.79 Mbps` / `IPv4` / 起播 `721ms` / 速度 `816 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `4.14 Mbps` / `IPv4` / 起播 `366ms` / 速度 `4908 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.55 Mbps` / `IPv4` / 起播 `405ms` / 速度 `10083 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `3.25 Mbps` / `IPv4` / 起播 `235ms` / 速度 `10892 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `0.85 Mbps` / `IPv4` / 起播 `404ms` / 速度 `2905 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `2.41 Mbps` / `IPv4` / 起播 `322ms` / 速度 `4053 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `374ms` / 速度 `2960 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `216ms` / 速度 `20917 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `271ms` / 速度 `10315 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.63 Mbps` / `IPv4` / 起播 `1525ms` / 速度 `2480 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `232ms` / 速度 `4235 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `3.74 Mbps` / `IPv4` / 起播 `485ms` / 速度 `3285 KB/s` (`Free-TV-IPTV`)

### 日本频道 (8)
- **Animax Asia India** — `1920x1080` / `4.78 Mbps` / `IPv4` / 起播 `379ms` / 速度 `2033 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.49 Mbps` / `IPv4` / 起播 `971ms` / 速度 `5958 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.35 Mbps` / `IPv4` / 起播 `560ms` / 速度 `4468 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `2480ms` / 速度 `461 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `17.25 Mbps` / `IPv4` / 起播 `583ms` / 速度 `1739 KB/s` (`iptv-org-jp`)
- **TV-U Yamagata** — `1440x1080` / `16.03 Mbps` / `IPv4` / 起播 `584ms` / 速度 `3020 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.60 Mbps` / `IPv4` / 起播 `708ms` / 速度 `11585 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `16.40 Mbps` / `IPv4` / 起播 `775ms` / 速度 `1481 KB/s` (`iptv-org-jp`)

### 韩国频道 (17)
- **ABN** — `1280x720` / `1.22 Mbps` / `IPv4` / 起播 `3611ms` / 速度 `1338 KB/s` (`iptv-org-kr`)
- **Arirang TV** — `1920x1080` / `2.95 Mbps` / `IPv4` / 起播 `319ms` / 速度 `4312 KB/s` (`suxuang-ipv6`)
- **Arirang UN** — `1920x1080` / `4.03 Mbps` / `IPv4` / 起播 `1539ms` / 速度 `730 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.84 Mbps` / `IPv4` / 起播 `971ms` / 速度 `726 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.45 Mbps` / `IPv4` / 起播 `699ms` / 速度 `2189 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.89 Mbps` / `IPv4` / 起播 `707ms` / 速度 `2929 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `9.91 Mbps` / `IPv4` / 起播 `1751ms` / 速度 `1310 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `10.12 Mbps` / `IPv4` / 起播 `1696ms` / 速度 `1406 KB/s` (`iptv-org-index`)
- **Gugbang TV** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `1853ms` / 速度 `503 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.49 Mbps` / `IPv4` / 起播 `1894ms` / 速度 `866 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `3.02 Mbps` / `IPv4` / 起播 `1249ms` / 速度 `424 KB/s` (`iptv-org-kr`)
- **KTV** — `1920x1080` / `4.29 Mbps` / `IPv4` / 起播 `3498ms` / 速度 `808 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.22 Mbps` / `IPv4` / 起播 `1488ms` / 速度 `642 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.61 Mbps` / `IPv4` / 起播 `577ms` / 速度 `1500 KB/s` (`iptv-org-kr`)
- **TBS TV** — `1920x1080` / `4.56 Mbps` / `IPv4` / 起播 `2568ms` / 速度 `1360 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `5.03 Mbps` / `IPv4` / 起播 `1990ms` / 速度 `712 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.16 Mbps` / `IPv4` / 起播 `1913ms` / 速度 `660 KB/s` (`iptv-org-kr`)
