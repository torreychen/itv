# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-20 04:31:05`
- **耗时**: `148.7s`
- **真播 + 清晰度通过率**: `551 / 1866` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 26 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (26 个) |
| 全国卫视 | 37 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (37 个) |
| 河北地方 | 5 | 河北4K、河北农民、邯郸新闻、邢台生活、邢台综合 |
| 港台频道 | 23 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (23 个) |
| HBO频道 | 14 | HBO Family Latin America、HBO Family Latin America HD、HBO Signature Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland) 等 (14 个) |
| BBC频道 | 19 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth Middle East、BBC Earth US 等 (19 个) |
| 欧美新闻财经 | 65 | ABC News、ABC News (Australia)、ABC News (India)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN 等 (65 个) |
| 日本频道 | 6 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、TV-U Yamagata、Weathernews |
| 韩国频道 | 14 | Arirang TV、Arirang UN、Arirang World、EBS Cinema、EbS、EbS+、KBS TV、KCTV 等 (14 个) |

## 淘汰原因统计

- `URLError`: 493 条
- `HTTP 404`: 128 条
- `HTTP 403`: 104 条
- `TimeoutError`: 96 条
- `slow speed N`: 94 条
- `SD N`: 74 条
- `HTML page`: 65 条
- `HTTP 429`: 48 条
- `slow startup N`: 47 条
- `HTTP 500`: 41 条
- `low bitrate N`: 28 条
- `VOD/loop playlist`: 13 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 51 |
| 备用源 · 移动IPv6 | 3 |
| 备用源 · 国内公网(vbskycn) | 8 |
| 备用源 · 国内公网(suxuang) | 9 |
| 备用源 · 国内公网(ChinaIPTV) | 3 |
| 备用源 · 国内公网(Guovin) | 49 |
| 备用源 · 海外官方(Free-TV) | 11 |
| 备用源 · 海外(iptv-org) | 8 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (26)
- **CCTV1** — `1920x1080` / `9.63 Mbps` / `IPv4` / 起播 `1374ms` / 速度 `419 KB/s` (`best-fan-all`)
- **CCTV2** — `720P` / `8.68 Mbps` / `IPv4` / 起播 `1249ms` / 速度 `470 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `266ms` / 速度 `2549 KB/s` (`Guovin-iptv-api`)
- **CCTV4** — `1920x1080` / `3.27 Mbps` / `IPv4` / 起播 `280ms` / 速度 `2890 KB/s` (`Guovin-iptv-api`)
- **CCTV4K** — `1920x1080` / `4.24 Mbps` / `IPv4` / 起播 `274ms` / 速度 `1116 KB/s` (`best-fan-all`)
- **CCTV5** — `1920x1080` / `7.88 Mbps` / `IPv4` / 起播 `1259ms` / 速度 `470 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `265ms` / 速度 `2802 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `7.95 Mbps` / `IPv4` / 起播 `1251ms` / 速度 `465 KB/s` (`best-fan-all`)
- **CCTV7** — `1920x1080` / `8.55 Mbps` / `IPv4` / 起播 `1303ms` / 速度 `373 KB/s` (`best-fan-all`)
- **CCTV8** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `259ms` / 速度 `2727 KB/s` (`best-fan-all`)
- **CCTV9** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `265ms` / 速度 `2711 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `8.39 Mbps` / `IPv4` / 起播 `1335ms` / 速度 `333 KB/s` (`best-fan-all`)
- **CCTV11** — `1920x1080` / `3.22 Mbps` / `IPv4` / 起播 `275ms` / 速度 `2928 KB/s` (`Guovin-iptv-api`)
- **CCTV12** — `1920x1080` / `8.94 Mbps` / `IPv4` / 起播 `1349ms` / 速度 `406 KB/s` (`best-fan-all`)
- **CCTV13** — `1920x1080` / `10.20 Mbps` / `IPv4` / 起播 `1371ms` / 速度 `421 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1264ms` / 速度 `464 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1295ms` / 速度 `471 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `3.89 Mbps` / `IPv4` / 起播 `315ms` / 速度 `1629 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `8.57 Mbps` / `IPv4` / 起播 `1325ms` / 速度 `339 KB/s` (`best-fan-all`)
- **CGTN** — `1920x1080` / `5.02 Mbps` / `IPv4` / 起播 `512ms` / 速度 `9223 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `711ms` / 速度 `3437 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.66 Mbps` / `IPv4` / 起播 `397ms` / 速度 `8839 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `200ms` / 速度 `8140 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.37 Mbps` / `IPv4` / 起播 `278ms` / 速度 `8911 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.03 Mbps` / `IPv4` / 起播 `678ms` / 速度 `7708 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.46 Mbps` / `IPv4` / 起播 `614ms` / 速度 `5216 KB/s` (`iptv-org-index`)

