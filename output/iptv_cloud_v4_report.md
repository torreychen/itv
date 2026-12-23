# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-23 13:29:57`
- **耗时**: `137.4s`
- **真播 + 清晰度通过率**: `475 / 1712` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 27 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (27 个) |
| 全国卫视 | 36 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (36 个) |
| 河北地方 | 5 | 河北4K、河北农民、邯郸科技教育、邢台生活、邢台综合 |
| 港台频道 | 22 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (22 个) |
| HBO频道 | 10 | HBO Asia、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO (Czech Republic)、HBO Comedy 等 (10 个) |
| BBC频道 | 20 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth Middle East、BBC Earth US 等 (20 个) |
| 欧美新闻财经 | 66 | ABC News、ABC News (Australia)、ABC News (India)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN 等 (66 个) |
| 日本频道 | 7 | Animax Asia India、NHK World Premium、NHK World-Japan、Sakuranbo TV、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 17 | ABN、Arirang TV、Arirang World、EBS Cinema、EBS Musika、EbS、EbS+、Gugak TV 等 (17 个) |

## 淘汰原因统计

- `URLError`: 503 条
- `HTTP 404`: 116 条
- `HTTP 403`: 105 条
- `TimeoutError`: 98 条
- `slow speed N`: 71 条
- `HTML page`: 59 条
- `HTTP 429`: 54 条
- `SD N`: 48 条
- `HTTP 500`: 41 条
- `slow startup N`: 35 条
- `low bitrate N`: 17 条
- `stale stream (2026-12-23)`: 11 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 40 |
| 备用源 · 移动IPv6 | 3 |
| 备用源 · 国内公网(vbskycn) | 9 |
| 备用源 · 国内公网(suxuang) | 9 |
| 备用源 · 国内公网(ChinaIPTV) | 2 |
| 备用源 · 国内公网(Guovin) | 49 |
| 备用源 · 海外官方(Free-TV) | 11 |
| 备用源 · 海外(iptv-org) | 7 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (27)
- **CCTV1** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `428ms` / 速度 `1534 KB/s` (`Guovin-iptv-api`)
- **CCTV2** — `1920x1080` / `3.20 Mbps` / `IPv4` / 起播 `418ms` / 速度 `1440 KB/s` (`Guovin-iptv-api`)
- **CCTV3** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `422ms` / 速度 `1492 KB/s` (`best-fan-all`)
- **CCTV4** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `182ms` / 速度 `4668 KB/s` (`iptv-org-index`)
- **CCTV4K** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `423ms` / 速度 `1499 KB/s` (`best-fan-all`)
- **CCTV5** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `354ms` / 速度 `1533 KB/s` (`Guovin-iptv-api`)
- **CCTV5+** — `1280x720` / `3.00 Mbps` / `IPv4` / 起播 `700ms` / 速度 `1447 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `2.54 Mbps` / `IPv4` / 起播 `567ms` / 速度 `1505 KB/s` (`Guovin-iptv-api`)
- **CCTV7** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `425ms` / 速度 `1555 KB/s` (`Guovin-iptv-api`)
- **CCTV8** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `554ms` / 速度 `1514 KB/s` (`Guovin-iptv-api`)
- **CCTV8K** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `418ms` / 速度 `1478 KB/s` (`iptv-org-index`)
- **CCTV9** — `1920x1080` / `3.65 Mbps` / `IPv4` / 起播 `415ms` / 速度 `1210 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `10.61 Mbps` / `IPv4` / 起播 `1717ms` / 速度 `397 KB/s` (`best-fan-all`)
- **CCTV11** — `1920x1080` / `8.23 Mbps` / `IPv4` / 起播 `1026ms` / 速度 `351 KB/s` (`best-fan-all`)
- **CCTV12** — `1920x1080` / `3.33 Mbps` / `IPv4` / 起播 `354ms` / 速度 `1546 KB/s` (`Guovin-iptv-api`)
- **CCTV13** — `1920x1080` / `3.21 Mbps` / `IPv4` / 起播 `422ms` / 速度 `1314 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `3.18 Mbps` / `IPv4` / 起播 `420ms` / 速度 `1493 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `422ms` / 速度 `1491 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `379ms` / 速度 `488 KB/s` (`Guovin-iptv-api`)
- **CCTV17** — `1920x1080` / `3.17 Mbps` / `IPv4` / 起播 `420ms` / 速度 `1480 KB/s` (`best-fan-all`)
- **CGTN** — `1920x1080` / `5.60 Mbps` / `IPv4` / 起播 `614ms` / 速度 `1312 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `795ms` / 速度 `1645 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.24 Mbps` / `IPv4` / 起播 `1012ms` / 速度 `1862 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `856ms` / 速度 `1552 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `786ms` / 速度 `2505 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `3.87 Mbps` / `IPv4` / 起播 `973ms` / 速度 `2001 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.14 Mbps` / `IPv4` / 起播 `647ms` / 速度 `1512 KB/s` (`iptv-org-index`)

### 全国卫视 (36)
- **北京卫视** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `292ms` / 速度 `2001 KB/s` (`Guovin-iptv-api`)
- **湖南卫视** — `1920x1080` / `3.12 Mbps` / `IPv4` / 起播 `420ms` / 速度 `1513 KB/s` (`Guovin-iptv-api`)
- **浙江卫视** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `415ms` / 速度 `1884 KB/s` (`Guovin-iptv-api`)
- **江苏卫视** — `1920x1080` / `8.53 Mbps` / `IPv4` / 起播 `945ms` / 速度 `463 KB/s` (`best-fan-all`)
- **东方卫视** — `1920x1080` / `8.01 Mbps` / `IPv4` / 起播 `1092ms` / 速度 `457 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `421ms` / 速度 `1448 KB/s` (`Guovin-iptv-api`)
- **广东卫视** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `355ms` / 速度 `1495 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `3.13 Mbps` / `IPv4` / 起播 `360ms` / 速度 `1534 KB/s` (`Guovin-iptv-api`)
- **河北卫视** — `3840x2160` / `7.43 Mbps` / `IPv4` / 起播 `1654ms` / 速度 `662 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `484ms` / 速度 `2004 KB/s` (`Guovin-iptv-api`)
- **安徽卫视** — `1920x1080` / `8.30 Mbps` / `IPv4` / 起播 `962ms` / 速度 `472 KB/s` (`best-fan-all`)
- **湖北卫视** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `418ms` / 速度 `1505 KB/s` (`Guovin-iptv-api`)
- **黑龙江卫视** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `344ms` / 速度 `2010 KB/s` (`Guovin-iptv-api`)
- **辽宁卫视** — `1920x1080` / `3.42 Mbps` / `IPv4` / 起播 `421ms` / 速度 `1420 KB/s` (`best-fan-all`)
- **四川卫视** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `428ms` / 速度 `1489 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `3.68 Mbps` / `IPv4` / 起播 `344ms` / 速度 `2004 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — `1920x1080` / `8.17 Mbps` / `IPv4` / 起播 `988ms` / 速度 `453 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `430ms` / 速度 `1315 KB/s` (`Guovin-iptv-api`)
- **东南卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `421ms` / 速度 `1451 KB/s` (`Guovin-iptv-api`)
- **云南卫视** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `347ms` / 速度 `1984 KB/s` (`Guovin-iptv-api`)
- **贵州卫视** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `499ms` / 速度 `1972 KB/s` (`Guovin-iptv-api`)
- **广西卫视** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `343ms` / 速度 `1987 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `3.07 Mbps` / `IPv4` / 起播 `344ms` / 速度 `2017 KB/s` (`Guovin-iptv-api`)
- **陕西卫视** — `1920x1080` / `3.75 Mbps` / `IPv4` / 起播 `425ms` / 速度 `1496 KB/s` (`Guovin-iptv-api`)
- **吉林卫视** — `1920x1080` / `3.25 Mbps` / `IPv4` / 起播 `422ms` / 速度 `1502 KB/s` (`Guovin-iptv-api`)
- **内蒙古卫视** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `486ms` / 速度 `2034 KB/s` (`Guovin-iptv-api`)
- **宁夏卫视** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `494ms` / 速度 `1987 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `347ms` / 速度 `1997 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `357ms` / 速度 `1462 KB/s` (`Guovin-iptv-api`)
- **新疆卫视** — `1920x1080` / `2.98 Mbps` / `IPv4` / 起播 `281ms` / 速度 `2026 KB/s` (`best-fan-all`)
- **西藏卫视** — `1920x1080` / `3.15 Mbps` / `IPv4` / 起播 `346ms` / 速度 `1981 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `1160ms` / 速度 `558 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `344ms` / 速度 `2020 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `423ms` / 速度 `1496 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `362ms` / 速度 `1543 KB/s` (`Guovin-iptv-api`)
- **延边卫视** — `1920x1080` / `1.88 Mbps` / `IPv4` / 起播 `3546ms` / 速度 `2121 KB/s` (`best-fan-all`)

