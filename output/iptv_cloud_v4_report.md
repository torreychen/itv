# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-22 13:48:05`
- **耗时**: `150.0s`
- **真播 + 清晰度通过率**: `525 / 1818` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 30 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (30 个) |
| 全国卫视 | 36 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (36 个) |
| 河北地方 | 6 | 河北4K、河北农民、邯郸新闻、邯郸科技教育、邯郸公共频道、邢台生活 |
| 港台频道 | 22 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (22 个) |
| HBO频道 | 9 | HBO Family Latin America、HBO 2、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3、HBO 3 (Poland)、HBO、HBO Comedy 等 (9 个) |
| BBC频道 | 18 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth US、BBC First Turkiye 等 (18 个) |
| 欧美新闻财经 | 58 | ABC News、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg Asia、Bloomberg HT 等 (58 个) |
| 日本频道 | 8 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、Sakuranbo TV、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 15 | Arirang TV、Arirang UN、Arirang World、EBS Cinema、EBS Musika、EbS、EbS+、Gugbang TV 等 (15 个) |

## 淘汰原因统计

- `URLError`: 493 条
- `HTTP 404`: 123 条
- `HTTP 403`: 116 条
- `slow startup N`: 80 条
- `slow speed N`: 80 条
- `TimeoutError`: 79 条
- `SD N`: 65 条
- `HTML page`: 63 条
- `HTTP 429`: 43 条
- `HTTP 500`: 41 条
- `low bitrate N`: 22 条
- `HTTP 502`: 10 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 46 |
| 备用源 · 移动IPv6 | 2 |
| 备用源 · 国内公网(vbskycn) | 11 |
| 备用源 · 国内公网(suxuang) | 8 |
| 备用源 · 国内公网(ChinaIPTV) | 4 |
| 备用源 · 国内公网(Guovin) | 48 |
| 备用源 · 海外官方(Free-TV) | 14 |
| 备用源 · 海外(iptv-org) | 14 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (30)
- **CCTV1** — `1920x1080` / `9.93 Mbps` / `IPv4` / 起播 `1312ms` / 速度 `348 KB/s` (`best-fan-all`)
- **CCTV2** — `1280x720` / `0.76 Mbps` / `IPv4` / 起播 `261ms` / 速度 `2633 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `3.70 Mbps` / `IPv4` / 起播 `271ms` / 速度 `2581 KB/s` (`Guovin-iptv-api`)
- **CCTV4** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `260ms` / 速度 `2689 KB/s` (`Guovin-iptv-api`)
- **CCTV4K** — `1920x1080` / `3.57 Mbps` / `IPv4` / 起播 `261ms` / 速度 `2731 KB/s` (`best-fan-all`)
- **CCTV5** — `1920x1080` / `8.20 Mbps` / `IPv4` / 起播 `1432ms` / 速度 `412 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `4046ms` / 速度 `431 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `2.61 Mbps` / `IPv4` / 起播 `337ms` / 速度 `2624 KB/s` (`Guovin-iptv-api`)
- **CCTV7** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `271ms` / 速度 `2804 KB/s` (`Guovin-iptv-api`)
- **CCTV8** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `346ms` / 速度 `2609 KB/s` (`Guovin-iptv-api`)
- **CCTV8K** — `1920x1080` / `4.22 Mbps` / `IPv4` / 起播 `261ms` / 速度 `2748 KB/s` (`iptv-org-index`)
- **CCTV9** — `1920x1080` / `3.15 Mbps` / `IPv4` / 起播 `265ms` / 速度 `2655 KB/s` (`best-fan-all`)
- **CCTV10** — `1920x1080` / `3.37 Mbps` / `IPv4` / 起播 `268ms` / 速度 `2867 KB/s` (`Guovin-iptv-api`)
- **CCTV11** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `264ms` / 速度 `2709 KB/s` (`Guovin-iptv-api`)
- **CCTV12** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `270ms` / 速度 `2546 KB/s` (`best-fan-all`)
- **CCTV13** — `1920x1080` / `3.27 Mbps` / `IPv4` / 起播 `261ms` / 速度 `2647 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `3.25 Mbps` / `IPv4` / 起播 `261ms` / 速度 `2689 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `3.57 Mbps` / `IPv4` / 起播 `267ms` / 速度 `2549 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `298ms` / 速度 `491 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `265ms` / 速度 `2672 KB/s` (`best-fan-all`)
- **CCTV央视台球** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1357ms` / 速度 `245 KB/s` (`suxuang-ipv6`)
- **CCTV第一剧场** — `1920x1080` / `8.65 Mbps` / `IPv4` / 起播 `1582ms` / 速度 `305 KB/s` (`suxuang-ipv6`)
- **CCTV风云剧场** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1487ms` / 速度 `424 KB/s` (`suxuang-ipv6`)
- **CGTN** — `1920x1080` / `5.32 Mbps` / `IPv4` / 起播 `376ms` / 速度 `8147 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.26 Mbps` / `IPv4` / 起播 `386ms` / 速度 `6495 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.09 Mbps` / `IPv4` / 起播 `554ms` / 速度 `8765 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.50 Mbps` / `IPv4` / 起播 `978ms` / 速度 `3328 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `341ms` / 速度 `2771 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `3.98 Mbps` / `IPv4` / 起播 `1803ms` / 速度 `255 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `277ms` / 速度 `3527 KB/s` (`iptv-org-index`)

