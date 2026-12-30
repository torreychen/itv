# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-30 05:47:27`
- **耗时**: `146.3s`
- **真播 + 清晰度通过率**: `447 / 1788` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 26 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (26 个) |
| 全国卫视 | 36 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (36 个) |
| 河北地方 | 6 | 河北4K、河北农民、邯郸新闻、邯郸科技教育、邢台生活、邢台综合 |
| 港台频道 | 23 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (23 个) |
| HBO频道 | 11 | HBO Asia、HBO Family Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland) 等 (11 个) |
| BBC频道 | 21 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth US、BBC First Turkiye 等 (21 个) |
| 欧美新闻财经 | 65 | ABC News、ABC News (Australia)、ABC News (India)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN 等 (65 个) |
| 日本频道 | 7 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 14 | Arirang TV、Arirang TV Korea、Arirang TV UN、Arirang World、EBS Cinema、EBS Musika、EbS、EbS+ 等 (14 个) |

## 淘汰原因统计

- `URLError`: 491 条
- `slow speed N`: 126 条
- `HTTP 404`: 120 条
- `HTTP 403`: 96 条
- `low bitrate N`: 91 条
- `HTML page`: 63 条
- `TimeoutError`: 62 条
- `SD N`: 49 条
- `slow startup N`: 48 条
- `HTTP 429`: 46 条
- `HTTP 500`: 41 条
- `VOD/loop playlist`: 19 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 47 |
| 备用源 · 移动IPv6 | 5 |
| 备用源 · 国内公网(vbskycn) | 4 |
| 备用源 · 国内公网(suxuang) | 7 |
| 备用源 · 国内公网(ChinaIPTV) | 3 |
| 备用源 · 国内公网(Guovin) | 37 |
| 备用源 · 海外官方(Free-TV) | 9 |
| 备用源 · 海外(iptv-org) | 8 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (26)
- **CCTV1** — `1920x1080` / `3.09 Mbps` / `IPv4` / 起播 `106ms` / 速度 `4020 KB/s` (`Guovin-iptv-api`)
- **CCTV2** — `1920x1080` / `9.18 Mbps` / `IPv4` / 起播 `1328ms` / 速度 `443 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `104ms` / 速度 `4009 KB/s` (`Guovin-iptv-api`)
- **CCTV4** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `114ms` / 速度 `3929 KB/s` (`Guovin-iptv-api`)
- **CCTV4K** — `4K` / `30.93 Mbps` / `IPv4` / 起播 `1722ms` / 速度 `476 KB/s` (`suxuang-ipv4`)
- **CCTV5** — `720P` / `9.54 Mbps` / `IPv4` / 起播 `1316ms` / 速度 `432 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `8.03 Mbps` / `IPv4` / 起播 `1359ms` / 速度 `298 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `2.83 Mbps` / `IPv4` / 起播 `104ms` / 速度 `6785 KB/s` (`Guovin-iptv-api`)
- **CCTV7** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `101ms` / 速度 `6989 KB/s` (`Guovin-iptv-api`)
- **CCTV8** — `1920x1080` / `8.00 Mbps` / `IPv4` / 起播 `1478ms` / 速度 `308 KB/s` (`best-fan-all`)
- **CCTV9** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `102ms` / 速度 `6953 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `102ms` / 速度 `4053 KB/s` (`Guovin-iptv-api`)
- **CCTV11** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `109ms` / 速度 `3938 KB/s` (`Guovin-iptv-api`)
- **CCTV12** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `168ms` / 速度 `6884 KB/s` (`Guovin-iptv-api`)
- **CCTV13** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1493ms` / 速度 `369 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `8.05 Mbps` / `IPv4` / 起播 `1248ms` / 速度 `357 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `8.81 Mbps` / `IPv4` / 起播 `1157ms` / 速度 `502 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `8.71 Mbps` / `IPv4` / 起播 `171ms` / 速度 `3931 KB/s` (`Guovin-iptv-api`)
- **CCTV17** — `1920x1080` / `9.19 Mbps` / `IPv4` / 起播 `1289ms` / 速度 `454 KB/s` (`best-fan-all`)
- **CGTN** — `1920x1080` / `5.11 Mbps` / `IPv4` / 起播 `230ms` / 速度 `12108 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.02 Mbps` / `IPv4` / 起播 `412ms` / 速度 `5486 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.10 Mbps` / `IPv4` / 起播 `637ms` / 速度 `2849 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.46 Mbps` / `IPv4` / 起播 `1330ms` / 速度 `532 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `655ms` / 速度 `2838 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `453ms` / 速度 `6509 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.50 Mbps` / `IPv4` / 起播 `550ms` / 速度 `5355 KB/s` (`iptv-org-index`)

