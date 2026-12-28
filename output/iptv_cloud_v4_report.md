# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-28 05:43:03`
- **耗时**: `140.4s`
- **真播 + 清晰度通过率**: `507 / 1771` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 25 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV5、CCTV5+、CCTV6、CCTV7 等 (25 个) |
| 全国卫视 | 36 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (36 个) |
| 河北地方 | 4 | 河北4K、河北农民、邢台生活、邢台综合 |
| 港台频道 | 21 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (21 个) |
| HBO频道 | 9 | HBO Family Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO (Czech Republic) 等 (9 个) |
| BBC频道 | 21 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth US、BBC First Turkiye 等 (21 个) |
| 欧美新闻财经 | 63 | ABC News、ABC News (Australia)、ABC News (India)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN 等 (63 个) |
| 日本频道 | 6 | Animax Asia India、NHK World Premium、NHK World-Japan、Sakuranbo TV、TV-U Yamagata、Weathernews |
| 韩国频道 | 16 | ABN、Arirang TV、Arirang TV Korea、Arirang TV UN、Arirang World、EBS Cinema、EBS Musika、EbS 等 (16 个) |

## 淘汰原因统计

- `URLError`: 486 条
- `HTTP 403`: 146 条
- `HTTP 404`: 124 条
- `slow speed N`: 71 条
- `TimeoutError`: 67 条
- `HTML page`: 63 条
- `SD N`: 59 条
- `slow startup N`: 52 条
- `low bitrate N`: 46 条
- `HTTP 500`: 41 条
- `VOD/loop playlist`: 15 条
- `invalid m3u8`: 9 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 50 |
| 备用源 · 移动IPv6 | 3 |
| 备用源 · 国内公网(vbskycn) | 6 |
| 备用源 · 国内公网(suxuang) | 8 |
| 备用源 · 国内公网(ChinaIPTV) | 2 |
| 备用源 · 国内公网(Guovin) | 48 |
| 备用源 · 海外官方(Free-TV) | 12 |
| 备用源 · 海外(iptv-org) | 6 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (25)
- **CCTV1** — `1920x1080` / `2.95 Mbps` / `IPv4` / 起播 `298ms` / 速度 `3008 KB/s` (`Guovin-iptv-api`)
- **CCTV2** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1274ms` / 速度 `430 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `242ms` / 速度 `3099 KB/s` (`Guovin-iptv-api`)
- **CCTV4** — `1920x1080` / `3.73 Mbps` / `IPv4` / 起播 `241ms` / 速度 `2965 KB/s` (`Guovin-iptv-api`)
- **CCTV5** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `292ms` / 速度 `3056 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `232ms` / 速度 `2694 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `3.16 Mbps` / `IPv4` / 起播 `301ms` / 速度 `2987 KB/s` (`Guovin-iptv-api`)
- **CCTV7** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `253ms` / 速度 `3233 KB/s` (`Guovin-iptv-api`)
- **CCTV8** — `1920x1080` / `4.22 Mbps` / `IPv4` / 起播 `236ms` / 速度 `3082 KB/s` (`best-fan-all`)
- **CCTV9** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `300ms` / 速度 `3013 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `3.26 Mbps` / `IPv4` / 起播 `241ms` / 速度 `3175 KB/s` (`Guovin-iptv-api`)
- **CCTV11** — `1920x1080` / `8.03 Mbps` / `IPv4` / 起播 `1403ms` / 速度 `425 KB/s` (`best-fan-all`)
- **CCTV12** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `238ms` / 速度 `3070 KB/s` (`Guovin-iptv-api`)
- **CCTV13** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `233ms` / 速度 `3037 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `3.13 Mbps` / `IPv4` / 起播 `313ms` / 速度 `3063 KB/s` (`Guovin-iptv-api`)
- **CCTV15** — `1920x1080` / `3.85 Mbps` / `IPv4` / 起播 `327ms` / 速度 `2713 KB/s` (`Guovin-iptv-api`)
- **CCTV16** — `1920x1080` / `8.98 Mbps` / `IPv4` / 起播 `1404ms` / 速度 `296 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1350ms` / 速度 `335 KB/s` (`best-fan-all`)
- **CGTN** — `1920x1080` / `5.42 Mbps` / `IPv4` / 起播 `446ms` / 速度 `15384 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.23 Mbps` / `IPv4` / 起播 `670ms` / 速度 `13682 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.40 Mbps` / `IPv4` / 起播 `425ms` / 速度 `14319 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `2744ms` / 速度 `518 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `200ms` / 速度 `3199 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.17 Mbps` / `IPv4` / 起播 `616ms` / 速度 `14593 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.22 Mbps` / `IPv4` / 起播 `220ms` / 速度 `3268 KB/s` (`iptv-org-index`)