### 全国卫视 (36)
- **北京卫视** — `1920x1080` / `3.35 Mbps` / `IPv4` / 起播 `217ms` / 速度 `3421 KB/s` (`Guovin-iptv-api`)
- **湖南卫视** — `1920x1080` / `3.21 Mbps` / `IPv4` / 起播 `270ms` / 速度 `2621 KB/s` (`Guovin-iptv-api`)
- **浙江卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `264ms` / 速度 `2695 KB/s` (`best-fan-all`)
- **江苏卫视** — `3840x2160` / `6.28 Mbps` / `IPv4` / 起播 `3230ms` / 速度 `556 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `261ms` / 速度 `2680 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `262ms` / 速度 `2768 KB/s` (`best-fan-all`)
- **广东卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `266ms` / 速度 `2656 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `267ms` / 速度 `2721 KB/s` (`Guovin-iptv-api`)
- **河北卫视** — `3840x2160` / `7.60 Mbps` / `IPv4` / 起播 `3409ms` / 速度 `489 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `3.76 Mbps` / `IPv4` / 起播 `271ms` / 速度 `2773 KB/s` (`Guovin-iptv-api`)
- **安徽卫视** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `269ms` / 速度 `2711 KB/s` (`best-fan-all`)
- **湖北卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `266ms` / 速度 `2652 KB/s` (`best-fan-all`)
- **黑龙江卫视** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `308ms` / 速度 `2767 KB/s` (`Guovin-iptv-api`)
- **辽宁卫视** — `1920x1080` / `3.47 Mbps` / `IPv4` / 起播 `264ms` / 速度 `2678 KB/s` (`Guovin-iptv-api`)
- **四川卫视** — `1920x1080` / `3.19 Mbps` / `IPv4` / 起播 `274ms` / 速度 `2299 KB/s` (`Guovin-iptv-api`)
- **河南卫视** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `217ms` / 速度 `3343 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `268ms` / 速度 `2725 KB/s` (`Guovin-iptv-api`)
- **重庆卫视** — `1920x1080` / `13.99 Mbps` / `IPv4` / 起播 `1302ms` / 速度 `348 KB/s` (`best-fan-all`)
- **东南卫视** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `289ms` / 速度 `3426 KB/s` (`Guovin-iptv-api`)
- **云南卫视** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `341ms` / 速度 `2704 KB/s` (`Guovin-iptv-api`)
- **贵州卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1305ms` / 速度 `430 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `217ms` / 速度 `3404 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `218ms` / 速度 `3504 KB/s` (`Guovin-iptv-api`)
- **陕西卫视** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `261ms` / 速度 `2702 KB/s` (`Guovin-iptv-api`)
- **吉林卫视** — `1920x1080` / `13.01 Mbps` / `IPv4` / 起播 `1302ms` / 速度 `401 KB/s` (`vbskycn-ipv4`)
- **内蒙古卫视** — `1920x1080` / `3.17 Mbps` / `IPv4` / 起播 `217ms` / 速度 `3458 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `226ms` / 速度 `3443 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `3.17 Mbps` / `IPv4` / 起播 `263ms` / 速度 `2722 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `313ms` / 速度 `2677 KB/s` (`Guovin-iptv-api`)
- **新疆卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `281ms` / 速度 `2619 KB/s` (`best-fan-all`)
- **西藏卫视** — `1920x1080` / `7.97 Mbps` / `IPv4` / 起播 `1331ms` / 速度 `333 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `4195ms` / 速度 `431 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `8.87 Mbps` / `IPv4` / 起播 `1295ms` / 速度 `422 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `4.09 Mbps` / `IPv4` / 起播 `270ms` / 速度 `2631 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `263ms` / 速度 `2785 KB/s` (`Guovin-iptv-api`)
- **延边卫视** — `1920x1080` / `1.87 Mbps` / `IPv4` / 起播 `4093ms` / 速度 `738 KB/s` (`best-fan-all`)

### 河北地方 (6)
- **河北4K** — `3840x2160` / `7.67 Mbps` / `IPv4` / 起播 `3058ms` / 速度 `512 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.32 Mbps` / `IPv4` / 起播 `2690ms` / 速度 `463 KB/s` (`vbskycn-ipv4`)
- **邯郸新闻** — `1920x1080` / `0.84 Mbps` / `IPv4` / 起播 `2467ms` / 速度 `504 KB/s` (`vbskycn-ipv4`)
- **邯郸科技教育** — `1920x1080` / `2.69 Mbps` / `IPv4` / 起播 `2622ms` / 速度 `465 KB/s` (`vbskycn-ipv4`)
- **邯郸公共频道** — `1920x1080` / `1.59 Mbps` / `IPv4` / 起播 `2511ms` / 速度 `486 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `1.04 Mbps` / `IPv4` / 起播 `2504ms` / 速度 `510 KB/s` (`vbskycn-ipv4`)

