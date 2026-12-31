# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-31 23:22:35`
- **耗时**: `143.8s`
- **真播 + 清晰度通过率**: `517 / 1822` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 28 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (28 个) |
| 全国卫视 | 38 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (38 个) |
| 河北地方 | 6 | 河北4K、河北农民、邯郸新闻、邯郸科技教育、邢台生活、邢台综合 |
| 港台频道 | 21 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (21 个) |
| HBO频道 | 10 | HBO Family Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO (Czech Republic)、HBO Latin America SD 等 (10 个) |
| BBC频道 | 20 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth US、BBC First Turkiye 等 (20 个) |
| 欧美新闻财经 | 65 | ABC News、ABC News (Australia)、ABC News (India)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN 等 (65 个) |
| 日本频道 | 7 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、Sakuranbo TV、TV-U Yamagata、Weathernews |
| 韩国频道 | 17 | ABN、Arirang TV、Arirang TV Korea、Arirang TV UN、Arirang World、EBS Cinema、EBS Musika、EbS 等 (17 个) |

## 淘汰原因统计

- `URLError`: 501 条
- `slow speed N`: 116 条
- `HTTP 404`: 114 条
- `HTTP 403`: 98 条
- `SD N`: 95 条
- `TimeoutError`: 75 条
- `HTML page`: 71 条
- `HTTP 429`: 43 条
- `low bitrate N`: 41 条
- `HTTP 500`: 41 条
- `slow startup N`: 13 条
- `VOD/loop playlist`: 12 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 47 |
| 备用源 · 移动IPv6 | 3 |
| 备用源 · 国内公网(vbskycn) | 5 |
| 备用源 · 国内公网(suxuang) | 8 |
| 备用源 · 国内公网(ChinaIPTV) | 4 |
| 备用源 · 国内公网(Guovin) | 49 |
| 备用源 · 海外官方(Free-TV) | 10 |
| 备用源 · 海外(iptv-org) | 8 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (28)
- **CCTV1** — `1920x1080` / `4.10 Mbps` / `IPv4` / 起播 `331ms` / 速度 `2681 KB/s` (`Guovin-iptv-api`)
- **CCTV2** — `1920x1080` / `7.72 Mbps` / `IPv4` / 起播 `976ms` / 速度 `593 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `8.33 Mbps` / `IPv4` / 起播 `1006ms` / 速度 `577 KB/s` (`best-fan-all`)
- **CCTV4** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `256ms` / 速度 `2628 KB/s` (`best-fan-all`)
- **CCTV4K** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `263ms` / 速度 `2700 KB/s` (`best-fan-all`)
- **CCTV5** — `1920x1080` / `8.73 Mbps` / `IPv4` / 起播 `307ms` / 速度 `2674 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `3570ms` / 速度 `444 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `3.08 Mbps` / `IPv4` / 起播 `341ms` / 速度 `2758 KB/s` (`best-fan-all`)
- **CCTV7** — `1920x1080` / `10.39 Mbps` / `IPv4` / 起播 `1153ms` / 速度 `502 KB/s` (`best-fan-all`)
- **CCTV8** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `330ms` / 速度 `2697 KB/s` (`Guovin-iptv-api`)
- **CCTV8K** — `1920x1080` / `4.22 Mbps` / `IPv4` / 起播 `267ms` / 速度 `1914 KB/s` (`iptv-org-index`)
- **CCTV9** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `260ms` / 速度 `2674 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `266ms` / 速度 `2704 KB/s` (`Guovin-iptv-api`)
- **CCTV11** — `1920x1080` / `10.48 Mbps` / `IPv4` / 起播 `1306ms` / 速度 `455 KB/s` (`best-fan-all`)
- **CCTV12** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1192ms` / 速度 `488 KB/s` (`best-fan-all`)
- **CCTV13** — `1920x1080` / `7.97 Mbps` / `IPv4` / 起播 `1028ms` / 速度 `263 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `260ms` / 速度 `2700 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `10.96 Mbps` / `IPv4` / 起播 `1060ms` / 速度 `532 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `3.69 Mbps` / `IPv4` / 起播 `265ms` / 速度 `2771 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `259ms` / 速度 `2718 KB/s` (`best-fan-all`)
- **CCTV风云足球** — `1920x1080` / `8.94 Mbps` / `IPv4` / 起播 `1255ms` / 速度 `235 KB/s` (`suxuang-ipv6`)
- **CGTN** — `1920x1080` / `5.32 Mbps` / `IPv4` / 起播 `425ms` / 速度 `8454 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.05 Mbps` / `IPv4` / 起播 `656ms` / 速度 `3804 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.42 Mbps` / `IPv4` / 起播 `283ms` / 速度 `9587 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.52 Mbps` / `IPv4` / 起播 `1045ms` / 速度 `1178 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `399ms` / 速度 `8411 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `3.96 Mbps` / `IPv4` / 起播 `283ms` / 速度 `3603 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `818ms` / 速度 `2042 KB/s` (`iptv-org-index`)