### 全国卫视 (37)
- **北京卫视** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `288ms` / 速度 `3477 KB/s` (`best-fan-all`)
- **湖南卫视** — `3840x2160` / `0.79 Mbps` / `IPv4` / 起播 `1985ms` / 速度 `235 KB/s` (`Guovin-iptv-api`)
- **浙江卫视** — `1920x1080` / `8.00 Mbps` / `IPv4` / 起播 `1317ms` / 速度 `445 KB/s` (`best-fan-all`)
- **江苏卫视** — `3840x2160` / `6.98 Mbps` / `IPv4` / 起播 `3342ms` / 速度 `447 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `3.02 Mbps` / `IPv4` / 起播 `262ms` / 速度 `2723 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `261ms` / 速度 `2658 KB/s` (`Guovin-iptv-api`)
- **广东卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1313ms` / 速度 `459 KB/s` (`best-fan-all`)
- **山东卫视** — `1920x1080` / `3.65 Mbps` / `IPv4` / 起播 `271ms` / 速度 `2743 KB/s` (`Guovin-iptv-api`)
- **河北卫视** — `1920x1080` / `3.71 Mbps` / `IPv4` / 起播 `215ms` / 速度 `3330 KB/s` (`best-fan-all`)
- **天津卫视** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `288ms` / 速度 `3378 KB/s` (`Guovin-iptv-api`)
- **安徽卫视** — `1920x1080` / `8.71 Mbps` / `IPv4` / 起播 `1234ms` / 速度 `479 KB/s` (`best-fan-all`)
- **湖北卫视** — `1920x1080` / `2.69 Mbps` / `IPv4` / 起播 `262ms` / 速度 `2056 KB/s` (`Guovin-iptv-api`)
- **黑龙江卫视** — `1920x1080` / `10.62 Mbps` / `IPv4` / 起播 `1391ms` / 速度 `330 KB/s` (`best-fan-all`)
- **辽宁卫视** — `1920x1080` / `3.27 Mbps` / `IPv4` / 起播 `262ms` / 速度 `2662 KB/s` (`Guovin-iptv-api`)
- **四川卫视** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `263ms` / 速度 `2039 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `2.88 Mbps` / `IPv4` / 起播 `221ms` / 速度 `2765 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — `1920x1080` / `10.59 Mbps` / `IPv4` / 起播 `1365ms` / 速度 `406 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1264ms` / 速度 `459 KB/s` (`best-fan-all`)
- **东南卫视** — `1920x1080` / `8.79 Mbps` / `IPv4` / 起播 `1232ms` / 速度 `478 KB/s` (`best-fan-all`)
- **云南卫视** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `217ms` / 速度 `3407 KB/s` (`best-fan-all`)
- **贵州卫视** — `1920x1080` / `3.79 Mbps` / `IPv4` / 起播 `260ms` / 速度 `2719 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `215ms` / 速度 `3463 KB/s` (`best-fan-all`)
- **山西卫视** — `1920x1080` / `10.67 Mbps` / `IPv4` / 起播 `1585ms` / 速度 `292 KB/s` (`best-fan-all`)
- **陕西卫视** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `286ms` / 速度 `3430 KB/s` (`best-fan-all`)
- **吉林卫视** — `1920x1080` / `10.78 Mbps` / `IPv4` / 起播 `1620ms` / 速度 `310 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `3.33 Mbps` / `IPv4` / 起播 `342ms` / 速度 `2525 KB/s` (`Guovin-iptv-api`)
- **宁夏卫视** — `1920x1080` / `3.22 Mbps` / `IPv4` / 起播 `217ms` / 速度 `3485 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `260ms` / 速度 `2702 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `2.98 Mbps` / `IPv4` / 起播 `260ms` / 速度 `2721 KB/s` (`best-fan-all`)
- **新疆卫视** — `1920x1080` / `3.09 Mbps` / `IPv4` / 起播 `270ms` / 速度 `2903 KB/s` (`best-fan-all`)
- **西藏卫视** — `1920x1080` / `3.80 Mbps` / `IPv4` / 起播 `214ms` / 速度 `3493 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.31 Mbps` / `IPv4` / 起播 `1644ms` / 速度 `425 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `8.88 Mbps` / `IPv4` / 起播 `1317ms` / 速度 `400 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `265ms` / 速度 `2657 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `265ms` / 速度 `2679 KB/s` (`Guovin-iptv-api`)
- **延边卫视** — `1920x1080` / `1.86 Mbps` / `IPv4` / 起播 `1922ms` / 速度 `3985 KB/s` (`best-fan-all`)
- **金鹰卡通** — `720P` / `3.74 Mbps` / `IPv4` / 起播 `2297ms` / 速度 `403 KB/s` (`best-fan-all`)