### 港台频道 (22)
- **TVB翡翠台** — `3840x2160` / `0.83 Mbps` / `IPv4` / 起播 `587ms` / 速度 `2602 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `2.67 Mbps` / `IPv4` / 起播 `457ms` / 速度 `2982 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `3.89 Mbps` / `IPv4` / 起播 `645ms` / 速度 `1940 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `4.17 Mbps` / `IPv4` / 起播 `353ms` / 速度 `5286 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.59 Mbps` / `IPv4` / 起播 `339ms` / 速度 `3432 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `4.29 Mbps` / `IPv4` / 起播 `454ms` / 速度 `5580 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.74 Mbps` / `IPv4` / 起播 `620ms` / 速度 `5614 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `411ms` / 速度 `3260 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.29 Mbps` / `IPv4` / 起播 `662ms` / 速度 `5090 KB/s` (`suxuang-ipv6`)
- **港台电视32** — `1920x1080` / `5.00 Mbps` / `IPv4` / 起播 `341ms` / 速度 `2694 KB/s` (`suxuang-ipv4`)
- **TVBS亚洲** — `1920x1080` / `2.73 Mbps` / `IPv4` / 起播 `306ms` / 速度 `1894 KB/s` (`Guovin-iptv-api`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `947ms` / 速度 `267 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `956ms` / 速度 `247 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.24 Mbps` / `IPv4` / 起播 `300ms` / 速度 `1946 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `942ms` / 速度 `267 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.20 Mbps` / `IPv4` / 起播 `564ms` / 速度 `633 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.20 Mbps` / `IPv4` / 起播 `305ms` / 速度 `1899 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.35 Mbps` / `IPv4` / 起播 `1649ms` / 速度 `320 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.74 Mbps` / `IPv4` / 起播 `391ms` / 速度 `2882 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.83 Mbps` / `IPv4` / 起播 `420ms` / 速度 `6200 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.71 Mbps` / `IPv4` / 起播 `674ms` / 速度 `3687 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `407ms` / 速度 `4552 KB/s` (`suxuang-ipv4`)