### 河北地方 (5)
- **河北4K** — `3840x2160` / `7.62 Mbps` / `IPv4` / 起播 `2131ms` / 速度 `658 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.33 Mbps` / `IPv4` / 起播 `3266ms` / 速度 `471 KB/s` (`vbskycn-ipv4`)
- **邯郸科技教育** — `1920x1080` / `1.56 Mbps` / `IPv4` / 起播 `3033ms` / 速度 `435 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `1.05 Mbps` / `IPv4` / 起播 `2977ms` / 速度 `676 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.70 Mbps` / `IPv4` / 起播 `1368ms` / 速度 `349 KB/s` (`suxuang-ipv4`)

### 港台频道 (22)
- **TVB翡翠台** — `3840x2160` / `16.57 Mbps` / `IPv4` / 起播 `500ms` / 速度 `2787 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `2.55 Mbps` / `IPv4` / 起播 `473ms` / 速度 `2985 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `534ms` / 速度 `6400 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `180ms` / 速度 `7433 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `298ms` / 速度 `3447 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `3.77 Mbps` / `IPv4` / 起播 `329ms` / 速度 `6425 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.79 Mbps` / `IPv4` / 起播 `634ms` / 速度 `2784 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `277ms` / 速度 `5344 KB/s` (`suxuang-ipv4`)
- **凤凰香港** — `720P` / `IPv4` / 起播 `440ms` / 速度 `457 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.29 Mbps` / `IPv4` / 起播 `588ms` / 速度 `2720 KB/s` (`suxuang-ipv6`)
- **港台电视32** — `1920x1080` / `5.95 Mbps` / `IPv4` / 起播 `312ms` / 速度 `1695 KB/s` (`suxuang-ipv4`)
- **TVBS亚洲** — `1920x1080` / `2.79 Mbps` / `IPv4` / 起播 `216ms` / 速度 `2930 KB/s` (`ChinaIPTV`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `827ms` / 速度 `301 KB/s` (`suxuang-ipv6`)
- **东森超视** — `1920x1080` / `1.21 Mbps` / `IPv4` / 起播 `155ms` / 速度 `527 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `780ms` / 速度 `321 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.19 Mbps` / `IPv4` / 起播 `152ms` / 速度 `2888 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.18 Mbps` / `IPv4` / 起播 `153ms` / 速度 `647 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.15 Mbps` / `IPv4` / 起播 `1428ms` / 速度 `319 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.79 Mbps` / `IPv4` / 起播 `257ms` / 速度 `6357 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.81 Mbps` / `IPv4` / 起播 `480ms` / 速度 `2472 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.65 Mbps` / `IPv4` / 起播 `481ms` / 速度 `2523 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `498ms` / 速度 `2359 KB/s` (`suxuang-ipv4`)

### HBO频道 (10)
- **HBO Asia** — `720P` / `IPv4` / 起播 `636ms` / 速度 `253 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `954ms` / 速度 `453 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.18 Mbps` / `IPv4` / 起播 `1002ms` / 速度 `634 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.63 Mbps` / `IPv4` / 起播 `832ms` / 速度 `734 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `923ms` / 速度 `480 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.11 Mbps` / `IPv4` / 起播 `1016ms` / 速度 `607 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `931ms` / 速度 `476 KB/s` (`iptv-org-index`)
- **HBO Comedy** — `1920x1080` / `5.30 Mbps` / `IPv4` / 起播 `1124ms` / 速度 `552 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.73 Mbps` / `IPv4` / 起播 `1509ms` / 速度 `1021 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `2.70 Mbps` / `IPv4` / 起播 `553ms` / 速度 `1246 KB/s` (`iptv-org-index`)

### BBC频道 (20)
- **BBC America** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `520ms` / 速度 `1206 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `597ms` / 速度 `1664 KB/s` (`iptv-org-index`)
- **BBC Drama US** — `1920x1080` / `4.48 Mbps` / `IPv4` / 起播 `139ms` / 速度 `8462 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.40 Mbps` / `IPv4` / 起播 `360ms` / 速度 `8720 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `898ms` / 速度 `491 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `895ms` / 速度 `489 KB/s` (`iptv-org-index`)
- **BBC Earth Middle East** — `1920x1080` / `7.31 Mbps` / `IPv4` / 起播 `1134ms` / 速度 `549 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `351ms` / 速度 `2582 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.17 Mbps` / `IPv4` / 起播 `903ms` / 速度 `487 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `100ms` / 速度 `7822 KB/s` (`iptv-org-index`)
- **BBC Four** — `1280x720` / `5.45 Mbps` / `IPv4` / 起播 `2386ms` / 速度 `565 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.40 Mbps` / `IPv4` / 起播 `428ms` / 速度 `3133 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.31 Mbps` / `IPv4` / 起播 `254ms` / 速度 `6556 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.15 Mbps` / `IPv4` / 起播 `356ms` / 速度 `4965 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `1288ms` / 速度 `491 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `6.20 Mbps` / `IPv4` / 起播 `522ms` / 速度 `1197 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.31 Mbps` / `IPv4` / 起播 `1758ms` / 速度 `650 KB/s` (`iptv-org-index`)
- **BBC One** — `1280x720` / `7.25 Mbps` / `IPv4` / 起播 `2095ms` / 速度 `661 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.51 Mbps` / `IPv4` / 起播 `1058ms` / 速度 `2936 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.25 Mbps` / `IPv4` / 起播 `1610ms` / 速度 `653 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (66)
- **ABC News** — `1280x720` / `2.87 Mbps` / `IPv4` / 起播 `2517ms` / 速度 `621 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `1.50 Mbps` / `IPv4` / 起播 `621ms` / 速度 `4978 KB/s` (`iptv-org-index`)
- **ABC News (India)** — `1280x720` / `0.88 Mbps` / `IPv4` / 起播 `1377ms` / 速度 `1588 KB/s` (`iptv-org-index`)
- **ABC News Live** — `720P` / `2.74 Mbps` / `IPv4` / 起播 `331ms` / 速度 `8817 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `4.94 Mbps` / `IPv4` / 起播 `1381ms` / 速度 `2182 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.20 Mbps` / `IPv4` / 起播 `295ms` / 速度 `4861 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.33 Mbps` / `IPv4` / 起播 `355ms` / 速度 `4916 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.62 Mbps` / `IPv4` / 起播 `1061ms` / 速度 `4643 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `0.81 Mbps` / `IPv4` / 起播 `200ms` / 速度 `7579 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `0.98 Mbps` / `IPv4` / 起播 `631ms` / 速度 `1623 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `1.01 Mbps` / `IPv4` / 起播 `2610ms` / 速度 `763 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `2.79 Mbps` / `IPv4` / 起播 `344ms` / 速度 `4852 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `551ms` / 速度 `4805 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1280x720` / `1.38 Mbps` / `IPv4` / 起播 `296ms` / 速度 `7927 KB/s` (`Free-TV-IPTV`)
- **Bloomberg TV +** — `3840x2160` / `10.44 Mbps` / `IPv4` / 起播 `516ms` / 速度 `5161 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.30 Mbps` / `IPv4` / 起播 `442ms` / 速度 `4836 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `3.09 Mbps` / `IPv4` / 起播 `403ms` / 速度 `5150 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `3.47 Mbps` / `IPv4` / 起播 `328ms` / 速度 `4321 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.52 Mbps` / `IPv4` / 起播 `917ms` / 速度 `6254 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `4.51 Mbps` / `IPv4` / 起播 `273ms` / 速度 `5372 KB/s` (`suxuang-ipv6`)
- **CNBC Europe** — `1920x1080` / `3.82 Mbps` / `IPv4` / 起播 `181ms` / 速度 `4425 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `263ms` / 速度 `6603 KB/s` (`iptv-org-index`)
- **CNBC-e** — `1920x1080` / `2.16 Mbps` / `IPv4` / 起播 `3089ms` / 速度 `586 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `524ms` / 速度 `1795 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.63 Mbps` / `IPv4` / 起播 `1017ms` / 速度 `4800 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.03 Mbps` / `IPv4` / 起播 `1015ms` / 速度 `5305 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `164ms` / 速度 `4446 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `4.79 Mbps` / `IPv4` / 起播 `181ms` / 速度 `6487 KB/s` (`Free-TV-IPTV`)
- **DW English** — `1920x1080` / `5.43 Mbps` / `IPv4` / 起播 `459ms` / 速度 `4907 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `5.38 Mbps` / `IPv4` / 起播 `1223ms` / 速度 `1480 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (France)** — `1280x720` / `3.88 Mbps` / `IPv4` / 起播 `1132ms` / 速度 `540 KB/s` (`iptv-org-index`)
- **Discovery Channel (India)** — `1920x1080` / `1.48 Mbps` / `IPv4` / 起播 `1767ms` / 速度 `377 KB/s` (`iptv-org-index`)
- **Discovery Channel (Norway)** — `1280x720` / `4.32 Mbps` / `IPv4` / 起播 `1116ms` / 速度 `558 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.92 Mbps` / `IPv4` / 起播 `1244ms` / 速度 `497 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `5.48 Mbps` / `IPv4` / 起播 `526ms` / 速度 `1224 KB/s` (`iptv-org-index`)
- **Discovery Channel Southeast Asia** — `720P` / `IPv4` / 起播 `654ms` / 速度 `257 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `7.37 Mbps` / `IPv4` / 起播 `519ms` / 速度 `1222 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `2.23 Mbps` / `IPv4` / 起播 `1839ms` / 速度 `338 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.50 Mbps` / `IPv4` / 起播 `1722ms` / 速度 `708 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `1498ms` / 速度 `488 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.40 Mbps` / `IPv4` / 起播 `452ms` / 速度 `8988 KB/s` (`Free-TV-IPTV`)
- **Fox News International** — `1920x1080` / `4.65 Mbps` / `IPv4` / 起播 `777ms` / 速度 `816 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `455ms` / 速度 `1882 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1920x1080` / `4.23 Mbps` / `IPv4` / 起播 `1319ms` / 速度 `481 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `7.99 Mbps` / `IPv4` / 起播 `523ms` / 速度 `972 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `4.62 Mbps` / `IPv4` / 起播 `1051ms` / 速度 `1848 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.19 Mbps` / `IPv4` / 起播 `259ms` / 速度 `2177 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `5.08 Mbps` / `IPv4` / 起播 `388ms` / 速度 `2667 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.42 Mbps` / `IPv4` / 起播 `241ms` / 速度 `2273 KB/s` (`iptv-org-index`)
- **Investigation Discovery Europe** — `1280x720` / `3.43 Mbps` / `IPv4` / 起播 `1114ms` / 速度 `565 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.47 Mbps` / `IPv4` / 起播 `611ms` / 速度 `4999 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `5.35 Mbps` / `IPv4` / 起播 `274ms` / 速度 `5545 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `5.35 Mbps` / `IPv4` / 起播 `292ms` / 速度 `7114 KB/s` (`Free-TV-IPTV`)
- **National Geographic (Sweden)** — `1920x1080` / `2.09 Mbps` / `IPv4` / 起播 `1125ms` / 速度 `561 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `3.33 Mbps` / `IPv4` / 起播 `516ms` / 速度 `1216 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `262ms` / 速度 `8024 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `806ms` / 速度 `2022 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `1.76 Mbps` / `IPv4` / 起播 `162ms` / 速度 `8443 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `3.00 Mbps` / `IPv4` / 起播 `186ms` / 速度 `8223 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `2.91 Mbps` / `IPv4` / 起播 `222ms` / 速度 `6742 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `332ms` / 速度 `3430 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.57 Mbps` / `IPv4` / 起播 `514ms` / 速度 `8275 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.53 Mbps` / `IPv4` / 起播 `340ms` / 速度 `3321 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.65 Mbps` / `IPv4` / 起播 `1483ms` / 速度 `1908 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.23 Mbps` / `IPv4` / 起播 `168ms` / 速度 `3860 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `3.44 Mbps` / `IPv4` / 起播 `1179ms` / 速度 `466 KB/s` (`Free-TV-IPTV`)

### 日本频道 (7)
- **Animax Asia India** — `1920x1080` / `4.67 Mbps` / `IPv4` / 起播 `931ms` / 速度 `681 KB/s` (`iptv-org-index`)
- **NHK World Premium** — `1280x720` / `1.63 Mbps` / `IPv4` / 起播 `456ms` / 速度 `5486 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `2952ms` / 速度 `414 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `17.29 Mbps` / `IPv4` / 起播 `1247ms` / 速度 `5142 KB/s` (`iptv-org-jp`)
- **TV-U Yamagata** — `1440x1080` / `16.45 Mbps` / `IPv4` / 起播 `1063ms` / 速度 `1761 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.35 Mbps` / `IPv4` / 起播 `1103ms` / 速度 `834 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `16.47 Mbps` / `IPv4` / 起播 `1174ms` / 速度 `1581 KB/s` (`iptv-org-jp`)