### 全国卫视 (36)
- **北京卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1156ms` / 速度 `304 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `4.26 Mbps` / `IPv4` / 起播 `132ms` / 速度 `6900 KB/s` (`Guovin-iptv-api`)
- **浙江卫视** — `1920x1080` / `3.22 Mbps` / `IPv4` / 起播 `137ms` / 速度 `3955 KB/s` (`Guovin-iptv-api`)
- **江苏卫视** — `3840x2160` / `6.77 Mbps` / `IPv4` / 起播 `3085ms` / 速度 `445 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `102ms` / 速度 `7013 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `6.82 Mbps` / `IPv4` / 起播 `104ms` / 速度 `4928 KB/s` (`best-fan-all`)
- **广东卫视** — `1920x1080` / `2.67 Mbps` / `IPv4` / 起播 `132ms` / 速度 `4097 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `115ms` / 速度 `5870 KB/s` (`Guovin-iptv-api`)
- **河北卫视** — `3840x2160` / `7.12 Mbps` / `IPv4` / 起播 `2253ms` / 速度 `520 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `3.43 Mbps` / `IPv4` / 起播 `116ms` / 速度 `5792 KB/s` (`best-fan-all`)
- **安徽卫视** — `1920x1080` / `10.32 Mbps` / `IPv4` / 起播 `1311ms` / 速度 `424 KB/s` (`best-fan-all`)
- **湖北卫视** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `137ms` / 速度 `4027 KB/s` (`Guovin-iptv-api`)
- **黑龙江卫视** — `1920x1080` / `2.63 Mbps` / `IPv4` / 起播 `116ms` / 速度 `5773 KB/s` (`Guovin-iptv-api`)
- **辽宁卫视** — `1920x1080` / `3.10 Mbps` / `IPv4` / 起播 `106ms` / 速度 `6958 KB/s` (`Guovin-iptv-api`)
- **四川卫视** — `1920x1080` / `3.89 Mbps` / `IPv4` / 起播 `132ms` / 速度 `6934 KB/s` (`Guovin-iptv-api`)
- **河南卫视** — `1920x1080` / `10.60 Mbps` / `IPv4` / 起播 `1295ms` / 速度 `464 KB/s` (`best-fan-all`)
- **江西卫视** — `1920x1080` / `2.41 Mbps` / `IPv4` / 起播 `102ms` / 速度 `4065 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `9.50 Mbps` / `IPv4` / 起播 `1142ms` / 速度 `515 KB/s` (`best-fan-all`)
- **东南卫视** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `145ms` / 速度 `5821 KB/s` (`best-fan-all`)
- **云南卫视** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `84ms` / 速度 `5794 KB/s` (`Guovin-iptv-api`)
- **贵州卫视** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `102ms` / 速度 `7000 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `132ms` / 速度 `5511 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `102ms` / 速度 `4023 KB/s` (`best-fan-all`)
- **陕西卫视** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `85ms` / 速度 `5668 KB/s` (`best-fan-all`)
- **吉林卫视** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `137ms` / 速度 `6841 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `5.57 Mbps` / `IPv4` / 起播 `1692ms` / 速度 `508 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `106ms` / 速度 `6749 KB/s` (`Guovin-iptv-api`)
- **青海卫视** — `1920x1080` / `3.78 Mbps` / `IPv4` / 起播 `112ms` / 速度 `5756 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `102ms` / 速度 `4048 KB/s` (`best-fan-all`)
- **新疆卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `111ms` / 速度 `3820 KB/s` (`Guovin-iptv-api`)
- **西藏卫视** — `1920x1080` / `2.46 Mbps` / `IPv4` / 起播 `2757ms` / 速度 `523 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.34 Mbps` / `IPv4` / 起播 `1995ms` / 速度 `333 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `83ms` / 速度 `5835 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `108ms` / 速度 `7014 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `107ms` / 速度 `3927 KB/s` (`Guovin-iptv-api`)
- **延边卫视** — `1920x1080` / `1.88 Mbps` / `IPv4` / 起播 `3052ms` / 速度 `6264 KB/s` (`best-fan-all`)

### 河北地方 (6)
- **河北4K** — `3840x2160` / `7.65 Mbps` / `IPv4` / 起播 `2853ms` / 速度 `556 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.35 Mbps` / `IPv4` / 起播 `2389ms` / 速度 `531 KB/s` (`vbskycn-ipv4`)
- **邯郸新闻** — `1920x1080` / `0.76 Mbps` / `IPv4` / 起播 `2590ms` / 速度 `463 KB/s` (`vbskycn-ipv4`)
- **邯郸科技教育** — `1920x1080` / `0.94 Mbps` / `IPv4` / 起播 `2211ms` / 速度 `535 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `1.04 Mbps` / `IPv4` / 起播 `2507ms` / 速度 `488 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.96 Mbps` / `IPv4` / 起播 `1391ms` / 速度 `388 KB/s` (`suxuang-ipv4`)

