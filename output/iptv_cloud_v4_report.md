# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-22 00:19:40`
- **耗时**: `131.8s`
- **真播 + 清晰度通过率**: `493 / 1804` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 29 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (29 个) |
| 全国卫视 | 36 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (36 个) |
| 河北地方 | 7 | 河北4K、河北农民、邯郸新闻、邯郸科技教育、邯郸公共频道、邢台生活、邢台综合 |
| 港台频道 | 21 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (21 个) |
| HBO频道 | 9 | HBO Family Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO (Czech Republic)、HBO Comedy 等 (9 个) |
| BBC频道 | 18 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth US、BBC First Turkiye 等 (18 个) |
| 欧美新闻财经 | 60 | ABC News、ABC News (Australia)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg 等 (60 个) |
| 日本频道 | 8 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、Sakuranbo TV、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 18 | ABN、Arirang TV、Arirang UN、Arirang World、EBS Cinema、EBS Musika、EbS、EbS+ 等 (18 个) |

## 淘汰原因统计

- `URLError`: 490 条
- `HTTP 403`: 125 条
- `HTTP 404`: 118 条
- `SD N`: 92 条
- `slow speed N`: 87 条
- `low bitrate N`: 85 条
- `TimeoutError`: 62 条
- `HTML page`: 61 条
- `HTTP 429`: 42 条
- `HTTP 500`: 41 条
- `VOD/loop playlist`: 19 条
- `slow startup N`: 11 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 44 |
| 备用源 · 移动IPv6 | 3 |
| 备用源 · 国内公网(vbskycn) | 15 |
| 备用源 · 国内公网(suxuang) | 7 |
| 备用源 · 国内公网(ChinaIPTV) | 3 |
| 备用源 · 国内公网(Guovin) | 45 |
| 备用源 · 海外官方(Free-TV) | 12 |
| 备用源 · 海外(iptv-org) | 9 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (29)
- **CCTV1** — `1920x1080` / `8.85 Mbps` / `IPv4` / 起播 `1224ms` / 速度 `366 KB/s` (`best-fan-all`)
- **CCTV2** — `1920x1080` / `8.81 Mbps` / `IPv4` / 起播 `1146ms` / 速度 `264 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `3.72 Mbps` / `IPv4` / 起播 `229ms` / 速度 `2797 KB/s` (`Guovin-iptv-api`)
- **CCTV4** — `1920x1080` / `3.00 Mbps` / `IPv4` / 起播 `229ms` / 速度 `2811 KB/s` (`Guovin-iptv-api`)
- **CCTV4K** — `1920x1080` / `3.43 Mbps` / `IPv4` / 起播 `188ms` / 速度 `3801 KB/s` (`best-fan-all`)
- **CCTV5** — `1920x1080` / `8.21 Mbps` / `IPv4` / 起播 `1213ms` / 速度 `364 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `2291ms` / 速度 `380 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `7.93 Mbps` / `IPv4` / 起播 `1083ms` / 速度 `400 KB/s` (`best-fan-all`)
- **CCTV7** — `1920x1080` / `8.76 Mbps` / `IPv4` / 起播 `1090ms` / 速度 `406 KB/s` (`best-fan-all`)
- **CCTV8** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `287ms` / 速度 `2952 KB/s` (`Guovin-iptv-api`)
- **CCTV8K** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `216ms` / 速度 `2956 KB/s` (`iptv-org-index`)
- **CCTV9** — `1920x1080` / `3.15 Mbps` / `IPv4` / 起播 `278ms` / 速度 `2975 KB/s` (`best-fan-all`)
- **CCTV10** — `1920x1080` / `8.58 Mbps` / `IPv4` / 起播 `1252ms` / 速度 `350 KB/s` (`best-fan-all`)
- **CCTV11** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `223ms` / 速度 `2817 KB/s` (`Guovin-iptv-api`)
- **CCTV12** — `1920x1080` / `9.51 Mbps` / `IPv4` / 起播 `1431ms` / 速度 `306 KB/s` (`best-fan-all`)
- **CCTV13** — `1920x1080` / `3.25 Mbps` / `IPv4` / 起播 `291ms` / 速度 `2927 KB/s` (`Guovin-iptv-api`)
- **CCTV14** — `1920x1080` / `2.72 Mbps` / `IPv4` / 起播 `217ms` / 速度 `2915 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `218ms` / 速度 `2888 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `3.27 Mbps` / `IPv4` / 起播 `250ms` / 速度 `477 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `232ms` / 速度 `2591 KB/s` (`best-fan-all`)
- **CCTV文化精品** — `720P` / `IPv4` / 起播 `454ms` / 速度 `281 KB/s` (`vbskycn-ipv4`)
- **CCTV第一剧场** — `720P` / `IPv4` / 起播 `573ms` / 速度 `222 KB/s` (`vbskycn-ipv4`)
- **CGTN** — `1920x1080` / `5.19 Mbps` / `IPv4` / 起播 `275ms` / 速度 `25160 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `253ms` / 速度 `14777 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.35 Mbps` / `IPv4` / 起播 `477ms` / 速度 `23743 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.29 Mbps` / `IPv4` / 起播 `400ms` / 速度 `14700 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `352ms` / 速度 `3420 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `3.91 Mbps` / `IPv4` / 起播 `623ms` / 速度 `22680 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.31 Mbps` / `IPv4` / 起播 `101ms` / 速度 `21509 KB/s` (`iptv-org-index`)

### 全国卫视 (36)
- **北京卫视** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `242ms` / 速度 `4203 KB/s` (`Guovin-iptv-api`)
- **湖南卫视** — `1920x1080` / `3.98 Mbps` / `IPv4` / 起播 `285ms` / 速度 `2821 KB/s` (`Guovin-iptv-api`)
- **浙江卫视** — `1920x1080` / `3.42 Mbps` / `IPv4` / 起播 `221ms` / 速度 `2919 KB/s` (`best-fan-all`)
- **江苏卫视** — `3840x2160` / `5.27 Mbps` / `IPv4` / 起播 `2867ms` / 速度 `370 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `281ms` / 速度 `2966 KB/s` (`Guovin-iptv-api`)
- **深圳卫视** — `1920x1080` / `3.68 Mbps` / `IPv4` / 起播 `226ms` / 速度 `2724 KB/s` (`best-fan-all`)
- **广东卫视** — `1920x1080` / `3.75 Mbps` / `IPv4` / 起播 `277ms` / 速度 `2926 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `3.90 Mbps` / `IPv4` / 起播 `258ms` / 速度 `3716 KB/s` (`Guovin-iptv-api`)
- **河北卫视** — `3840x2160` / `7.41 Mbps` / `IPv4` / 起播 `1737ms` / 速度 `631 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `8.97 Mbps` / `IPv4` / 起播 `1142ms` / 速度 `379 KB/s` (`best-fan-all`)
- **安徽卫视** — `1920x1080` / `8.75 Mbps` / `IPv4` / 起播 `1069ms` / 速度 `553 KB/s` (`best-fan-all`)
- **湖北卫视** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `216ms` / 速度 `2928 KB/s` (`best-fan-all`)
- **黑龙江卫视** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `245ms` / 速度 `3934 KB/s` (`Guovin-iptv-api`)
- **辽宁卫视** — `1920x1080` / `3.43 Mbps` / `IPv4` / 起播 `222ms` / 速度 `2790 KB/s` (`best-fan-all`)
- **四川卫视** — `1920x1080` / `3.35 Mbps` / `IPv4` / 起播 `220ms` / 速度 `2765 KB/s` (`Guovin-iptv-api`)
- **河南卫视** — `1920x1080` / `8.75 Mbps` / `IPv4` / 起播 `1254ms` / 速度 `343 KB/s` (`best-fan-all`)
- **江西卫视** — `1920x1080` / `8.72 Mbps` / `IPv4` / 起播 `1082ms` / 速度 `404 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `8.19 Mbps` / `IPv4` / 起播 `1203ms` / 速度 `297 KB/s` (`best-fan-all`)
- **东南卫视** — `1920x1080` / `8.77 Mbps` / `IPv4` / 起播 `1202ms` / 速度 `346 KB/s` (`best-fan-all`)
- **云南卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `189ms` / 速度 `3480 KB/s` (`best-fan-all`)
- **贵州卫视** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `222ms` / 速度 `2850 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `233ms` / 速度 `2611 KB/s` (`best-fan-all`)
- **山西卫视** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `249ms` / 速度 `3903 KB/s` (`Guovin-iptv-api`)
- **陕西卫视** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `176ms` / 速度 `4178 KB/s` (`Guovin-iptv-api`)
- **吉林卫视** — `1920x1080` / `8.78 Mbps` / `IPv4` / 起播 `1193ms` / 速度 `345 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `242ms` / 速度 `4025 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `188ms` / 速度 `3679 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `3.50 Mbps` / `IPv4` / 起播 `291ms` / 速度 `2708 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.70 Mbps` / `IPv4` / 起播 `288ms` / 速度 `2956 KB/s` (`Guovin-iptv-api`)
- **新疆卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1064ms` / 速度 `282 KB/s` (`best-fan-all`)
- **西藏卫视** — `1920x1080` / `3.16 Mbps` / `IPv4` / 起播 `187ms` / 速度 `3755 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `2111ms` / 速度 `283 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `8.85 Mbps` / `IPv4` / 起播 `1227ms` / 速度 `360 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `4.26 Mbps` / `IPv4` / 起播 `285ms` / 速度 `2958 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `224ms` / 速度 `2837 KB/s` (`Guovin-iptv-api`)
- **延边卫视** — `1920x1080` / `1.88 Mbps` / `IPv4` / 起播 `3381ms` / 速度 `4916 KB/s` (`best-fan-all`)