### 韩国频道 (17)
- **ABN** — `1280x720` / `1.23 Mbps` / `IPv4` / 起播 `2242ms` / 速度 `734 KB/s` (`iptv-org-kr`)
- **Arirang TV** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `1293ms` / 速度 `697 KB/s` (`suxuang-ipv6`)
- **Arirang World** — `1280x720` / `2.57 Mbps` / `IPv4` / 起播 `1570ms` / 速度 `713 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.43 Mbps` / `IPv4` / 起播 `1025ms` / 速度 `1439 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.70 Mbps` / `IPv4` / 起播 `1047ms` / 速度 `1740 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `10.19 Mbps` / `IPv4` / 起播 `1452ms` / 速度 `1674 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `10.01 Mbps` / `IPv4` / 起播 `975ms` / 速度 `1958 KB/s` (`iptv-org-index`)
- **Gugak TV** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `3869ms` / 速度 `945 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `2.72 Mbps` / `IPv4` / 起播 `2028ms` / 速度 `694 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `4.32 Mbps` / `IPv4` / 起播 `1418ms` / 速度 `341 KB/s` (`iptv-org-kr`)
- **KTV (South Korea)** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `2721ms` / 速度 `561 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.10 Mbps` / `IPv4` / 起播 `1355ms` / 速度 `499 KB/s` (`iptv-org-kr`)
- **OUN** — `1920x1080` / `2.25 Mbps` / `IPv4` / 起播 `2939ms` / 速度 `834 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.69 Mbps` / `IPv4` / 起播 `475ms` / 速度 `2183 KB/s` (`iptv-org-kr`)
- **TBS TV** — `1920x1080` / `3.76 Mbps` / `IPv4` / 起播 `2658ms` / 速度 `725 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `2.67 Mbps` / `IPv4` / 起播 `2353ms` / 速度 `533 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.54 Mbps` / `IPv4` / 起播 `2474ms` / 速度 `281 KB/s` (`iptv-org-kr`)