### 全国卫视 (36)
- **北京卫视** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `236ms` / 速度 `3013 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `3.75 Mbps` / `IPv4` / 起播 `233ms` / 速度 `2982 KB/s` (`best-fan-all`)
- **浙江卫视** — `1920x1080` / `3.76 Mbps` / `IPv4` / 起播 `288ms` / 速度 `2978 KB/s` (`Guovin-iptv-api`)
- **江苏卫视** — `3840x2160` / `6.84 Mbps` / `IPv4` / 起播 `3151ms` / 速度 `538 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `10.19 Mbps` / `IPv4` / 起播 `1438ms` / 速度 `401 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `3.25 Mbps` / `IPv4` / 起播 `233ms` / 速度 `3001 KB/s` (`best-fan-all`)
- **广东卫视** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `243ms` / 速度 `3038 KB/s` (`best-fan-all`)
- **山东卫视** — `1920x1080` / `8.62 Mbps` / `IPv4` / 起播 `1359ms` / 速度 `424 KB/s` (`best-fan-all`)
- **河北卫视** — `3840x2160` / `7.17 Mbps` / `IPv4` / 起播 `2191ms` / 速度 `485 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `259ms` / 速度 `3622 KB/s` (`best-fan-all`)
- **安徽卫视** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `275ms` / 速度 `3526 KB/s` (`Guovin-iptv-api`)
- **湖北卫视** — `1920x1080` / `3.33 Mbps` / `IPv4` / 起播 `234ms` / 速度 `2969 KB/s` (`Guovin-iptv-api`)
- **黑龙江卫视** — `1920x1080` / `3.03 Mbps` / `IPv4` / 起播 `246ms` / 速度 `2954 KB/s` (`Guovin-iptv-api`)
- **辽宁卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `235ms` / 速度 `3009 KB/s` (`best-fan-all`)
- **四川卫视** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `241ms` / 速度 `1774 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `242ms` / 速度 `2646 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — `1920x1080` / `3.42 Mbps` / `IPv4` / 起播 `235ms` / 速度 `3021 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `234ms` / 速度 `3023 KB/s` (`Guovin-iptv-api`)
- **东南卫视** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `248ms` / 速度 `3580 KB/s` (`best-fan-all`)
- **云南卫视** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `192ms` / 速度 `3878 KB/s` (`best-fan-all`)
- **贵州卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1312ms` / 速度 `310 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `241ms` / 速度 `2973 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `193ms` / 速度 `3811 KB/s` (`best-fan-all`)
- **陕西卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `194ms` / 速度 `3766 KB/s` (`best-fan-all`)
- **吉林卫视** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `232ms` / 速度 `3057 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `240ms` / 速度 `2933 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `3.69 Mbps` / `IPv4` / 起播 `260ms` / 速度 `3878 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `192ms` / 速度 `3757 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `287ms` / 速度 `3015 KB/s` (`best-fan-all`)
- **新疆卫视** — `1920x1080` / `3.42 Mbps` / `IPv4` / 起播 `238ms` / 速度 `2989 KB/s` (`best-fan-all`)
- **西藏卫视** — `1920x1080` / `3.68 Mbps` / `IPv4` / 起播 `194ms` / 速度 `3823 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `3458ms` / 速度 `440 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `259ms` / 速度 `660 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `4.05 Mbps` / `IPv4` / 起播 `233ms` / 速度 `3016 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `242ms` / 速度 `3211 KB/s` (`best-fan-all`)
- **延边卫视** — `1920x1080` / `1.87 Mbps` / `IPv4` / 起播 `2929ms` / 速度 `3625 KB/s` (`best-fan-all`)

### 河北地方 (4)
- **河北4K** — `3840x2160` / `7.43 Mbps` / `IPv4` / 起播 `2741ms` / 速度 `472 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.35 Mbps` / `IPv4` / 起播 `2480ms` / 速度 `455 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `1.04 Mbps` / `IPv4` / 起播 `2175ms` / 速度 `466 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `2.00 Mbps` / `IPv4` / 起播 `1166ms` / 速度 `245 KB/s` (`suxuang-ipv4`)