### 港台频道 (23)
- **TVB翡翠台** — `3840x2160` / `15.10 Mbps` / `IPv4` / 起播 `380ms` / 速度 `4276 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `237ms` / 速度 `8844 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `386ms` / 速度 `2357 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `3.26 Mbps` / `IPv4` / 起播 `213ms` / 速度 `11702 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.67 Mbps` / `IPv4` / 起播 `226ms` / 速度 `8844 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `397ms` / 速度 `2251 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.65 Mbps` / `IPv4` / 起播 `269ms` / 速度 `11811 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.69 Mbps` / `IPv4` / 起播 `245ms` / 速度 `12087 KB/s` (`suxuang-ipv4`)
- **凤凰香港** — `720P` / `IPv4` / 起播 `479ms` / 速度 `421 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.98 Mbps` / `IPv4` / 起播 `381ms` / 速度 `2664 KB/s` (`suxuang-ipv4`)
- **港台电视32** — `1920x1080` / `5.17 Mbps` / `IPv4` / 起播 `385ms` / 速度 `3007 KB/s` (`suxuang-ipv4`)
- **TVBS亚洲** — `1920x1080` / `2.78 Mbps` / `IPv4` / 起播 `261ms` / 速度 `1733 KB/s` (`Guovin-iptv-api`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `893ms` / 速度 `327 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `898ms` / 速度 `258 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.18 Mbps` / `IPv4` / 起播 `257ms` / 速度 `1711 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `895ms` / 速度 `281 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.21 Mbps` / `IPv4` / 起播 `261ms` / 速度 `2250 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.21 Mbps` / `IPv4` / 起播 `263ms` / 速度 `2195 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.20 Mbps` / `IPv4` / 起播 `1559ms` / 速度 `318 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.65 Mbps` / `IPv4` / 起播 `302ms` / 速度 `4116 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.76 Mbps` / `IPv4` / 起播 `496ms` / 速度 `1861 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `452ms` / 速度 `3146 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `268ms` / 速度 `8328 KB/s` (`suxuang-ipv4`)

### HBO频道 (11)
- **HBO Asia** — `720P` / `IPv4` / 起播 `755ms` / 速度 `236 KB/s` (`iptv-org-index`)
- **HBO Family Latin America** — `1920x1080` / `2.71 Mbps` / `IPv4` / 起播 `448ms` / 速度 `1252 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.20 Mbps` / `IPv4` / 起播 `610ms` / 速度 `961 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.02 Mbps` / `IPv4` / 起播 `742ms` / 速度 `1132 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America** — `1280x720` / `3.66 Mbps` / `IPv4` / 起播 `792ms` / 速度 `2892 KB/s` (`iptv-org-index`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.60 Mbps` / `IPv4` / 起播 `436ms` / 速度 `1469 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.20 Mbps` / `IPv4` / 起播 `618ms` / 速度 `953 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.09 Mbps` / `IPv4` / 起播 `739ms` / 速度 `1196 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `619ms` / 速度 `933 KB/s` (`iptv-org-index`)
- **HBO Pop Latin America** — `1920x1080` / `2.39 Mbps` / `IPv4` / 起播 `136ms` / 速度 `6541 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `2.65 Mbps` / `IPv4` / 起播 `152ms` / 速度 `5344 KB/s` (`iptv-org-index`)

### BBC频道 (21)
- **BBC America** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `325ms` / 速度 `2643 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.22 Mbps` / `IPv4` / 起播 `159ms` / 速度 `13243 KB/s` (`iptv-org-index`)
- **BBC Drama US** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `441ms` / 速度 `23676 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.47 Mbps` / `IPv4` / 起播 `110ms` / 速度 `20696 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `2.92 Mbps` / `IPv4` / 起播 `589ms` / 速度 `770 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.86 Mbps` / `IPv4` / 起播 `572ms` / 速度 `1027 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.54 Mbps` / `IPv4` / 起播 `677ms` / 速度 `1759 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `592ms` / 速度 `780 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.57 Mbps` / `IPv4` / 起播 `396ms` / 速度 `3675 KB/s` (`iptv-org-index`)
- **BBC Four** — `1920x1080` / `7.35 Mbps` / `IPv4` / 起播 `756ms` / 速度 `1146 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.47 Mbps` / `IPv4` / 起播 `365ms` / 速度 `2609 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.71 Mbps` / `IPv4` / 起播 `423ms` / 速度 `4364 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.23 Mbps` / `IPv4` / 起播 `310ms` / 速度 `2282 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `833ms` / 速度 `983 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `3.72 Mbps` / `IPv4` / 起播 `321ms` / 速度 `2745 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.21 Mbps` / `IPv4` / 起播 `1228ms` / 速度 `1096 KB/s` (`iptv-org-index`)
- **BBC One** — `1920x1080` / `8.22 Mbps` / `IPv4` / 起播 `796ms` / 速度 `967 KB/s` (`iptv-org-index`)
- **BBC Three** — `1920x1080` / `4.52 Mbps` / `IPv4` / 起播 `754ms` / 速度 `1144 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.40 Mbps` / `IPv4` / 起播 `1004ms` / 速度 `6515 KB/s` (`iptv-org-index`)
- **BBC Two** — `1920x1080` / `2.44 Mbps` / `IPv4` / 起播 `750ms` / 速度 `827 KB/s` (`iptv-org-index`)
- **CBBC** — `720P` / `IPv4` / 起播 `314ms` / 速度 `479 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (65)
- **ABC News** — `1280x720` / `2.90 Mbps` / `IPv4` / 起播 `587ms` / 速度 `15322 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `2.13 Mbps` / `IPv4` / 起播 `203ms` / 速度 `12227 KB/s` (`iptv-org-index`)
- **ABC News (India)** — `1280x720` / `1.35 Mbps` / `IPv4` / 起播 `2445ms` / 速度 `753 KB/s` (`iptv-org-index`)
- **ABC News Live** — `1280x720` / `2.32 Mbps` / `IPv4` / 起播 `210ms` / 速度 `24318 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `5.03 Mbps` / `IPv4` / 起播 `202ms` / 速度 `6808 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.33 Mbps` / `IPv4` / 起播 `156ms` / 速度 `4155 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.27 Mbps` / `IPv4` / 起播 `469ms` / 速度 `3557 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.84 Mbps` / `IPv4` / 起播 `1321ms` / 速度 `3496 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.62 Mbps` / `IPv4` / 起播 `336ms` / 速度 `5259 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `2.28 Mbps` / `IPv4` / 起播 `233ms` / 速度 `11621 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `0.97 Mbps` / `IPv4` / 起播 `2488ms` / 速度 `1228 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `3.04 Mbps` / `IPv4` / 起播 `184ms` / 速度 `17879 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `5.55 Mbps` / `IPv4` / 起播 `430ms` / 速度 `2411 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1280x720` / `1.45 Mbps` / `IPv4` / 起播 `460ms` / 速度 `14493 KB/s` (`Free-TV-IPTV`)
- **Bloomberg TV +** — `3840x2160` / `9.16 Mbps` / `IPv4` / 起播 `354ms` / 速度 `2513 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.16 Mbps` / `IPv4` / 起播 `267ms` / 速度 `12797 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `3.70 Mbps` / `IPv4` / 起播 `185ms` / 速度 `21108 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `4.75 Mbps` / `IPv4` / 起播 `473ms` / 速度 `4225 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.37 Mbps` / `IPv4` / 起播 `810ms` / 速度 `24975 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `4.83 Mbps` / `IPv4` / 起播 `325ms` / 速度 `14425 KB/s` (`suxuang-ipv6`)
- **CNBC Europe** — `1920x1080` / `4.38 Mbps` / `IPv4` / 起播 `378ms` / 速度 `3687 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `3.94 Mbps` / `IPv4` / 起播 `815ms` / 速度 `947 KB/s` (`iptv-org-index`)
- **CNBC-e** — `1920x1080` / `1.56 Mbps` / `IPv4` / 起播 `2643ms` / 速度 `852 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `392ms` / 速度 `3462 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.25 Mbps` / `IPv4` / 起播 `696ms` / 速度 `7682 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.16 Mbps` / `IPv4` / 起播 `654ms` / 速度 `8373 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `348ms` / 速度 `9211 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `4.50 Mbps` / `IPv4` / 起播 `284ms` / 速度 `3770 KB/s` (`Free-TV-IPTV`)
- **DW English** — `1920x1080` / `5.23 Mbps` / `IPv4` / 起播 `94ms` / 速度 `6162 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `6.08 Mbps` / `IPv4` / 起播 `927ms` / 速度 `1493 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (India)** — `1920x1080` / `1.44 Mbps` / `IPv4` / 起播 `1998ms` / 速度 `511 KB/s` (`iptv-org-index`)
- **Discovery Channel (Russia)** — `1920x1080` / `5.20 Mbps` / `IPv4` / 起播 `1144ms` / 速度 `738 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.90 Mbps` / `IPv4` / 起播 `760ms` / 速度 `862 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `5.06 Mbps` / `IPv4` / 起播 `319ms` / 速度 `1996 KB/s` (`iptv-org-index`)
- **Discovery Channel Southeast Asia** — `720P` / `IPv4` / 起播 `733ms` / 速度 `235 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1280x720` / `3.44 Mbps` / `IPv4` / 起播 `338ms` / 速度 `2298 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `2.60 Mbps` / `IPv4` / 起播 `1542ms` / 速度 `539 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.55 Mbps` / `IPv4` / 起播 `1200ms` / 速度 `1068 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `1016ms` / 速度 `726 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.47 Mbps` / `IPv4` / 起播 `151ms` / 速度 `20050 KB/s` (`Free-TV-IPTV`)
- **Fox News International** — `1920x1080` / `5.32 Mbps` / `IPv4` / 起播 `564ms` / 速度 `1622 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `5.18 Mbps` / `IPv4` / 起播 `245ms` / 速度 `5422 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `2.62 Mbps` / `IPv4` / 起播 `784ms` / 速度 `905 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `6.74 Mbps` / `IPv4` / 起播 `315ms` / 速度 `2591 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `243ms` / 速度 `8607 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.17 Mbps` / `IPv4` / 起播 `660ms` / 速度 `1309 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `4.92 Mbps` / `IPv4` / 起播 `226ms` / 速度 `22238 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `4.89 Mbps` / `IPv4` / 起播 `561ms` / 速度 `1349 KB/s` (`iptv-org-index`)
- **Investigation Discovery (India)** — `1920x1080` / `1.25 Mbps` / `IPv4` / 起播 `2121ms` / 速度 `484 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.66 Mbps` / `IPv4` / 起播 `219ms` / 速度 `5852 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.82 Mbps` / `IPv4` / 起播 `224ms` / 速度 `4636 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.82 Mbps` / `IPv4` / 起播 `270ms` / 速度 `4652 KB/s` (`Free-TV-IPTV`)
- **National Geographic (United States)** — `1920x1080` / `6.96 Mbps` / `IPv4` / 起播 `334ms` / 速度 `1838 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `2.88 Mbps` / `IPv4` / 起播 `329ms` / 速度 `2570 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `3.26 Mbps` / `IPv4` / 起播 `430ms` / 速度 `19700 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `207ms` / 速度 `9917 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `1.12 Mbps` / `IPv4` / 起播 `268ms` / 速度 `20297 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `2.40 Mbps` / `IPv4` / 起播 `203ms` / 速度 `20682 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `2.06 Mbps` / `IPv4` / 起播 `242ms` / 速度 `8760 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.08 Mbps` / `IPv4` / 起播 `358ms` / 速度 `3584 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.51 Mbps` / `IPv4` / 起播 `238ms` / 速度 `20862 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `323ms` / 速度 `3268 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `5.24 Mbps` / `IPv4` / 起播 `810ms` / 速度 `1799 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.22 Mbps` / `IPv4` / 起播 `365ms` / 速度 `4427 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `3.63 Mbps` / `IPv4` / 起播 `747ms` / 速度 `828 KB/s` (`Free-TV-IPTV`)

### 日本频道 (7)
- **Animax Asia India** — `1920x1080` / `4.47 Mbps` / `IPv4` / 起播 `1329ms` / 速度 `570 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `8.66 Mbps` / `IPv4` / 起播 `1405ms` / 速度 `1710 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.53 Mbps` / `IPv4` / 起播 `1189ms` / 速度 `1199 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `2492ms` / 速度 `469 KB/s` (`iptv-org-index`)
- **TV-U Yamagata** — `1440x1080` / `14.86 Mbps` / `IPv4` / 起播 `577ms` / 速度 `2049 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.31 Mbps` / `IPv4` / 起播 `1103ms` / 速度 `695 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `15.86 Mbps` / `IPv4` / 起播 `1298ms` / 速度 `5369 KB/s` (`iptv-org-jp`)

### 韩国频道 (14)
- **Arirang TV** — `1920x1080` / `3.88 Mbps` / `IPv4` / 起播 `844ms` / 速度 `1178 KB/s` (`Free-TV-IPTV`)
- **Arirang TV Korea** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `2179ms` / 速度 `469 KB/s` (`iptv-org-kr`)
- **Arirang TV UN** — `1920x1080` / `3.71 Mbps` / `IPv4` / 起播 `1923ms` / 速度 `539 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.43 Mbps` / `IPv4` / 起播 `1810ms` / 速度 `555 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.59 Mbps` / `IPv4` / 起播 `720ms` / 速度 `4700 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.75 Mbps` / `IPv4` / 起播 `683ms` / 速度 `4903 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `10.00 Mbps` / `IPv4` / 起播 `554ms` / 速度 `1724 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `9.86 Mbps` / `IPv4` / 起播 `1629ms` / 速度 `1467 KB/s` (`iptv-org-index`)
- **KBS TV** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `1329ms` / 速度 `1036 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `3.41 Mbps` / `IPv4` / 起播 `1529ms` / 速度 `344 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.22 Mbps` / `IPv4` / 起播 `1787ms` / 速度 `521 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.69 Mbps` / `IPv4` / 起播 `667ms` / 速度 `2005 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `4.68 Mbps` / `IPv4` / 起播 `2125ms` / 速度 `560 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.36 Mbps` / `IPv4` / 起播 `2140ms` / 速度 `552 KB/s` (`iptv-org-kr`)