### 全国卫视 (38)
- **北京卫视** — `1920x1080` / `2.55 Mbps` / `IPv4` / 起播 `261ms` / 速度 `2683 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `8.94 Mbps` / `IPv4` / 起播 `1034ms` / 速度 `609 KB/s` (`best-fan-all`)
- **浙江卫视** — `1920x1080` / `3.17 Mbps` / `IPv4` / 起播 `264ms` / 速度 `2693 KB/s` (`Guovin-iptv-api`)
- **江苏卫视** — `3840x2160` / `6.89 Mbps` / `IPv4` / 起播 `3167ms` / 速度 `709 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `7.99 Mbps` / `IPv4` / 起播 `1349ms` / 速度 `443 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `6.73 Mbps` / `IPv4` / 起播 `306ms` / 速度 `2726 KB/s` (`best-fan-all`)
- **广东卫视** — `1920x1080` / `8.35 Mbps` / `IPv4` / 起播 `969ms` / 速度 `607 KB/s` (`best-fan-all`)
- **山东卫视** — `1920x1080` / `7.94 Mbps` / `IPv4` / 起播 `1023ms` / 速度 `566 KB/s` (`best-fan-all`)
- **河北卫视** — `3840x2160` / `7.15 Mbps` / `IPv4` / 起播 `2324ms` / 速度 `493 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `269ms` / 速度 `2917 KB/s` (`Guovin-iptv-api`)
- **安徽卫视** — `1920x1080` / `8.97 Mbps` / `IPv4` / 起播 `985ms` / 速度 `619 KB/s` (`best-fan-all`)
- **湖北卫视** — `1920x1080` / `7.99 Mbps` / `IPv4` / 起播 `1032ms` / 速度 `554 KB/s` (`best-fan-all`)
- **黑龙江卫视** — `1920x1080` / `3.57 Mbps` / `IPv4` / 起播 `219ms` / 速度 `3430 KB/s` (`best-fan-all`)
- **辽宁卫视** — `1920x1080` / `3.68 Mbps` / `IPv4` / 起播 `258ms` / 速度 `2745 KB/s` (`best-fan-all`)
- **四川卫视** — `1920x1080` / `7.94 Mbps` / `IPv4` / 起播 `982ms` / 速度 `451 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `3.27 Mbps` / `IPv4` / 起播 `213ms` / 速度 `3463 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `261ms` / 速度 `2724 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `261ms` / 速度 `3445 KB/s` (`best-fan-all`)
- **东南卫视** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `265ms` / 速度 `2684 KB/s` (`Guovin-iptv-api`)
- **云南卫视** — `1920x1080` / `4.24 Mbps` / `IPv4` / 起播 `214ms` / 速度 `3437 KB/s` (`Guovin-iptv-api`)
- **贵州卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `215ms` / 速度 `3484 KB/s` (`Guovin-iptv-api`)
- **广西卫视** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `226ms` / 速度 `3422 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `287ms` / 速度 `3390 KB/s` (`best-fan-all`)
- **陕西卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1447ms` / 速度 `409 KB/s` (`best-fan-all`)
- **吉林卫视** — `1920x1080` / `3.13 Mbps` / `IPv4` / 起播 `261ms` / 速度 `2681 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `2581ms` / 速度 `453 KB/s` (`vbskycn-ipv4`)
- **宁夏卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `220ms` / 速度 `3406 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `2.55 Mbps` / `IPv4` / 起播 `220ms` / 速度 `3400 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `308ms` / 速度 `2745 KB/s` (`Guovin-iptv-api`)
- **新疆卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `263ms` / 速度 `2782 KB/s` (`Guovin-iptv-api`)
- **西藏卫视** — `1920x1080` / `2.64 Mbps` / `IPv4` / 起播 `2217ms` / 速度 `541 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `1725ms` / 速度 `438 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `215ms` / 速度 `3509 KB/s` (`best-fan-all`)
- **海峡卫视** — `1920x1080` / `4.53 Mbps` / `IPv4` / 起播 `1744ms` / 速度 `705 KB/s` (`suxuang-ipv4`)
- **大湾区卫视** — `1920x1080` / `3.39 Mbps` / `IPv4` / 起播 `260ms` / 速度 `2692 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `8.94 Mbps` / `IPv4` / 起播 `1225ms` / 速度 `491 KB/s` (`best-fan-all`)
- **延边卫视** — `1920x1080` / `1.88 Mbps` / `IPv4` / 起播 `2221ms` / 速度 `4466 KB/s` (`best-fan-all`)
- **金鹰卡通** — `720P` / `3.81 Mbps` / `IPv4` / 起播 `1506ms` / 速度 `384 KB/s` (`best-fan-all`)

### 河北地方 (6)
- **河北4K** — `3840x2160` / `7.43 Mbps` / `IPv4` / 起播 `1612ms` / 速度 `494 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.45 Mbps` / `IPv4` / 起播 `1968ms` / 速度 `715 KB/s` (`vbskycn-ipv4`)
- **邯郸新闻** — `1920x1080` / `2.01 Mbps` / `IPv4` / 起播 `1483ms` / 速度 `569 KB/s` (`vbskycn-ipv4`)
- **邯郸科技教育** — `1920x1080` / `3.71 Mbps` / `IPv4` / 起播 `1435ms` / 速度 `580 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `1.05 Mbps` / `IPv4` / 起播 `1922ms` / 速度 `619 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.99 Mbps` / `IPv4` / 起播 `1246ms` / 速度 `455 KB/s` (`suxuang-ipv4`)