### HBO频道 (9)
- **HBO Family Latin America** — `1920x1080` / `2.70 Mbps` / `IPv4` / 起播 `453ms` / 速度 `1315 KB/s` (`iptv-org-index`)
- **HBO 2** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `547ms` / 速度 `1059 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.15 Mbps` / `IPv4` / 起播 `647ms` / 速度 `1271 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.44 Mbps` / `IPv4` / 起播 `440ms` / 速度 `1769 KB/s` (`iptv-org-index`)
- **HBO 3** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `540ms` / 速度 `1076 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.13 Mbps` / `IPv4` / 起播 `651ms` / 速度 `1268 KB/s` (`Free-TV-IPTV`)
- **HBO** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `545ms` / 速度 `1068 KB/s` (`iptv-org-index`)
- **HBO Comedy** — `1920x1080` / `5.36 Mbps` / `IPv4` / 起播 `764ms` / 速度 `1070 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.72 Mbps` / `IPv4` / 起播 `817ms` / 速度 `3386 KB/s` (`iptv-org-index`)

### BBC频道 (18)
- **BBC America** — `1920x1080` / `4.45 Mbps` / `IPv4` / 起播 `300ms` / 速度 `2804 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.33 Mbps` / `IPv4` / 起播 `295ms` / 速度 `7971 KB/s` (`iptv-org-index`)
- **BBC Drama US** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `638ms` / 速度 `9262 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.51 Mbps` / `IPv4` / 起播 `275ms` / 速度 `5698 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.26 Mbps` / `IPv4` / 起播 `527ms` / 速度 `1118 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `4.01 Mbps` / `IPv4` / 起播 `518ms` / 速度 `1167 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `3.83 Mbps` / `IPv4` / 起播 `228ms` / 速度 `4795 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `521ms` / 速度 `1133 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.69 Mbps` / `IPv4` / 起播 `361ms` / 速度 `2248 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.45 Mbps` / `IPv4` / 起播 `331ms` / 速度 `1480 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.29 Mbps` / `IPv4` / 起播 `312ms` / 速度 `5773 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.97 Mbps` / `IPv4` / 起播 `204ms` / 速度 `5415 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `753ms` / 速度 `1043 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `3.33 Mbps` / `IPv4` / 起播 `299ms` / 速度 `2772 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.36 Mbps` / `IPv4` / 起播 `1212ms` / 速度 `1195 KB/s` (`iptv-org-index`)
- **BBC One** — `1280x720` / `5.28 Mbps` / `IPv4` / 起播 `1617ms` / 速度 `1254 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.38 Mbps` / `IPv4` / 起播 `494ms` / 速度 `1828 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.52 Mbps` / `IPv4` / 起播 `1234ms` / 速度 `1198 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (58)
- **ABC News** — `1280x720` / `1.99 Mbps` / `IPv4` / 起播 `372ms` / 速度 `5257 KB/s` (`iptv-org-index`)
- **ABC News Live** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `343ms` / 速度 `2806 KB/s` (`suxuang-ipv6`)
- **ABC News Live 1** — `1920x1080` / `4.96 Mbps` / `IPv4` / 起播 `764ms` / 速度 `789 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.35 Mbps` / `IPv4` / 起播 `225ms` / 速度 `3173 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.33 Mbps` / `IPv4` / 起播 `358ms` / 速度 `4359 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.78 Mbps` / `IPv4` / 起播 `1176ms` / 速度 `2480 KB/s` (`iptv-org-index`)
- **Bloomberg Asia** — `1280x720` / `1.29 Mbps` / `IPv4` / 起播 `366ms` / 速度 `6793 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `0.87 Mbps` / `IPv4` / 起播 `2303ms` / 速度 `1391 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `2.65 Mbps` / `IPv4` / 起播 `165ms` / 速度 `6740 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `4.92 Mbps` / `IPv4` / 起播 `309ms` / 速度 `4707 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1920x1080` / `1.90 Mbps` / `IPv4` / 起播 `298ms` / 速度 `2161 KB/s` (`iptv-org-index`)
- **Bloomberg TV +** — `3840x2160` / `10.30 Mbps` / `IPv4` / 起播 `232ms` / 速度 `5819 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `0.97 Mbps` / `IPv4` / 起播 `342ms` / 速度 `5338 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `1.84 Mbps` / `IPv4` / 起播 `181ms` / 速度 `7810 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `5.30 Mbps` / `IPv4` / 起播 `1105ms` / 速度 `1825 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.51 Mbps` / `IPv4` / 起播 `321ms` / 速度 `5655 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `4.85 Mbps` / `IPv4` / 起播 `368ms` / 速度 `9332 KB/s` (`suxuang-ipv6`)
- **CNBC Europe** — `1920x1080` / `4.73 Mbps` / `IPv4` / 起播 `423ms` / 速度 `2788 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `4.35 Mbps` / `IPv4` / 起播 `258ms` / 速度 `8257 KB/s` (`iptv-org-index`)
- **CNBC-e** — `1920x1080` / `1.80 Mbps` / `IPv4` / 起播 `3151ms` / 速度 `914 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `337ms` / 速度 `2980 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.35 Mbps` / `IPv4` / 起播 `835ms` / 速度 `2507 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `3.97 Mbps` / `IPv4` / 起播 `778ms` / 速度 `2243 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `428ms` / 速度 `4841 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `7.53 Mbps` / `IPv4` / 起播 `994ms` / 速度 `2157 KB/s` (`iptv-org-index`)
- **DW English** — `1920x1080` / `5.14 Mbps` / `IPv4` / 起播 `312ms` / 速度 `5000 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `6.23 Mbps` / `IPv4` / 起播 `511ms` / 速度 `2306 KB/s` (`Free-TV-IPTV`)
- **Discovery Science** — `1920x1080` / `5.53 Mbps` / `IPv4` / 起播 `300ms` / 速度 `2826 KB/s` (`iptv-org-index`)
- **Discovery Turbo** — `1920x1080` / `6.02 Mbps` / `IPv4` / 起播 `195ms` / 速度 `5873 KB/s` (`iptv-org-index`)
- **Discovery World** — `1920x1080` / `2.73 Mbps` / `IPv4` / 起播 `491ms` / 速度 `494 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.42 Mbps` / `IPv4` / 起播 `1225ms` / 速度 `1259 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `3.43 Mbps` / `IPv4` / 起播 `744ms` / 速度 `857 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.51 Mbps` / `IPv4` / 起播 `128ms` / 速度 `5652 KB/s` (`Free-TV-IPTV`)
- **Fox Soul** — `1920x1080` / `5.00 Mbps` / `IPv4` / 起播 `289ms` / 速度 `4993 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1920x1080` / `4.60 Mbps` / `IPv4` / 起播 `647ms` / 速度 `1081 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `7.38 Mbps` / `IPv4` / 起播 `305ms` / 速度 `2049 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `1.06 Mbps` / `IPv4` / 起播 `377ms` / 速度 `4479 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.10 Mbps` / `IPv4` / 起播 `581ms` / 速度 `2235 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `5.23 Mbps` / `IPv4` / 起播 `288ms` / 速度 `4281 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `4.80 Mbps` / `IPv4` / 起播 `738ms` / 速度 `2196 KB/s` (`iptv-org-index`)
- **Investigation Discovery** — `1920x1080` / `3.83 Mbps` / `IPv4` / 起播 `549ms` / 速度 `1049 KB/s` (`iptv-org-index`)
- **Investigation Discovery Europe** — `1280x720` / `3.31 Mbps` / `IPv4` / 起播 `743ms` / 速度 `1064 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.47 Mbps` / `IPv4` / 起播 `269ms` / 速度 `4691 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.77 Mbps` / `IPv4` / 起播 `268ms` / 速度 `4329 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.87 Mbps` / `IPv4` / 起播 `240ms` / 速度 `4505 KB/s` (`Free-TV-IPTV`)
- **National Geographic** — `1920x1080` / `3.77 Mbps` / `IPv4` / 起播 `519ms` / 速度 `1109 KB/s` (`iptv-org-index`)
- **National Geographic Wild** — `1920x1080` / `3.75 Mbps` / `IPv4` / 起播 `528ms` / 速度 `835 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `3.03 Mbps` / `IPv4` / 起播 `325ms` / 速度 `7678 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `237ms` / 速度 `9394 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `3.39 Mbps` / `IPv4` / 起播 `105ms` / 速度 `9713 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `3.89 Mbps` / `IPv4` / 起播 `282ms` / 速度 `7189 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `2.54 Mbps` / `IPv4` / 起播 `217ms` / 速度 `7405 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.37 Mbps` / `IPv4` / 起播 `222ms` / 速度 `3235 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `312ms` / 速度 `7597 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.10 Mbps` / `IPv4` / 起播 `350ms` / 速度 `3247 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.76 Mbps` / `IPv4` / 起播 `643ms` / 速度 `2841 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `451ms` / 速度 `2723 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `3.39 Mbps` / `IPv4` / 起播 `403ms` / 速度 `4952 KB/s` (`Free-TV-IPTV`)