### 河北地方 (7)
- **河北4K** — `3840x2160` / `7.43 Mbps` / `IPv4` / 起播 `1349ms` / 速度 `655 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.36 Mbps` / `IPv4` / 起播 `2427ms` / 速度 `515 KB/s` (`vbskycn-ipv4`)
- **邯郸新闻** — `1920x1080` / `2.16 Mbps` / `IPv4` / 起播 `2046ms` / 速度 `554 KB/s` (`vbskycn-ipv4`)
- **邯郸科技教育** — `1920x1080` / `1.34 Mbps` / `IPv4` / 起播 `2062ms` / 速度 `507 KB/s` (`vbskycn-ipv4`)
- **邯郸公共频道** — `1920x1080` / `0.98 Mbps` / `IPv4` / 起播 `1995ms` / 速度 `561 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `1.02 Mbps` / `IPv4` / 起播 `2224ms` / 速度 `574 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `2.00 Mbps` / `IPv4` / 起播 `1158ms` / 速度 `425 KB/s` (`suxuang-ipv4`)

### 港台频道 (21)
- **TVB翡翠台** — `3840x2160` / `15.58 Mbps` / `IPv4` / 起播 `249ms` / 速度 `4049 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `3.00 Mbps` / `IPv4` / 起播 `484ms` / 速度 `2100 KB/s` (`suxuang-ipv6`)
- **TVB Plus** — `1920x1080` / `4.37 Mbps` / `IPv4` / 起播 `398ms` / 速度 `3129 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `3.97 Mbps` / `IPv4` / 起播 `294ms` / 速度 `5908 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.54 Mbps` / `IPv4` / 起播 `300ms` / 速度 `5448 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `3.90 Mbps` / `IPv4` / 起播 `402ms` / 速度 `6395 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `496ms` / 速度 `4671 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `345ms` / 速度 `6114 KB/s` (`suxuang-ipv4`)
- **凤凰香港** — `720P` / `IPv4` / 起播 `548ms` / 速度 `369 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.39 Mbps` / `IPv4` / 起播 `363ms` / 速度 `2402 KB/s` (`suxuang-ipv4`)
- **港台电视32** — `1920x1080` / `5.45 Mbps` / `IPv4` / 起播 `406ms` / 速度 `2360 KB/s` (`suxuang-ipv4`)
- **TVBS亚洲** — `1920x1080` / `2.71 Mbps` / `IPv4` / 起播 `452ms` / 速度 `550 KB/s` (`ChinaIPTV`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `1006ms` / 速度 `252 KB/s` (`suxuang-ipv6`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `992ms` / 速度 `255 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.19 Mbps` / `IPv4` / 起播 `325ms` / 速度 `287 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.19 Mbps` / `IPv4` / 起播 `318ms` / 速度 `1400 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.52 Mbps` / `IPv4` / 起播 `1778ms` / 速度 `286 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `345ms` / 速度 `3736 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.82 Mbps` / `IPv4` / 起播 `442ms` / 速度 `2173 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.80 Mbps` / `IPv4` / 起播 `367ms` / 速度 `2520 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.37 Mbps` / `IPv4` / 起播 `387ms` / 速度 `2802 KB/s` (`suxuang-ipv4`)