### 港台频道 (21)
- **TVB翡翠台** — `3840x2160` / `13.72 Mbps` / `IPv4` / 起播 `314ms` / 速度 `5422 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `2.54 Mbps` / `IPv4` / 起播 `308ms` / 速度 `3179 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `5.00 Mbps` / `IPv4` / 起播 `381ms` / 速度 `2119 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `3.86 Mbps` / `IPv4` / 起播 `259ms` / 速度 `6666 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.89 Mbps` / `IPv4` / 起播 `213ms` / 速度 `6013 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `1.19 Mbps` / `IPv4` / 起播 `244ms` / 速度 `3362 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.80 Mbps` / `IPv4` / 起播 `363ms` / 速度 `2824 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `249ms` / 速度 `7048 KB/s` (`suxuang-ipv4`)
- **凤凰香港** — `720P` / `IPv4` / 起播 `522ms` / 速度 `382 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.26 Mbps` / `IPv4` / 起播 `522ms` / 速度 `6877 KB/s` (`suxuang-ipv6`)
- **港台电视32** — `1920x1080` / `5.02 Mbps` / `IPv4` / 起播 `535ms` / 速度 `1851 KB/s` (`suxuang-ipv6`)
- **TVBS亚洲** — `1920x1080` / `2.74 Mbps` / `IPv4` / 起播 `309ms` / 速度 `1917 KB/s` (`Guovin-iptv-api`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `968ms` / 速度 `260 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `956ms` / 速度 `247 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.20 Mbps` / `IPv4` / 起播 `300ms` / 速度 `1925 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `943ms` / 速度 `309 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.37 Mbps` / `IPv4` / 起播 `307ms` / 速度 `1896 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.13 Mbps` / `IPv4` / 起播 `299ms` / 速度 `450 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.28 Mbps` / `IPv4` / 起播 `1643ms` / 速度 `322 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.80 Mbps` / `IPv4` / 起播 `223ms` / 速度 `6768 KB/s` (`suxuang-ipv4`)
- **翡翠台北美版** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `389ms` / 速度 `2086 KB/s` (`suxuang-ipv4`)

### HBO频道 (10)
- **HBO Family Latin America** — `1920x1080` / `0.98 Mbps` / `IPv4` / 起播 `392ms` / 速度 `1362 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `522ms` / 速度 `1106 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.16 Mbps` / `IPv4` / 起播 `639ms` / 速度 `1279 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.48 Mbps` / `IPv4` / 起播 `394ms` / 速度 `1549 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `530ms` / 速度 `1120 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.12 Mbps` / `IPv4` / 起播 `644ms` / 速度 `1294 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `533ms` / 速度 `1044 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.73 Mbps` / `IPv4` / 起播 `2634ms` / 速度 `3437 KB/s` (`iptv-org-index`)
- **HBO Pop Latin America** — `1920x1080` / `2.11 Mbps` / `IPv4` / 起播 `51ms` / 速度 `8819 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `2.62 Mbps` / `IPv4` / 起播 `54ms` / 速度 `8816 KB/s` (`iptv-org-index`)

### BBC频道 (20)
- **BBC America** — `1920x1080` / `2.58 Mbps` / `IPv4` / 起播 `329ms` / 速度 `832 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.48 Mbps` / `IPv4` / 起播 `347ms` / 速度 `8949 KB/s` (`Free-TV-IPTV`)
- **BBC Drama US** — `1920x1080` / `5.05 Mbps` / `IPv4` / 起播 `225ms` / 速度 `9522 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.55 Mbps` / `IPv4` / 起播 `205ms` / 速度 `5502 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.22 Mbps` / `IPv4` / 起播 `503ms` / 速度 `1082 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `514ms` / 速度 `1000 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.53 Mbps` / `IPv4` / 起播 `724ms` / 速度 `1712 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `521ms` / 速度 `1013 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.47 Mbps` / `IPv4` / 起播 `243ms` / 速度 `3225 KB/s` (`iptv-org-index`)
- **BBC Four** — `1920x1080` / `1.35 Mbps` / `IPv4` / 起播 `625ms` / 速度 `1368 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.55 Mbps` / `IPv4` / 起播 `331ms` / 速度 `5562 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `465ms` / 速度 `5941 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.35 Mbps` / `IPv4` / 起播 `215ms` / 速度 `1991 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.11 Mbps` / `IPv4` / 起播 `725ms` / 速度 `1134 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `333ms` / 速度 `851 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.38 Mbps` / `IPv4` / 起播 `1096ms` / 速度 `1203 KB/s` (`iptv-org-index`)
- **BBC Three** — `1920x1080` / `4.92 Mbps` / `IPv4` / 起播 `647ms` / 速度 `1367 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.63 Mbps` / `IPv4` / 起播 `442ms` / 速度 `2019 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.43 Mbps` / `IPv4` / 起播 `641ms` / 速度 `1372 KB/s` (`iptv-org-index`)
- **CBBC** — `720P` / `IPv4` / 起播 `290ms` / 速度 `570 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (65)
- **ABC News** — `1280x720` / `1.93 Mbps` / `IPv4` / 起播 `2223ms` / 速度 `535 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `2.50 Mbps` / `IPv4` / 起播 `277ms` / 速度 `7025 KB/s` (`iptv-org-index`)
- **ABC News (India)** — `1280x720` / `1.24 Mbps` / `IPv4` / 起播 `2467ms` / 速度 `571 KB/s` (`iptv-org-index`)
- **ABC News Live** — `720P` / `2.67 Mbps` / `IPv4` / 起播 `350ms` / 速度 `5930 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `5.00 Mbps` / `IPv4` / 起播 `248ms` / 速度 `5300 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `7.16 Mbps` / `IPv4` / 起播 `131ms` / 速度 `6036 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.05 Mbps` / `IPv4` / 起播 `336ms` / 速度 `3103 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.87 Mbps` / `IPv4` / 起播 `900ms` / 速度 `715 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `301ms` / 速度 `4919 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.35 Mbps` / `IPv4` / 起播 `250ms` / 速度 `3701 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `1.31 Mbps` / `IPv4` / 起播 `2025ms` / 速度 `1327 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `3.84 Mbps` / `IPv4` / 起播 `299ms` / 速度 `5304 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `5.22 Mbps` / `IPv4` / 起播 `246ms` / 速度 `5876 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1920x1080` / `2.50 Mbps` / `IPv4` / 起播 `306ms` / 速度 `2499 KB/s` (`iptv-org-index`)
- **Bloomberg TV +** — `3840x2160` / `9.28 Mbps` / `IPv4` / 起播 `306ms` / 速度 `5944 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.76 Mbps` / `IPv4` / 起播 `216ms` / 速度 `5896 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `2.72 Mbps` / `IPv4` / 起播 `318ms` / 速度 `8599 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `394ms` / 速度 `3435 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.61 Mbps` / `IPv4` / 起播 `304ms` / 速度 `6045 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `4.85 Mbps` / `IPv4` / 起播 `142ms` / 速度 `8041 KB/s` (`suxuang-ipv6`)
- **CNA International** — `1280x720` / `1.91 Mbps` / `IPv4` / 起播 `2791ms` / 速度 `621 KB/s` (`iptv-org-index`)
- **CNBC Europe** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `344ms` / 速度 `3190 KB/s` (`Free-TV-IPTV`)
- **CNBC-e** — `1920x1080` / `2.33 Mbps` / `IPv4` / 起播 `3799ms` / 速度 `923 KB/s` (`iptv-org-index`)
- **CNN** — `1920x1080` / `1.06 Mbps` / `IPv4` / 起播 `832ms` / 速度 `731 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.11 Mbps` / `IPv4` / 起播 `301ms` / 速度 `4695 KB/s` (`iptv-org-index`)
- **CNN Headlines International** — `720P` / `2.37 Mbps` / `IPv4` / 起播 `437ms` / 速度 `2913 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `4.77 Mbps` / `IPv4` / 起播 `809ms` / 速度 `4153 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.47 Mbps` / `IPv4` / 起播 `1029ms` / 速度 `2271 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `3.94 Mbps` / `IPv4` / 起播 `380ms` / 速度 `4974 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `8.11 Mbps` / `IPv4` / 起播 `625ms` / 速度 `1338 KB/s` (`iptv-org-index`)
- **DW English** — `1920x1080` / `5.41 Mbps` / `IPv4` / 起播 `576ms` / 速度 `1180 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `5.27 Mbps` / `IPv4` / 起播 `568ms` / 速度 `2756 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (India)** — `1920x1080` / `1.40 Mbps` / `IPv4` / 起播 `1589ms` / 速度 `361 KB/s` (`iptv-org-index`)
- **Discovery Channel (Russia)** — `1920x1080` / `3.74 Mbps` / `IPv4` / 起播 `1021ms` / 速度 `807 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.76 Mbps` / `IPv4` / 起播 `620ms` / 速度 `1036 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `5.23 Mbps` / `IPv4` / 起播 `325ms` / 速度 `641 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `9.47 Mbps` / `IPv4` / 起播 `309ms` / 速度 `1678 KB/s` (`iptv-org-index`)
- **Discovery Science Europe UK** — `1280x720` / `8.10 Mbps` / `IPv4` / 起播 `636ms` / 速度 `1026 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `2.33 Mbps` / `IPv4` / 起播 `1445ms` / 速度 `587 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.60 Mbps` / `IPv4` / 起播 `325ms` / 速度 `6603 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `3.13 Mbps` / `IPv4` / 起播 `1120ms` / 速度 `1111 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.55 Mbps` / `IPv4` / 起播 `206ms` / 速度 `8968 KB/s` (`Free-TV-IPTV`)
- **Fox News International** — `1920x1080` / `3.92 Mbps` / `IPv4` / 起播 `470ms` / 速度 `1293 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `4.91 Mbps` / `IPv4` / 起播 `250ms` / 速度 `5611 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1920x1080` / `4.54 Mbps` / `IPv4` / 起播 `651ms` / 速度 `1093 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `6.79 Mbps` / `IPv4` / 起播 `330ms` / 速度 `685 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `4.11 Mbps` / `IPv4` / 起播 `443ms` / 速度 `2182 KB/s` (`iptv-org-index`)
- **France 24** — `1920x1080` / `5.27 Mbps` / `IPv4` / 起播 `209ms` / 速度 `2879 KB/s` (`iptv-org-index`)
- **Investigation Discovery (India)** — `1920x1080` / `1.34 Mbps` / `IPv4` / 起播 `1787ms` / 速度 `504 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.84 Mbps` / `IPv4` / 起播 `211ms` / 速度 `7434 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.81 Mbps` / `IPv4` / 起播 `275ms` / 速度 `4476 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.81 Mbps` / `IPv4` / 起播 `327ms` / 速度 `5796 KB/s` (`Free-TV-IPTV`)
- **National Geographic (United States)** — `1280x720` / `3.32 Mbps` / `IPv4` / 起播 `302ms` / 速度 `1017 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `2.93 Mbps` / `IPv4` / 起播 `316ms` / 速度 `1651 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `2.44 Mbps` / `IPv4` / 起播 `366ms` / 速度 `8304 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `150ms` / 速度 `9060 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `1.16 Mbps` / `IPv4` / 起播 `235ms` / 速度 `8564 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `1.61 Mbps` / `IPv4` / 起播 `183ms` / 速度 `8834 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `2.21 Mbps` / `IPv4` / 起播 `124ms` / 速度 `9007 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.57 Mbps` / `IPv4` / 起播 `188ms` / 速度 `6350 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `185ms` / 速度 `8121 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.34 Mbps` / `IPv4` / 起播 `359ms` / 速度 `2746 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `5.22 Mbps` / `IPv4` / 起播 `485ms` / 速度 `1778 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `381ms` / 速度 `3087 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `3.56 Mbps` / `IPv4` / 起播 `890ms` / 速度 `849 KB/s` (`Free-TV-IPTV`)