### 港台频道 (21)
- **TVB翡翠台** — `3840x2160` / `15.35 Mbps` / `IPv4` / 起播 `547ms` / 速度 `2835 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `5.33 Mbps` / `IPv4` / 起播 `562ms` / 速度 `4833 KB/s` (`suxuang-ipv6`)
- **TVB Plus** — `1920x1080` / `4.83 Mbps` / `IPv4` / 起播 `510ms` / 速度 `3325 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `1.40 Mbps` / `IPv4` / 起播 `228ms` / 速度 `11394 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.64 Mbps` / `IPv4` / 起播 `163ms` / 速度 `10744 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `3.18 Mbps` / `IPv4` / 起播 `270ms` / 速度 `6660 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `255ms` / 速度 `3225 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `202ms` / 速度 `8239 KB/s` (`suxuang-ipv4`)
- **凤凰香港** — `720P` / `IPv4` / 起播 `503ms` / 速度 `397 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.29 Mbps` / `IPv4` / 起播 `266ms` / 速度 `2677 KB/s` (`suxuang-ipv4`)
- **港台电视32** — `1920x1080` / `5.34 Mbps` / `IPv4` / 起播 `425ms` / 速度 `4546 KB/s` (`suxuang-ipv6`)
- **TVBS亚洲** — `1920x1080` / `2.71 Mbps` / `IPv4` / 起播 `430ms` / 速度 `1917 KB/s` (`ChinaIPTV`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `969ms` / 速度 `303 KB/s` (`suxuang-ipv6`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `974ms` / 速度 `258 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.16 Mbps` / `IPv4` / 起播 `311ms` / 速度 `1884 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.22 Mbps` / `IPv4` / 起播 `307ms` / 速度 `1863 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.30 Mbps` / `IPv4` / 起播 `1682ms` / 速度 `313 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `190ms` / 速度 `5021 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.76 Mbps` / `IPv4` / 起播 `309ms` / 速度 `3652 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.65 Mbps` / `IPv4` / 起播 `445ms` / 速度 `9083 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `300ms` / 速度 `4565 KB/s` (`suxuang-ipv4`)

### HBO频道 (9)
- **HBO Family Latin America** — `1920x1080` / `2.71 Mbps` / `IPv4` / 起播 `388ms` / 速度 `1657 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.15 Mbps` / `IPv4` / 起播 `547ms` / 速度 `1085 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.17 Mbps` / `IPv4` / 起播 `609ms` / 速度 `1180 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America** — `1280x720` / `3.71 Mbps` / `IPv4` / 起播 `829ms` / 速度 `3107 KB/s` (`iptv-org-index`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.46 Mbps` / `IPv4` / 起播 `403ms` / 速度 `848 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.16 Mbps` / `IPv4` / 起播 `543ms` / 速度 `813 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.11 Mbps` / `IPv4` / 起播 `628ms` / 速度 `1146 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `542ms` / 速度 `1084 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.77 Mbps` / `IPv4` / 起播 `3037ms` / 速度 `3113 KB/s` (`iptv-org-index`)

### BBC频道 (21)
- **BBC America** — `1920x1080` / `5.16 Mbps` / `IPv4` / 起播 `312ms` / 速度 `2670 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.35 Mbps` / `IPv4` / 起播 `76ms` / 速度 `18314 KB/s` (`iptv-org-index`)
- **BBC Drama US** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `248ms` / 速度 `14442 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.67 Mbps` / `IPv4` / 起播 `80ms` / 速度 `21004 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `512ms` / 速度 `1150 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.76 Mbps` / `IPv4` / 起播 `510ms` / 速度 `879 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `928ms` / 速度 `1792 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.06 Mbps` / `IPv4` / 起播 `520ms` / 速度 `846 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.49 Mbps` / `IPv4` / 起播 `493ms` / 速度 `3457 KB/s` (`iptv-org-index`)
- **BBC Four** — `1920x1080` / `7.36 Mbps` / `IPv4` / 起播 `641ms` / 速度 `1022 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.67 Mbps` / `IPv4` / 起播 `222ms` / 速度 `15190 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `295ms` / 速度 `11853 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.63 Mbps` / `IPv4` / 起播 `139ms` / 速度 `15336 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `743ms` / 速度 `1129 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1280x720` / `3.38 Mbps` / `IPv4` / 起播 `317ms` / 速度 `2761 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.43 Mbps` / `IPv4` / 起播 `1166ms` / 速度 `1209 KB/s` (`iptv-org-index`)
- **BBC One** — `1280x720` / `5.50 Mbps` / `IPv4` / 起播 `1635ms` / 速度 `1286 KB/s` (`iptv-org-index`)
- **BBC Three** — `1920x1080` / `9.86 Mbps` / `IPv4` / 起播 `646ms` / 速度 `1356 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `0.78 Mbps` / `IPv4` / 起播 `361ms` / 速度 `18010 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.26 Mbps` / `IPv4` / 起播 `635ms` / 速度 `1027 KB/s` (`iptv-org-index`)
- **CBBC** — `720P` / `IPv4` / 起播 `277ms` / 速度 `546 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (63)
- **ABC News** — `1280x720` / `1.36 Mbps` / `IPv4` / 起播 `3210ms` / 速度 `503 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `1.32 Mbps` / `IPv4` / 起播 `349ms` / 速度 `7452 KB/s` (`iptv-org-index`)
- **ABC News (India)** — `1280x720` / `1.10 Mbps` / `IPv4` / 起播 `3650ms` / 速度 `407 KB/s` (`iptv-org-index`)
- **ABC News Live** — `720P` / `2.36 Mbps` / `IPv4` / 起播 `238ms` / 速度 `21069 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `4.97 Mbps` / `IPv4` / 起播 `409ms` / 速度 `1433 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.26 Mbps` / `IPv4` / 起播 `190ms` / 速度 `4068 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.32 Mbps` / `IPv4` / 起播 `476ms` / 速度 `4773 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.88 Mbps` / `IPv4` / 起播 `1075ms` / 速度 `1403 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.31 Mbps` / `IPv4` / 起播 `99ms` / 速度 `19492 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.43 Mbps` / `IPv4` / 起播 `157ms` / 速度 `6536 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `0.87 Mbps` / `IPv4` / 起播 `1959ms` / 速度 `1441 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `112ms` / 速度 `14561 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `5.26 Mbps` / `IPv4` / 起播 `187ms` / 速度 `8700 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `330ms` / 速度 `2094 KB/s` (`iptv-org-index`)
- **Bloomberg TV +** — `3840x2160` / `9.32 Mbps` / `IPv4` / 起播 `272ms` / 速度 `10094 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.44 Mbps` / `IPv4` / 起播 `288ms` / 速度 `19906 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `3.73 Mbps` / `IPv4` / 起播 `126ms` / 速度 `19671 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `375ms` / 速度 `3254 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.49 Mbps` / `IPv4` / 起播 `238ms` / 速度 `23556 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `4.97 Mbps` / `IPv4` / 起播 `275ms` / 速度 `20880 KB/s` (`suxuang-ipv6`)
- **CNBC Europe** — `1920x1080` / `4.09 Mbps` / `IPv4` / 起播 `433ms` / 速度 `3900 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `4.13 Mbps` / `IPv4` / 起播 `384ms` / 速度 `17003 KB/s` (`iptv-org-index`)
- **CNBC-e** — `1920x1080` / `1.40 Mbps` / `IPv4` / 起播 `2489ms` / 速度 `945 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.07 Mbps` / `IPv4` / 起播 `382ms` / 速度 `4255 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.27 Mbps` / `IPv4` / 起播 `417ms` / 速度 `8288 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.23 Mbps` / `IPv4` / 起播 `776ms` / 速度 `3402 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.33 Mbps` / `IPv4` / 起播 `353ms` / 速度 `4094 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `8.24 Mbps` / `IPv4` / 起播 `774ms` / 速度 `2389 KB/s` (`iptv-org-index`)
- **DW English** — `1920x1080` / `4.94 Mbps` / `IPv4` / 起播 `91ms` / 速度 `7876 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `5.85 Mbps` / `IPv4` / 起播 `445ms` / 速度 `2087 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (India)** — `1920x1080` / `1.40 Mbps` / `IPv4` / 起播 `1783ms` / 速度 `342 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.78 Mbps` / `IPv4` / 起播 `620ms` / 速度 `1361 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `310ms` / 速度 `2770 KB/s` (`iptv-org-index`)
- **Discovery Channel Southeast Asia** — `720P` / `IPv4` / 起播 `769ms` / 速度 `222 KB/s` (`iptv-org-index`)
- **Discovery Science** — `1920x1080` / `7.32 Mbps` / `IPv4` / 起播 `319ms` / 速度 `2714 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `2.23 Mbps` / `IPv4` / 起播 `1388ms` / 速度 `449 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.52 Mbps` / `IPv4` / 起播 `1745ms` / 速度 `986 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `7.41 Mbps` / `IPv4` / 起播 `846ms` / 速度 `854 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.67 Mbps` / `IPv4` / 起播 `81ms` / 速度 `20158 KB/s` (`Free-TV-IPTV`)
- **Fox News International** — `1920x1080` / `5.27 Mbps` / `IPv4` / 起播 `379ms` / 速度 `1708 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `5.17 Mbps` / `IPv4` / 起播 `160ms` / 速度 `8459 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1920x1080` / `5.21 Mbps` / `IPv4` / 起播 `670ms` / 速度 `1073 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `4.17 Mbps` / `IPv4` / 起播 `301ms` / 速度 `2095 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `362ms` / 速度 `6707 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.18 Mbps` / `IPv4` / 起播 `443ms` / 速度 `2180 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `5.11 Mbps` / `IPv4` / 起播 `240ms` / 速度 `6862 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.01 Mbps` / `IPv4` / 起播 `498ms` / 速度 `2668 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `1.18 Mbps` / `IPv4` / 起播 `115ms` / 速度 `19525 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.66 Mbps` / `IPv4` / 起播 `136ms` / 速度 `9347 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.66 Mbps` / `IPv4` / 起播 `239ms` / 速度 `13573 KB/s` (`Free-TV-IPTV`)
- **National Geographic Wild (Bulgaria)** — `720P` / `IPv4` / 起播 `1120ms` / 速度 `258 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `2.06 Mbps` / `IPv4` / 起播 `341ms` / 速度 `752 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `1.87 Mbps` / `IPv4` / 起播 `193ms` / 速度 `17800 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.37 Mbps` / `IPv4` / 起播 `184ms` / 速度 `18661 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `2.04 Mbps` / `IPv4` / 起播 `184ms` / 速度 `21522 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `2.22 Mbps` / `IPv4` / 起播 `186ms` / 速度 `16230 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `2.21 Mbps` / `IPv4` / 起播 `179ms` / 速度 `11948 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `6.05 Mbps` / `IPv4` / 起播 `250ms` / 速度 `927 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `219ms` / 速度 `18646 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.66 Mbps` / `IPv4` / 起播 `315ms` / 速度 `2440 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.83 Mbps` / `IPv4` / 起播 `349ms` / 速度 `2893 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.03 Mbps` / `IPv4` / 起播 `358ms` / 速度 `3632 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `3.20 Mbps` / `IPv4` / 起播 `390ms` / 速度 `2846 KB/s` (`Free-TV-IPTV`)

### 日本频道 (6)
- **Animax Asia India** — `1920x1080` / `4.86 Mbps` / `IPv4` / 起播 `467ms` / 速度 `1717 KB/s` (`iptv-org-index`)
- **NHK World Premium** — `1280x720` / `1.46 Mbps` / `IPv4` / 起播 `754ms` / 速度 `1628 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `4.01 Mbps` / `IPv4` / 起播 `2409ms` / 速度 `462 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `17.26 Mbps` / `IPv4` / 起播 `1218ms` / 速度 `8823 KB/s` (`iptv-org-jp`)
- **TV-U Yamagata** — `1440x1080` / `16.63 Mbps` / `IPv4` / 起播 `1004ms` / 速度 `1520 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.41 Mbps` / `IPv4` / 起播 `1200ms` / 速度 `582 KB/s` (`iptv-org-jp`)

### 韩国频道 (16)
- **ABN** — `1280x720` / `1.25 Mbps` / `IPv4` / 起播 `2868ms` / 速度 `954 KB/s` (`iptv-org-kr`)
- **Arirang TV** — `1920x1080` / `3.74 Mbps` / `IPv4` / 起播 `597ms` / 速度 `10844 KB/s` (`iptv-org-index`)
- **Arirang TV Korea** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `1676ms` / 速度 `450 KB/s` (`iptv-org-kr`)
- **Arirang TV UN** — `1920x1080` / `3.57 Mbps` / `IPv4` / 起播 `2077ms` / 速度 `432 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.66 Mbps` / `IPv4` / 起播 `1753ms` / 速度 `498 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.53 Mbps` / `IPv4` / 起播 `1947ms` / 速度 `748 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `3.00 Mbps` / `IPv4` / 起播 `3130ms` / 速度 `454 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `9.30 Mbps` / `IPv4` / 起播 `1095ms` / 速度 `1805 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `10.05 Mbps` / `IPv4` / 起播 `265ms` / 速度 `21818 KB/s` (`iptv-org-index`)
- **Gugbang TV** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `2147ms` / 速度 `310 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `2.80 Mbps` / `IPv4` / 起播 `1215ms` / 速度 `1824 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `4.07 Mbps` / `IPv4` / 起播 `1687ms` / 速度 `313 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.22 Mbps` / `IPv4` / 起播 `1901ms` / 速度 `637 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.69 Mbps` / `IPv4` / 起播 `711ms` / 速度 `1918 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `4.55 Mbps` / `IPv4` / 起播 `2722ms` / 速度 `511 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.05 Mbps` / `IPv4` / 起播 `3024ms` / 速度 `501 KB/s` (`iptv-org-kr`)