### 日本频道 (8)
- **Animax Asia India** — `1920x1080` / `4.56 Mbps` / `IPv4` / 起播 `497ms` / 速度 `1571 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.49 Mbps` / `IPv4` / 起播 `1692ms` / 速度 `4332 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.52 Mbps` / `IPv4` / 起播 `798ms` / 速度 `1159 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `4.13 Mbps` / `IPv4` / 起播 `2565ms` / 速度 `442 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `17.55 Mbps` / `IPv4` / 起播 `1449ms` / 速度 `1212 KB/s` (`iptv-org-jp`)
- **TV-U Yamagata** — `1440x1080` / `16.34 Mbps` / `IPv4` / 起播 `1536ms` / 速度 `5379 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `2.11 Mbps` / `IPv4` / 起播 `1159ms` / 速度 `695 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `16.26 Mbps` / `IPv4` / 起播 `1149ms` / 速度 `1238 KB/s` (`iptv-org-jp`)

### 韩国频道 (15)
- **Arirang TV** — `1920x1080` / `3.57 Mbps` / `IPv4` / 起播 `1522ms` / 速度 `451 KB/s` (`suxuang-ipv6`)
- **Arirang UN** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `2118ms` / 速度 `487 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.31 Mbps` / `IPv4` / 起播 `2029ms` / 速度 `446 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.37 Mbps` / `IPv4` / 起播 `320ms` / 速度 `6608 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.70 Mbps` / `IPv4` / 起播 `1452ms` / 速度 `2102 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `10.46 Mbps` / `IPv4` / 起播 `975ms` / 速度 `1883 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `9.92 Mbps` / `IPv4` / 起播 `1365ms` / 速度 `1693 KB/s` (`iptv-org-index`)
- **Gugbang TV** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `2172ms` / 速度 `325 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.70 Mbps` / `IPv4` / 起播 `1197ms` / 速度 `1877 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `4.37 Mbps` / `IPv4` / 起播 `1617ms` / 速度 `277 KB/s` (`iptv-org-kr`)
- **NBS** — `1280x720` / `1.31 Mbps` / `IPv4` / 起播 `3693ms` / 速度 `395 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.10 Mbps` / `IPv4` / 起播 `1858ms` / 速度 `505 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.68 Mbps` / `IPv4` / 起播 `704ms` / 速度 `1688 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `4.05 Mbps` / `IPv4` / 起播 `2601ms` / 速度 `526 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.55 Mbps` / `IPv4` / 起播 `2940ms` / 速度 `527 KB/s` (`iptv-org-kr`)