### 日本频道 (7)
- **Animax Asia India** — `1920x1080` / `4.77 Mbps` / `IPv4` / 起播 `489ms` / 速度 `1380 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.42 Mbps` / `IPv4` / 起播 `1632ms` / 速度 `1472 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.53 Mbps` / `IPv4` / 起播 `777ms` / 速度 `1496 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1280x720` / `1.41 Mbps` / `IPv4` / 起播 `631ms` / 速度 `3278 KB/s` (`Free-TV-IPTV`)
- **Sakuranbo TV** — `1440x1080` / `17.27 Mbps` / `IPv4` / 起播 `1063ms` / 速度 `3961 KB/s` (`iptv-org-jp`)
- **TV-U Yamagata** — `1440x1080` / `16.50 Mbps` / `IPv4` / 起播 `1001ms` / 速度 `1604 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.91 Mbps` / `IPv4` / 起播 `1256ms` / 速度 `655 KB/s` (`iptv-org-jp`)

### 韩国频道 (17)
- **ABN** — `1280x720` / `1.19 Mbps` / `IPv4` / 起播 `3926ms` / 速度 `914 KB/s` (`iptv-org-kr`)
- **Arirang TV** — `1920x1080` / `3.74 Mbps` / `IPv4` / 起播 `686ms` / 速度 `725 KB/s` (`iptv-org-index`)
- **Arirang TV Korea** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `2239ms` / 速度 `476 KB/s` (`iptv-org-kr`)
- **Arirang TV UN** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `2019ms` / 速度 `508 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.55 Mbps` / `IPv4` / 起播 `1526ms` / 速度 `507 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.43 Mbps` / `IPv4` / 起播 `353ms` / 速度 `2122 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.92 Mbps` / `IPv4` / 起播 `331ms` / 速度 `2049 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `10.05 Mbps` / `IPv4` / 起播 `1465ms` / 速度 `2017 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `9.89 Mbps` / `IPv4` / 起播 `1384ms` / 速度 `1926 KB/s` (`iptv-org-index`)
- **Gugbang TV** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `2156ms` / 速度 `281 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.21 Mbps` / `IPv4` / 起播 `1246ms` / 速度 `1820 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `4.16 Mbps` / `IPv4` / 起播 `1611ms` / 速度 `283 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.22 Mbps` / `IPv4` / 起播 `1807ms` / 速度 `508 KB/s` (`iptv-org-kr`)
- **OUN** — `1920x1080` / `2.22 Mbps` / `IPv4` / 起播 `4155ms` / 速度 `680 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.69 Mbps` / `IPv4` / 起播 `697ms` / 速度 `1788 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `4.23 Mbps` / `IPv4` / 起播 `2713ms` / 速度 `539 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `1.40 Mbps` / `IPv4` / 起播 `2744ms` / 速度 `537 KB/s` (`iptv-org-kr`)
