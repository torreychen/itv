# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-31 14:13:12`
- **耗时**: `160.7s`
- **真播 + 清晰度通过率**: `461 / 1819` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 27 | CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6、CCTV7 等 (27 个) |
| 全国卫视 | 36 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (36 个) |
| 河北地方 | 6 | 河北4K、河北农民、邯郸新闻、邯郸公共频道、邢台生活、邢台综合 |
| 港台频道 | 22 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (22 个) |
| HBO频道 | 11 | HBO Asia、HBO Family Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO (Czech Republic) 等 (11 个) |
| BBC频道 | 20 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth US、BBC First Turkiye 等 (20 个) |
| 欧美新闻财经 | 61 | ABC News、ABC News (Australia)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg 等 (61 个) |
| 日本频道 | 8 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、Sakuranbo TV、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 20 | ABN、Arirang TV、Arirang TV Korea、Arirang TV UN、Arirang World、EBS Cinema、EBS Musika、EbS 等 (20 个) |

## 淘汰原因统计

- `URLError`: 495 条
- `TimeoutError`: 149 条
- `HTTP 404`: 119 条
- `HTTP 403`: 98 条
- `slow startup N`: 88 条
- `slow speed N`: 76 条
- `HTML page`: 66 条
- `SD N`: 51 条
- `HTTP 429`: 43 条
- `HTTP 500`: 41 条
- `low bitrate N`: 30 条
- `VOD/loop playlist`: 16 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 41 |
| 备用源 · 移动IPv6 | 2 |
| 备用源 · 国内公网(vbskycn) | 2 |
| 备用源 · 国内公网(suxuang) | 7 |
| 备用源 · 国内公网(ChinaIPTV) | 1 |
| 备用源 · 国内公网(Guovin) | 43 |
| 备用源 · 海外官方(Free-TV) | 10 |
| 备用源 · 海外(iptv-org) | 10 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (27)
- **CCTV2** — `1280x720` / `0.78 Mbps` / `IPv4` / 起播 `442ms` / 速度 `1729 KB/s` (`Guovin-iptv-api`)
- **CCTV3** — `1920x1080` / `4.14 Mbps` / `IPv4` / 起播 `430ms` / 速度 `1629 KB/s` (`Guovin-iptv-api`)
- **CCTV4** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `996ms` / 速度 `513 KB/s` (`best-fan-all`)
- **CCTV4K** — `1920x1080` / `3.39 Mbps` / `IPv4` / 起播 `374ms` / 速度 `1645 KB/s` (`best-fan-all`)
- **CCTV5** — `1920x1080` / `8.67 Mbps` / `IPv4` / 起播 `370ms` / 速度 `1686 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `9.02 Mbps` / `IPv4` / 起播 `1577ms` / 速度 `458 KB/s` (`Guovin-iptv-api`)
- **CCTV6** — `1920x1080` / `9.27 Mbps` / `IPv4` / 起播 `1124ms` / 速度 `389 KB/s` (`best-fan-all`)
- **CCTV7** — `1920x1080` / `10.39 Mbps` / `IPv4` / 起播 `2140ms` / 速度 `503 KB/s` (`best-fan-all`)
- **CCTV8** — `1920x1080` / `8.92 Mbps` / `IPv4` / 起播 `1070ms` / 速度 `222 KB/s` (`best-fan-all`)
- **CCTV8K** — `1920x1080` / `4.14 Mbps` / `IPv4` / 起播 `437ms` / 速度 `1630 KB/s` (`iptv-org-index`)
- **CCTV9** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `438ms` / 速度 `782 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1280x720` / `1.43 Mbps` / `IPv4` / 起播 `398ms` / 速度 `1695 KB/s` (`Guovin-iptv-api`)
- **CCTV11** — `1920x1080` / `10.33 Mbps` / `IPv4` / 起播 `1094ms` / 速度 `526 KB/s` (`best-fan-all`)
- **CCTV12** — `1920x1080` / `3.26 Mbps` / `IPv4` / 起播 `382ms` / 速度 `1568 KB/s` (`Guovin-iptv-api`)
- **CCTV13** — `1920x1080` / `7.97 Mbps` / `IPv4` / 起播 `1012ms` / 速度 `237 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `435ms` / 速度 `1644 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `8.70 Mbps` / `IPv4` / 起播 `1858ms` / 速度 `306 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `8.00 Mbps` / `IPv4` / 起播 `1016ms` / 速度 `375 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1022ms` / 速度 `326 KB/s` (`best-fan-all`)
- **CCTV第一剧场** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1612ms` / 速度 `414 KB/s` (`suxuang-ipv6`)
- **CGTN** — `1920x1080` / `5.20 Mbps` / `IPv4` / 起播 `642ms` / 速度 `1828 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.09 Mbps` / `IPv4` / 起播 `608ms` / 速度 `2681 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.37 Mbps` / `IPv4` / 起播 `857ms` / 速度 `1832 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.17 Mbps` / `IPv4` / 起播 `614ms` / 速度 `1977 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `707ms` / 速度 `1858 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.17 Mbps` / `IPv4` / 起播 `1098ms` / 速度 `2683 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `732ms` / 速度 `2504 KB/s` (`iptv-org-index`)

### 全国卫视 (36)
- **北京卫视** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `438ms` / 速度 `1625 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `4.09 Mbps` / `IPv4` / 起播 `442ms` / 速度 `612 KB/s` (`Guovin-iptv-api`)
- **浙江卫视** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `563ms` / 速度 `1657 KB/s` (`Guovin-iptv-api`)
- **江苏卫视** — `3840x2160` / `6.34 Mbps` / `IPv4` / 起播 `2027ms` / 速度 `657 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `8.01 Mbps` / `IPv4` / 起播 `1094ms` / 速度 `507 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `10.25 Mbps` / `IPv4` / 起播 `1051ms` / 速度 `571 KB/s` (`best-fan-all`)
- **广东卫视** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `380ms` / 速度 `1648 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `2.25 Mbps` / `IPv4` / 起播 `383ms` / 速度 `1691 KB/s` (`Guovin-iptv-api`)
- **河北卫视** — `3840x2160` / `7.43 Mbps` / `IPv4` / 起播 `3687ms` / 速度 `596 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `3.71 Mbps` / `IPv4` / 起播 `379ms` / 速度 `1061 KB/s` (`Guovin-iptv-api`)
- **安徽卫视** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `431ms` / 速度 `1647 KB/s` (`Guovin-iptv-api`)
- **湖北卫视** — `1920x1080` / `8.00 Mbps` / `IPv4` / 起播 `950ms` / 速度 `487 KB/s` (`best-fan-all`)
- **黑龙江卫视** — `1920x1080` / `3.94 Mbps` / `IPv4` / 起播 `351ms` / 速度 `2077 KB/s` (`best-fan-all`)
- **辽宁卫视** — `1920x1080` / `3.69 Mbps` / `IPv4` / 起播 `427ms` / 速度 `1639 KB/s` (`best-fan-all`)
- **四川卫视** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `428ms` / 速度 `1638 KB/s` (`Guovin-iptv-api`)
- **河南卫视** — `1920x1080` / `3.17 Mbps` / `IPv4` / 起播 `353ms` / 速度 `2087 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — `1920x1080` / `10.11 Mbps` / `IPv4` / 起播 `1112ms` / 速度 `520 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `4.09 Mbps` / `IPv4` / 起播 `299ms` / 速度 `2055 KB/s` (`best-fan-all`)
- **东南卫视** — `1920x1080` / `3.71 Mbps` / `IPv4` / 起播 `299ms` / 速度 `2086 KB/s` (`best-fan-all`)
- **云南卫视** — `1920x1080` / `4.17 Mbps` / `IPv4` / 起播 `353ms` / 速度 `2037 KB/s` (`Guovin-iptv-api`)
- **贵州卫视** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `352ms` / 速度 `2094 KB/s` (`Guovin-iptv-api`)
- **广西卫视** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `352ms` / 速度 `2062 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `352ms` / 速度 `2070 KB/s` (`Guovin-iptv-api`)
- **陕西卫视** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `354ms` / 速度 `2043 KB/s` (`best-fan-all`)
- **吉林卫视** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `372ms` / 速度 `1664 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `4.71 Mbps` / `IPv4` / 起播 `1846ms` / 速度 `633 KB/s` (`vbskycn-ipv4`)
- **宁夏卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `351ms` / 速度 `2088 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `3.04 Mbps` / `IPv4` / 起播 `354ms` / 速度 `2082 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `434ms` / 速度 `1606 KB/s` (`best-fan-all`)
- **新疆卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `298ms` / 速度 `2076 KB/s` (`best-fan-all`)
- **西藏卫视** — `1920x1080` / `2.65 Mbps` / `IPv4` / 起播 `3977ms` / 速度 `703 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.38 Mbps` / `IPv4` / 起播 `3827ms` / 速度 `482 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `353ms` / 速度 `2055 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `4.05 Mbps` / `IPv4` / 起播 `372ms` / 速度 `1620 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.23 Mbps` / `IPv4` / 起播 `376ms` / 速度 `930 KB/s` (`Guovin-iptv-api`)
- **延边卫视** — `1920x1080` / `1.88 Mbps` / `IPv4` / 起播 `3377ms` / 速度 `1899 KB/s` (`best-fan-all`)