### 河北地方 (5)
- **河北4K** — `3840x2160` / `7.16 Mbps` / `IPv4` / 起播 `1730ms` / 速度 `485 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.32 Mbps` / `IPv4` / 起播 `2724ms` / 速度 `555 KB/s` (`vbskycn-ipv4`)
- **邯郸新闻** — `1920x1080` / `0.87 Mbps` / `IPv4` / 起播 `2215ms` / 速度 `518 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `1.04 Mbps` / `IPv4` / 起播 `2608ms` / 速度 `547 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.91 Mbps` / `IPv4` / 起播 `1414ms` / 速度 `464 KB/s` (`suxuang-ipv4`)

### 港台频道 (23)
- **TVB翡翠台** — `3840x2160` / `15.47 Mbps` / `IPv4` / 起播 `541ms` / 速度 `6973 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `4.31 Mbps` / `IPv4` / 起播 `544ms` / 速度 `2901 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `250ms` / 速度 `5718 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `190ms` / 速度 `6771 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.24 Mbps` / `IPv4` / 起播 `244ms` / 速度 `6542 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `2.31 Mbps` / `IPv4` / 起播 `215ms` / 速度 `7082 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `575ms` / 速度 `5662 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.75 Mbps` / `IPv4` / 起播 `296ms` / 速度 `7114 KB/s` (`suxuang-ipv4`)
- **凤凰香港** — `720P` / `IPv4` / 起播 `522ms` / 速度 `382 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.19 Mbps` / `IPv4` / 起播 `471ms` / 速度 `3753 KB/s` (`suxuang-ipv6`)
- **港台电视32** — `1920x1080` / `5.89 Mbps` / `IPv4` / 起播 `500ms` / 速度 `2193 KB/s` (`suxuang-ipv6`)
- **TVBS亚洲** — `1920x1080` / `2.71 Mbps` / `IPv4` / 起播 `430ms` / 速度 `1485 KB/s` (`ChinaIPTV`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `961ms` / 速度 `309 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `971ms` / 速度 `240 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.24 Mbps` / `IPv4` / 起播 `309ms` / 速度 `1925 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `977ms` / 速度 `260 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.19 Mbps` / `IPv4` / 起播 `301ms` / 速度 `1460 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.20 Mbps` / `IPv4` / 起播 `309ms` / 速度 `1903 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.22 Mbps` / `IPv4` / 起播 `1706ms` / 速度 `321 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `331ms` / 速度 `6729 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `310ms` / 速度 `2827 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.72 Mbps` / `IPv4` / 起播 `558ms` / 速度 `6806 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.29 Mbps` / `IPv4` / 起播 `351ms` / 速度 `6267 KB/s` (`suxuang-ipv4`)

### HBO频道 (14)
- **HBO Family Latin America** — `1920x1080` / `2.70 Mbps` / `IPv4` / 起播 `421ms` / 速度 `1654 KB/s` (`iptv-org-index`)
- **HBO Family Latin America HD** — `1920x1080` / `3.89 Mbps` / `IPv4` / 起播 `1144ms` / 速度 `1711 KB/s` (`iptv-org-index`)
- **HBO Signature Latin America** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `1068ms` / 速度 `1347 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.33 Mbps` / `IPv4` / 起播 `522ms` / 速度 `850 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.09 Mbps` / `IPv4` / 起播 `639ms` / 速度 `1212 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.64 Mbps` / `IPv4` / 起播 `432ms` / 速度 `1478 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.06 Mbps` / `IPv4` / 起播 `537ms` / 速度 `820 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.10 Mbps` / `IPv4` / 起播 `649ms` / 速度 `1199 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `537ms` / 速度 `814 KB/s` (`iptv-org-index`)
- **HBO Latin America** — `1920x1080` / `3.01 Mbps` / `IPv4` / 起播 `1105ms` / 速度 `1034 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.82 Mbps` / `IPv4` / 起播 `2361ms` / 速度 `3463 KB/s` (`iptv-org-index`)
- **HBO Pop Latin America** — `1920x1080` / `3.42 Mbps` / `IPv4` / 起播 `1065ms` / 速度 `1504 KB/s` (`iptv-org-index`)
- **HBO Xtreme Latin America** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `1182ms` / 速度 `1134 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `3.06 Mbps` / `IPv4` / 起播 `1060ms` / 速度 `1203 KB/s` (`iptv-org-index`)

### BBC频道 (19)
- **BBC America** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `343ms` / 速度 `952 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `303ms` / 速度 `7823 KB/s` (`iptv-org-index`)
- **BBC Drama US** — `1920x1080` / `4.47 Mbps` / `IPv4` / 起播 `290ms` / 速度 `9385 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.55 Mbps` / `IPv4` / 起播 `139ms` / 速度 `5169 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `512ms` / 速度 `1146 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.78 Mbps` / `IPv4` / 起播 `508ms` / 速度 `1152 KB/s` (`iptv-org-index`)
- **BBC Earth Middle East** — `1920x1080` / `7.04 Mbps` / `IPv4` / 起播 `758ms` / 速度 `1030 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.38 Mbps` / `IPv4` / 起播 `767ms` / 速度 `1609 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.15 Mbps` / `IPv4` / 起播 `506ms` / 速度 `860 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.91 Mbps` / `IPv4` / 起播 `270ms` / 速度 `4650 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.55 Mbps` / `IPv4` / 起播 `289ms` / 速度 `2899 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.60 Mbps` / `IPv4` / 起播 `353ms` / 速度 `3367 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.81 Mbps` / `IPv4` / 起播 `98ms` / 速度 `6839 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `707ms` / 速度 `1165 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `5.32 Mbps` / `IPv4` / 起播 `321ms` / 速度 `1196 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `10.84 Mbps` / `IPv4` / 起播 `1067ms` / 速度 `1279 KB/s` (`iptv-org-index`)
- **BBC One** — `1280x720` / `5.17 Mbps` / `IPv4` / 起播 `1620ms` / 速度 `1214 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `0.78 Mbps` / `IPv4` / 起播 `408ms` / 速度 `9249 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.49 Mbps` / `IPv4` / 起播 `958ms` / 速度 `1259 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (65)
- **ABC News** — `1280x720` / `4.19 Mbps` / `IPv4` / 起播 `2892ms` / 速度 `492 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `3.04 Mbps` / `IPv4` / 起播 `131ms` / 速度 `6484 KB/s` (`iptv-org-index`)
- **ABC News (India)** — `1280x720` / `1.35 Mbps` / `IPv4` / 起播 `3959ms` / 速度 `602 KB/s` (`iptv-org-index`)
- **ABC News Live** — `1920x1080` / `4.26 Mbps` / `IPv4` / 起播 `854ms` / 速度 `2511 KB/s` (`suxuang-ipv6`)
- **ABC News Live 1** — `1920x1080` / `4.92 Mbps` / `IPv4` / 起播 `294ms` / 速度 `2818 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.39 Mbps` / `IPv4` / 起播 `277ms` / 速度 `2917 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.41 Mbps` / `IPv4` / 起播 `558ms` / 速度 `1420 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.90 Mbps` / `IPv4` / 起播 `1267ms` / 速度 `3389 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.78 Mbps` / `IPv4` / 起播 `363ms` / 速度 `2082 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.61 Mbps` / `IPv4` / 起播 `926ms` / 速度 `996 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `1.25 Mbps` / `IPv4` / 起播 `2052ms` / 速度 `1286 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `2.83 Mbps` / `IPv4` / 起播 `192ms` / 速度 `8045 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `4.08 Mbps` / `IPv4` / 起播 `344ms` / 速度 `5045 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1920x1080` / `3.91 Mbps` / `IPv4` / 起播 `314ms` / 速度 `2040 KB/s` (`iptv-org-index`)
- **Bloomberg TV +** — `3840x2160` / `10.97 Mbps` / `IPv4` / 起播 `285ms` / 速度 `4708 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.52 Mbps` / `IPv4` / 起播 `196ms` / 速度 `7763 KB/s` (`iptv-org-index`)
- **Bloomberg TV Bulgaria** — `720P` / `IPv4` / 起播 `966ms` / 速度 `247 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `166ms` / 速度 `6438 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `1.62 Mbps` / `IPv4` / 起播 `621ms` / 速度 `1363 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.53 Mbps` / `IPv4` / 起播 `266ms` / 速度 `8956 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `4.75 Mbps` / `IPv4` / 起播 `318ms` / 速度 `9275 KB/s` (`suxuang-ipv6`)
- **CNBC Europe** — `1920x1080` / `4.08 Mbps` / `IPv4` / 起播 `571ms` / 速度 `2914 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `3.79 Mbps` / `IPv4` / 起播 `473ms` / 速度 `8282 KB/s` (`iptv-org-index`)
- **CNBC-e** — `1920x1080` / `1.76 Mbps` / `IPv4` / 起播 `3128ms` / 速度 `947 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.50 Mbps` / `IPv4` / 起播 `563ms` / 速度 `2820 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.43 Mbps` / `IPv4` / 起播 `959ms` / 速度 `2252 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `703ms` / 速度 `3509 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `401ms` / 速度 `3114 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `4.71 Mbps` / `IPv4` / 起播 `315ms` / 速度 `4074 KB/s` (`Free-TV-IPTV`)
- **DW English** — `1920x1080` / `4.93 Mbps` / `IPv4` / 起播 `141ms` / 速度 `6468 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `7.42 Mbps` / `IPv4` / 起播 `690ms` / 速度 `2285 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (Bulgaria)** — `720P` / `IPv4` / 起播 `603ms` / 速度 `371 KB/s` (`iptv-org-index`)
- **Discovery Channel (France)** — `1920x1080` / `5.02 Mbps` / `IPv4` / 起播 `722ms` / 速度 `1082 KB/s` (`iptv-org-index`)
- **Discovery Channel (Norway)** — `1920x1080` / `3.73 Mbps` / `IPv4` / 起播 `769ms` / 速度 `1042 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.85 Mbps` / `IPv4` / 起播 `620ms` / 速度 `1031 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `5.29 Mbps` / `IPv4` / 起播 `297ms` / 速度 `2864 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `8.00 Mbps` / `IPv4` / 起播 `330ms` / 速度 `2619 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `1.50 Mbps` / `IPv4` / 起播 `1402ms` / 速度 `591 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.49 Mbps` / `IPv4` / 起播 `1205ms` / 速度 `1226 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `835ms` / 速度 `868 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.55 Mbps` / `IPv4` / 起播 `232ms` / 速度 `2194 KB/s` (`Free-TV-IPTV`)
- **Fox Soul** — `1920x1080` / `4.99 Mbps` / `IPv4` / 起播 `260ms` / 速度 `5000 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `2.59 Mbps` / `IPv4` / 起播 `648ms` / 速度 `1085 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `2.64 Mbps` / `IPv4` / 起播 `380ms` / 速度 `2795 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.33 Mbps` / `IPv4` / 起播 `733ms` / 速度 `1242 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `4.50 Mbps` / `IPv4` / 起播 `288ms` / 速度 `4686 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `4.80 Mbps` / `IPv4` / 起播 `677ms` / 速度 `2115 KB/s` (`iptv-org-index`)
- **Investigation Discovery Europe** — `1920x1080` / `7.31 Mbps` / `IPv4` / 起播 `715ms` / 速度 `1074 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `1.23 Mbps` / `IPv4` / 起播 `159ms` / 速度 `6432 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.63 Mbps` / `IPv4` / 起播 `286ms` / 速度 `5160 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.63 Mbps` / `IPv4` / 起播 `288ms` / 速度 `3486 KB/s` (`Free-TV-IPTV`)
- **National Geographic (Bulgaria)** — `720P` / `IPv4` / 起播 `732ms` / 速度 `367 KB/s` (`iptv-org-index`)
- **National Geographic (Sweden)** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `734ms` / 速度 `1101 KB/s` (`iptv-org-index`)
- **National Geographic Wild (Bulgaria)** — `720P` / `IPv4` / 起播 `1137ms` / 速度 `365 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `4.04 Mbps` / `IPv4` / 起播 `326ms` / 速度 `743 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `4.09 Mbps` / `IPv4` / 起播 `324ms` / 速度 `8927 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `171ms` / 速度 `8749 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `2.31 Mbps` / `IPv4` / 起播 `327ms` / 速度 `8909 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `3.24 Mbps` / `IPv4` / 起播 `247ms` / 速度 `8200 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `1.91 Mbps` / `IPv4` / 起播 `245ms` / 速度 `8384 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.59 Mbps` / `IPv4` / 起播 `322ms` / 速度 `2735 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `223ms` / 速度 `9471 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.07 Mbps` / `IPv4` / 起播 `225ms` / 速度 `8163 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `5.36 Mbps` / `IPv4` / 起播 `1416ms` / 速度 `569 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.59 Mbps` / `IPv4` / 起播 `417ms` / 速度 `2963 KB/s` (`Free-TV-IPTV`)

### 日本频道 (6)
- **Animax Asia India** — `1920x1080` / `3.13 Mbps` / `IPv4` / 起播 `587ms` / 速度 `1577 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.63 Mbps` / `IPv4` / 起播 `1345ms` / 速度 `1520 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.54 Mbps` / `IPv4` / 起播 `1248ms` / 速度 `1193 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `4.11 Mbps` / `IPv4` / 起播 `2568ms` / 速度 `452 KB/s` (`iptv-org-index`)
- **TV-U Yamagata** — `1440x1080` / `16.62 Mbps` / `IPv4` / 起播 `1044ms` / 速度 `1316 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.57 Mbps` / `IPv4` / 起播 `1292ms` / 速度 `659 KB/s` (`iptv-org-jp`)

### 韩国频道 (14)
- **Arirang TV** — `1920x1080` / `3.80 Mbps` / `IPv4` / 起播 `1081ms` / 速度 `7881 KB/s` (`iptv-org-kr`)
- **Arirang UN** — `1920x1080` / `3.35 Mbps` / `IPv4` / 起播 `2607ms` / 速度 `585 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.77 Mbps` / `IPv4` / 起播 `1509ms` / 速度 `503 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.57 Mbps` / `IPv4` / 起播 `452ms` / 速度 `6927 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `10.17 Mbps` / `IPv4` / 起播 `1211ms` / 速度 `1748 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `9.93 Mbps` / `IPv4` / 起播 `1215ms` / 速度 `1682 KB/s` (`iptv-org-index`)
- **KBS TV** — `1280x720` / `3.42 Mbps` / `IPv4` / 起播 `1126ms` / 速度 `1259 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `4.04 Mbps` / `IPv4` / 起播 `1612ms` / 速度 `329 KB/s` (`iptv-org-kr`)
- **NBS** — `1280x720` / `1.42 Mbps` / `IPv4` / 起播 `3573ms` / 速度 `362 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.22 Mbps` / `IPv4` / 起播 `1877ms` / 速度 `490 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.74 Mbps` / `IPv4` / 起播 `660ms` / 速度 `1709 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `3.88 Mbps` / `IPv4` / 起播 `2902ms` / 速度 `517 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.37 Mbps` / `IPv4` / 起播 `2886ms` / 速度 `539 KB/s` (`iptv-org-kr`)
- **WBC TV** — `1920x1080` / `2.73 Mbps` / `IPv4` / 起播 `4128ms` / 速度 `531 KB/s` (`iptv-org-kr`)