### HBO频道 (9)
- **HBO Family Latin America** — `1920x1080` / `2.71 Mbps` / `IPv4` / 起播 `415ms` / 速度 `1124 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `555ms` / 速度 `627 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.13 Mbps` / `IPv4` / 起播 `670ms` / 速度 `928 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.16 Mbps` / `IPv4` / 起播 `358ms` / 速度 `1714 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.16 Mbps` / `IPv4` / 起播 `565ms` / 速度 `633 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.14 Mbps` / `IPv4` / 起播 `679ms` / 速度 `843 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `564ms` / 速度 `776 KB/s` (`iptv-org-index`)
- **HBO Comedy** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `687ms` / 速度 `876 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.76 Mbps` / `IPv4` / 起播 `954ms` / 速度 `2535 KB/s` (`iptv-org-index`)

### BBC频道 (18)
- **BBC America** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `170ms` / 速度 `3156 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.54 Mbps` / `IPv4` / 起播 `146ms` / 速度 `20934 KB/s` (`iptv-org-index`)
- **BBC Drama US** — `1920x1080` / `4.46 Mbps` / `IPv4` / 起播 `222ms` / 速度 `30142 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.64 Mbps` / `IPv4` / 起播 `188ms` / 速度 `19907 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.21 Mbps` / `IPv4` / 起播 `526ms` / 速度 `858 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `552ms` / 速度 `797 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `3.91 Mbps` / `IPv4` / 起播 `102ms` / 速度 `9372 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.15 Mbps` / `IPv4` / 起播 `535ms` / 速度 `822 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.63 Mbps` / `IPv4` / 起播 `36ms` / 速度 `28286 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.64 Mbps` / `IPv4` / 起播 `93ms` / 速度 `9330 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `101ms` / 速度 `28735 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.50 Mbps` / `IPv4` / 起播 `137ms` / 速度 `4289 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `2.82 Mbps` / `IPv4` / 起播 `761ms` / 速度 `825 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `2.53 Mbps` / `IPv4` / 起播 `174ms` / 速度 `3507 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.42 Mbps` / `IPv4` / 起播 `922ms` / 速度 `1300 KB/s` (`iptv-org-index`)
- **BBC One** — `1280x720` / `5.28 Mbps` / `IPv4` / 起播 `1253ms` / 速度 `1226 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.32 Mbps` / `IPv4` / 起播 `374ms` / 速度 `5569 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.40 Mbps` / `IPv4` / 起播 `847ms` / 速度 `1346 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (60)
- **ABC News** — `1280x720` / `1.60 Mbps` / `IPv4` / 起播 `451ms` / 速度 `4752 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `0.99 Mbps` / `IPv4` / 起播 `127ms` / 速度 `8508 KB/s` (`iptv-org-index`)
- **ABC News Live** — `1920x1080` / `4.63 Mbps` / `IPv4` / 起播 `162ms` / 速度 `7233 KB/s` (`suxuang-ipv6`)
- **ABC News Live 1** — `1920x1080` / `4.92 Mbps` / `IPv4` / 起播 `386ms` / 速度 `1731 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.35 Mbps` / `IPv4` / 起播 `474ms` / 速度 `14748 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.18 Mbps` / `IPv4` / 起播 `601ms` / 速度 `1396 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.77 Mbps` / `IPv4` / 起播 `711ms` / 速度 `810 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.42 Mbps` / `IPv4` / 起播 `176ms` / 速度 `20205 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.39 Mbps` / `IPv4` / 起播 `128ms` / 速度 `23092 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `1.22 Mbps` / `IPv4` / 起播 `2118ms` / 速度 `1032 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `4.52 Mbps` / `IPv4` / 起播 `93ms` / 速度 `21002 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `5.44 Mbps` / `IPv4` / 起播 `145ms` / 速度 `12459 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1280x720` / `1.40 Mbps` / `IPv4` / 起播 `123ms` / 速度 `21124 KB/s` (`Free-TV-IPTV`)
- **Bloomberg TV +** — `3840x2160` / `10.37 Mbps` / `IPv4` / 起播 `130ms` / 速度 `14743 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.32 Mbps` / `IPv4` / 起播 `95ms` / 速度 `21095 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `3.87 Mbps` / `IPv4` / 起播 `127ms` / 速度 `13062 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `5.26 Mbps` / `IPv4` / 起播 `641ms` / 速度 `13945 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.42 Mbps` / `IPv4` / 起播 `253ms` / 速度 `7683 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `4.52 Mbps` / `IPv4` / 起播 `24ms` / 速度 `39107 KB/s` (`suxuang-ipv6`)
- **CNBC Europe** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `259ms` / 速度 `4083 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `4.24 Mbps` / `IPv4` / 起播 `124ms` / 速度 `36687 KB/s` (`iptv-org-index`)
- **CNBC-e** — `1920x1080` / `1.79 Mbps` / `IPv4` / 起播 `2311ms` / 速度 `821 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `189ms` / 速度 `7092 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.46 Mbps` / `IPv4` / 起播 `258ms` / 速度 `16033 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.09 Mbps` / `IPv4` / 起播 `441ms` / 速度 `26274 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `237ms` / 速度 `4190 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `8.09 Mbps` / `IPv4` / 起播 `448ms` / 速度 `1592 KB/s` (`iptv-org-index`)
- **DW English** — `1920x1080` / `5.32 Mbps` / `IPv4` / 起播 `146ms` / 速度 `17324 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `5.97 Mbps` / `IPv4` / 起播 `527ms` / 速度 `1752 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (Norway)** — `1280x720` / `4.44 Mbps` / `IPv4` / 起播 `662ms` / 速度 `922 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.75 Mbps` / `IPv4` / 起播 `758ms` / 速度 `826 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `4.62 Mbps` / `IPv4` / 起播 `165ms` / 速度 `3910 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `3.87 Mbps` / `IPv4` / 起播 `166ms` / 速度 `3973 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `7.04 Mbps` / `IPv4` / 起播 `1163ms` / 速度 `549 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.52 Mbps` / `IPv4` / 起播 `930ms` / 速度 `1094 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `2.86 Mbps` / `IPv4` / 起播 `880ms` / 速度 `827 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.64 Mbps` / `IPv4` / 起播 `68ms` / 速度 `23002 KB/s` (`Free-TV-IPTV`)
- **Fox Soul** — `1920x1080` / `4.70 Mbps` / `IPv4` / 起播 `129ms` / 速度 `8250 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `2.91 Mbps` / `IPv4` / 起播 `796ms` / 速度 `808 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `7.87 Mbps` / `IPv4` / 起播 `176ms` / 速度 `3830 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `4.78 Mbps` / `IPv4` / 起播 `295ms` / 速度 `4538 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.15 Mbps` / `IPv4` / 起播 `268ms` / 速度 `3312 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `4.97 Mbps` / `IPv4` / 起播 `115ms` / 速度 `8045 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.75 Mbps` / `IPv4` / 起播 `158ms` / 速度 `11112 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `270ms` / 速度 `13707 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.35 Mbps` / `IPv4` / 起播 `60ms` / 速度 `25412 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.35 Mbps` / `IPv4` / 起播 `62ms` / 速度 `21944 KB/s` (`Free-TV-IPTV`)
- **National Geographic (Sweden)** — `1280x720` / `2.94 Mbps` / `IPv4` / 起播 `617ms` / 速度 `1014 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `3.91 Mbps` / `IPv4` / 起播 `170ms` / 速度 `3927 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `99ms` / 速度 `27480 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.34 Mbps` / `IPv4` / 起播 `83ms` / 速度 `22389 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `3.03 Mbps` / `IPv4` / 起播 `57ms` / 速度 `36319 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `1.63 Mbps` / `IPv4` / 起播 `44ms` / 速度 `22510 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `1.97 Mbps` / `IPv4` / 起播 `59ms` / 速度 `20388 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `40ms` / 速度 `19283 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.31 Mbps` / `IPv4` / 起播 `66ms` / 速度 `37927 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `80ms` / 速度 `22259 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.86 Mbps` / `IPv4` / 起播 `406ms` / 速度 `13201 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `242ms` / 速度 `4458 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `4.70 Mbps` / `IPv4` / 起播 `679ms` / 速度 `4420 KB/s` (`Free-TV-IPTV`)

### 日本频道 (8)
- **Animax Asia India** — `1920x1080` / `4.62 Mbps` / `IPv4` / 起播 `246ms` / 速度 `3808 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.78 Mbps` / `IPv4` / 起播 `2054ms` / 速度 `6837 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.52 Mbps` / `IPv4` / 起播 `438ms` / 速度 `1788 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `2530ms` / 速度 `420 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `17.24 Mbps` / `IPv4` / 起播 `1044ms` / 速度 `6376 KB/s` (`iptv-org-jp`)
- **TV-U Yamagata** — `1440x1080` / `16.33 Mbps` / `IPv4` / 起播 `1438ms` / 速度 `1095 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.54 Mbps` / `IPv4` / 起播 `956ms` / 速度 `649 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `16.07 Mbps` / `IPv4` / 起播 `1135ms` / 速度 `6751 KB/s` (`iptv-org-jp`)