### 河北地方 (6)
- **河北4K** — `3840x2160` / `6.95 Mbps` / `IPv4` / 起播 `1647ms` / 速度 `620 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.35 Mbps` / `IPv4` / 起播 `1583ms` / 速度 `568 KB/s` (`Guovin-iptv-api`)
- **邯郸新闻** — `1920x1080` / `1.00 Mbps` / `IPv4` / 起播 `1288ms` / 速度 `675 KB/s` (`Guovin-iptv-api`)
- **邯郸公共频道** — `1920x1080` / `2.34 Mbps` / `IPv4` / 起播 `1436ms` / 速度 `615 KB/s` (`suxuang-ipv4`)
- **邢台生活** — `1280x720` / `1.04 Mbps` / `IPv4` / 起播 `2217ms` / 速度 `630 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.98 Mbps` / `IPv4` / 起播 `1589ms` / 速度 `590 KB/s` (`vbskycn-ipv4`)

### 港台频道 (22)
- **TVB翡翠台** — `3840x2160` / `15.83 Mbps` / `IPv4` / 起播 `161ms` / 速度 `7855 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `3.07 Mbps` / `IPv4` / 起播 `127ms` / 速度 `8547 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `5.02 Mbps` / `IPv4` / 起播 `320ms` / 速度 `2619 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `2.58 Mbps` / `IPv4` / 起播 `238ms` / 速度 `7720 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.55 Mbps` / `IPv4` / 起播 `123ms` / 速度 `7126 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `213ms` / 速度 `7879 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `499ms` / 速度 `4048 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `261ms` / 速度 `3593 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.16 Mbps` / `IPv4` / 起播 `390ms` / 速度 `8101 KB/s` (`suxuang-ipv6`)
- **港台电视32** — `1920x1080` / `4.87 Mbps` / `IPv4` / 起播 `370ms` / 速度 `8059 KB/s` (`suxuang-ipv6`)
- **TVBS亚洲** — `1920x1080` / `2.71 Mbps` / `IPv4` / 起播 `242ms` / 速度 `3458 KB/s` (`ChinaIPTV`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `676ms` / 速度 `429 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `679ms` / 速度 `344 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.17 Mbps` / `IPv4` / 起播 `167ms` / 速度 `2695 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `678ms` / 速度 `369 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.59 Mbps` / `IPv4` / 起播 `165ms` / 速度 `2691 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.18 Mbps` / `IPv4` / 起播 `168ms` / 速度 `3470 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.24 Mbps` / `IPv4` / 起播 `1162ms` / 速度 `453 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `205ms` / 速度 `6970 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.82 Mbps` / `IPv4` / 起播 `191ms` / 速度 `8039 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.82 Mbps` / `IPv4` / 起播 `195ms` / 速度 `8490 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `255ms` / 速度 `6931 KB/s` (`suxuang-ipv4`)

### HBO频道 (11)
- **HBO Asia** — `720P` / `IPv4` / 起播 `940ms` / 速度 `316 KB/s` (`iptv-org-index`)
- **HBO Family Latin America** — `1920x1080` / `2.70 Mbps` / `IPv4` / 起播 `672ms` / 速度 `924 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `836ms` / 速度 `681 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.30 Mbps` / `IPv4` / 起播 `1016ms` / 速度 `607 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.63 Mbps` / `IPv4` / 起播 `677ms` / 速度 `928 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `858ms` / 速度 `677 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.11 Mbps` / `IPv4` / 起播 `1013ms` / 速度 `819 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `827ms` / 速度 `690 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.78 Mbps` / `IPv4` / 起播 `1417ms` / 速度 `1795 KB/s` (`iptv-org-index`)
- **HBO Pop Latin America** — `1920x1080` / `1.43 Mbps` / `IPv4` / 起播 `443ms` / 速度 `1858 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `2.60 Mbps` / `IPv4` / 起播 `446ms` / 速度 `1845 KB/s` (`iptv-org-index`)

### BBC频道 (20)
- **BBC America** — `1920x1080` / `4.16 Mbps` / `IPv4` / 起播 `506ms` / 速度 `1602 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `3.77 Mbps` / `IPv4` / 起播 `667ms` / 速度 `1798 KB/s` (`Free-TV-IPTV`)
- **BBC Drama US** — `1920x1080` / `4.49 Mbps` / `IPv4` / 起播 `452ms` / 速度 `6587 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.23 Mbps` / `IPv4` / 起播 `352ms` / 速度 `12292 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.16 Mbps` / `IPv4` / 起播 `796ms` / 速度 `735 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.83 Mbps` / `IPv4` / 起播 `797ms` / 速度 `734 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `1016ms` / 速度 `1362 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.15 Mbps` / `IPv4` / 起播 `814ms` / 速度 `708 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `280ms` / 速度 `3288 KB/s` (`iptv-org-index`)
- **BBC Four** — `1920x1080` / `7.48 Mbps` / `IPv4` / 起播 `1102ms` / 速度 `789 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.23 Mbps` / `IPv4` / 起播 `917ms` / 速度 `1128 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.62 Mbps` / `IPv4` / 起播 `335ms` / 速度 `3052 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.33 Mbps` / `IPv4` / 起播 `412ms` / 速度 `5452 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.10 Mbps` / `IPv4` / 起播 `1151ms` / 速度 `696 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `5.17 Mbps` / `IPv4` / 起播 `507ms` / 速度 `1656 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.09 Mbps` / `IPv4` / 起播 `1847ms` / 速度 `762 KB/s` (`iptv-org-index`)
- **BBC Three** — `1920x1080` / `4.24 Mbps` / `IPv4` / 起播 `1070ms` / 速度 `785 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.61 Mbps` / `IPv4` / 起播 `389ms` / 速度 `4129 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.38 Mbps` / `IPv4` / 起播 `1069ms` / 速度 `791 KB/s` (`iptv-org-index`)
- **CBBC** — `1920x1080` / `IPv4` / 起播 `446ms` / 速度 `333 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (61)
- **ABC News** — `1280x720` / `4.50 Mbps` / `IPv4` / 起播 `2322ms` / 速度 `3372 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `2.07 Mbps` / `IPv4` / 起播 `1460ms` / 速度 `620 KB/s` (`iptv-org-index`)
- **ABC News Live** — `720P` / `2.41 Mbps` / `IPv4` / 起播 `365ms` / 速度 `12015 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `4.94 Mbps` / `IPv4` / 起播 `967ms` / 速度 `1812 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.43 Mbps` / `IPv4` / 起播 `166ms` / 速度 `3323 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.15 Mbps` / `IPv4` / 起播 `876ms` / 速度 `3258 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.83 Mbps` / `IPv4` / 起播 `1244ms` / 速度 `5716 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.34 Mbps` / `IPv4` / 起播 `231ms` / 速度 `7826 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.42 Mbps` / `IPv4` / 起播 `669ms` / 速度 `5493 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `0.79 Mbps` / `IPv4` / 起播 `2797ms` / 速度 `740 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `3.10 Mbps` / `IPv4` / 起播 `355ms` / 速度 `3469 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `558ms` / 速度 `4711 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1280x720` / `1.40 Mbps` / `IPv4` / 起播 `498ms` / 速度 `5536 KB/s` (`Free-TV-IPTV`)
- **Bloomberg TV +** — `3840x2160` / `9.02 Mbps` / `IPv4` / 起播 `667ms` / 速度 `4083 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.35 Mbps` / `IPv4` / 起播 `672ms` / 速度 `1445 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `2.72 Mbps` / `IPv4` / 起播 `660ms` / 速度 `5733 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `460ms` / 速度 `1609 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.41 Mbps` / `IPv4` / 起播 `294ms` / 速度 `10618 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `5.00 Mbps` / `IPv4` / 起播 `153ms` / 速度 `5932 KB/s` (`suxuang-ipv6`)
- **CNA International** — `1280x720` / `2.09 Mbps` / `IPv4` / 起播 `3212ms` / 速度 `809 KB/s` (`iptv-org-index`)
- **CNBC Europe** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `241ms` / 速度 `3784 KB/s` (`Free-TV-IPTV`)
- **CNBC-e** — `1920x1080` / `1.60 Mbps` / `IPv4` / 起播 `3461ms` / 速度 `657 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.66 Mbps` / `IPv4` / 起播 `608ms` / 速度 `2571 KB/s` (`iptv-org-index`)
- **CNN Headlines International** — `720P` / `2.48 Mbps` / `IPv4` / 起播 `912ms` / 速度 `4205 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.26 Mbps` / `IPv4` / 起播 `601ms` / 速度 `2844 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `1296ms` / 速度 `1550 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `335ms` / 速度 `3774 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `292ms` / 速度 `5902 KB/s` (`Free-TV-IPTV`)
- **DW English** — `1920x1080` / `5.27 Mbps` / `IPv4` / 起播 `571ms` / 速度 `3017 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `6.69 Mbps` / `IPv4` / 起播 `1280ms` / 速度 `1000 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (Russia)** — `1920x1080` / `5.14 Mbps` / `IPv4` / 起播 `1411ms` / 速度 `438 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.81 Mbps` / `IPv4` / 起播 `1062ms` / 速度 `786 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `5.03 Mbps` / `IPv4` / 起播 `502ms` / 速度 `1655 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `8.93 Mbps` / `IPv4` / 起播 `513ms` / 速度 `1629 KB/s` (`iptv-org-index`)
- **Discovery Science Europe UK** — `1920x1080` / `4.53 Mbps` / `IPv4` / 起播 `1073ms` / 速度 `793 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `2.73 Mbps` / `IPv4` / 起播 `1781ms` / 速度 `459 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.53 Mbps` / `IPv4` / 起播 `2597ms` / 速度 `702 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `1333ms` / 速度 `743 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.23 Mbps` / `IPv4` / 起播 `397ms` / 速度 `12267 KB/s` (`Free-TV-IPTV`)
- **Fox News International** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `691ms` / 速度 `749 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `5.17 Mbps` / `IPv4` / 起播 `441ms` / 速度 `2505 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `2.19 Mbps` / `IPv4` / 起播 `1108ms` / 速度 `628 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `7.63 Mbps` / `IPv4` / 起播 `509ms` / 速度 `1610 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `4.66 Mbps` / `IPv4` / 起播 `1142ms` / 速度 `1691 KB/s` (`iptv-org-index`)
- **France 24** — `1920x1080` / `5.27 Mbps` / `IPv4` / 起播 `524ms` / 速度 `5578 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.99 Mbps` / `IPv4` / 起播 `884ms` / 速度 `1831 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `417ms` / 速度 `2212 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `558ms` / 速度 `3721 KB/s` (`Free-TV-IPTV`)
- **National Geographic (United States)** — `1280x720` / `3.53 Mbps` / `IPv4` / 起播 `501ms` / 速度 `1619 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `4.24 Mbps` / `IPv4` / 起播 `507ms` / 速度 `1635 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `290ms` / 速度 `7546 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.54 Mbps` / `IPv4` / 起播 `427ms` / 速度 `5989 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `1.79 Mbps` / `IPv4` / 起播 `345ms` / 速度 `5763 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `3.05 Mbps` / `IPv4` / 起播 `285ms` / 速度 `6148 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `2.27 Mbps` / `IPv4` / 起播 `264ms` / 速度 `5828 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `489ms` / 速度 `2245 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.33 Mbps` / `IPv4` / 起播 `582ms` / 速度 `6877 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.45 Mbps` / `IPv4` / 起播 `465ms` / 速度 `1943 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.87 Mbps` / `IPv4` / 起播 `1297ms` / 速度 `2845 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.24 Mbps` / `IPv4` / 起播 `252ms` / 速度 `3490 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `5.10 Mbps` / `IPv4` / 起播 `466ms` / 速度 `5552 KB/s` (`Free-TV-IPTV`)

### 日本频道 (8)
- **Animax Asia India** — `1920x1080` / `4.78 Mbps` / `IPv4` / 起播 `1119ms` / 速度 `675 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `8.97 Mbps` / `IPv4` / 起播 `786ms` / 速度 `8264 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.53 Mbps` / `IPv4` / 起播 `928ms` / 速度 `1743 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `3.88 Mbps` / `IPv4` / 起播 `2210ms` / 速度 `504 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `17.29 Mbps` / `IPv4` / 起播 `810ms` / 速度 `2362 KB/s` (`iptv-org-jp`)
- **TV-U Yamagata** — `1440x1080` / `15.92 Mbps` / `IPv4` / 起播 `767ms` / 速度 `2013 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.78 Mbps` / `IPv4` / 起播 `1331ms` / 速度 `954 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `16.26 Mbps` / `IPv4` / 起播 `609ms` / 速度 `5414 KB/s` (`iptv-org-jp`)

### 韩国频道 (20)
- **ABN** — `1280x720` / `1.22 Mbps` / `IPv4` / 起播 `1971ms` / 速度 `1399 KB/s` (`iptv-org-kr`)
- **Arirang TV** — `1920x1080` / `3.93 Mbps` / `IPv4` / 起播 `2059ms` / 速度 `442 KB/s` (`suxuang-ipv6`)
- **Arirang TV Korea** — `1920x1080` / `3.10 Mbps` / `IPv4` / 起播 `2443ms` / 速度 `697 KB/s` (`iptv-org-kr`)
- **Arirang TV UN** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `1837ms` / 速度 `734 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.13 Mbps` / `IPv4` / 起播 `1808ms` / 速度 `724 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.48 Mbps` / `IPv4` / 起播 `1141ms` / 速度 `2009 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `3.08 Mbps` / `IPv4` / 起播 `1120ms` / 速度 `1984 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `9.48 Mbps` / `IPv4` / 起播 `1923ms` / 速度 `1037 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `10.03 Mbps` / `IPv4` / 起播 `1953ms` / 速度 `1126 KB/s` (`iptv-org-index`)
- **Gugak TV** — `1920x1080` / `4.38 Mbps` / `IPv4` / 起播 `3354ms` / 速度 `934 KB/s` (`iptv-org-kr`)
- **Gugbang TV** — `1920x1080` / `4.33 Mbps` / `IPv4` / 起播 `1709ms` / 速度 `468 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.68 Mbps` / `IPv4` / 起播 `2019ms` / 速度 `779 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `3.66 Mbps` / `IPv4` / 起播 `1144ms` / 速度 `458 KB/s` (`iptv-org-kr`)
- **KTV (South Korea)** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `3148ms` / 速度 `673 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.10 Mbps` / `IPv4` / 起播 `1352ms` / 速度 `720 KB/s` (`iptv-org-kr`)
- **OUN** — `1920x1080` / `2.23 Mbps` / `IPv4` / 起播 `2946ms` / 速度 `959 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.76 Mbps` / `IPv4` / 起播 `533ms` / 速度 `2210 KB/s` (`iptv-org-kr`)
- **TBS TV** — `1920x1080` / `7.64 Mbps` / `IPv4` / 起播 `3160ms` / 速度 `733 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `4.82 Mbps` / `IPv4` / 起播 `2518ms` / 速度 `754 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `1.89 Mbps` / `IPv4` / 起播 `2542ms` / 速度 `780 KB/s` (`iptv-org-kr`)