### 韩国频道 (18)
- **ABN** — `1280x720` / `1.25 Mbps` / `IPv4` / 起播 `2808ms` / 速度 `594 KB/s` (`iptv-org-kr`)
- **Arirang TV** — `1920x1080` / `3.39 Mbps` / `IPv4` / 起播 `1328ms` / 速度 `533 KB/s` (`suxuang-ipv6`)
- **Arirang UN** — `1920x1080` / `3.42 Mbps` / `IPv4` / 起播 `589ms` / 速度 `5133 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.52 Mbps` / `IPv4` / 起播 `1408ms` / 速度 `475 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.55 Mbps` / `IPv4` / 起播 `266ms` / 速度 `5828 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.93 Mbps` / `IPv4` / 起播 `258ms` / 速度 `2844 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `9.92 Mbps` / `IPv4` / 起播 `1148ms` / 速度 `1680 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `9.94 Mbps` / `IPv4` / 起播 `515ms` / 速度 `16042 KB/s` (`iptv-org-index`)
- **KBS TV** — `1280x720` / `3.12 Mbps` / `IPv4` / 起播 `1382ms` / 速度 `1184 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `3.70 Mbps` / `IPv4` / 起播 `1831ms` / 速度 `246 KB/s` (`iptv-org-kr`)
- **KTV (South Korea)** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `3747ms` / 速度 `485 KB/s` (`iptv-org-kr`)
- **NBS** — `1280x720` / `1.37 Mbps` / `IPv4` / 起播 `4169ms` / 速度 `237 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.22 Mbps` / `IPv4` / 起播 `1846ms` / 速度 `482 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.70 Mbps` / `IPv4` / 起播 `576ms` / 速度 `2020 KB/s` (`iptv-org-kr`)
- **TBS TV** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `2975ms` / 速度 `575 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `4.90 Mbps` / `IPv4` / 起播 `2380ms` / 速度 `420 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.22 Mbps` / `IPv4` / 起播 `1944ms` / 速度 `420 KB/s` (`iptv-org-kr`)
- **WBC TV** — `1920x1080` / `2.75 Mbps` / `IPv4` / 起播 `3046ms` / 速度 `451 KB/s` (`iptv-org-kr`)
