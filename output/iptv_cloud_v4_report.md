# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-29 23:21:15`
- **耗时**: `139.4s`
- **真播 + 清晰度通过率**: `519 / 1794` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 27 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (27 个) |
| 全国卫视 | 36 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (36 个) |
| 河北地方 | 7 | 河北4K、河北农民、邯郸新闻、邯郸科技教育、邯郸公共频道、邢台生活、邢台综合 |
| 港台频道 | 22 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (22 个) |
| HBO频道 | 8 | HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO (Czech Republic)、HBO Latin America SD |
| BBC频道 | 19 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth US、BBC First Turkiye 等 (19 个) |
| 欧美新闻财经 | 64 | ABC News、ABC News (Australia)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg 等 (64 个) |
| 日本频道 | 7 | Animax Asia India、NHK General TV、NHK World Premium、Sakuranbo TV、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 16 | ABN、Arirang TV、Arirang TV Korea、Arirang TV UN、Arirang World、EBS Cinema、EBS Musika、EbS 等 (16 个) |

## 淘汰原因统计

- `URLError`: 486 条
- `HTTP 404`: 121 条
- `HTTP 403`: 105 条
- `SD N`: 85 条
- `slow speed N`: 78 条
- `TimeoutError`: 70 条
- `HTML page`: 63 条
- `low bitrate N`: 47 条
- `HTTP 429`: 42 条
- `HTTP 500`: 41 条
- `slow startup N`: 27 条
- `VOD/loop playlist`: 15 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 46 |
| 备用源 · 移动IPv6 | 5 |
| 备用源 · 国内公网(vbskycn) | 5 |
| 备用源 · 国内公网(suxuang) | 6 |
| 备用源 · 国内公网(ChinaIPTV) | 2 |
| 备用源 · 国内公网(Guovin) | 46 |
| 备用源 · 海外官方(Free-TV) | 9 |
| 备用源 · 海外(iptv-org) | 7 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (27)
- **CCTV1** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `118ms` / 速度 `3981 KB/s` (`best-fan-all`)
- **CCTV2** — `1920x1080` / `9.25 Mbps` / `IPv4` / 起播 `1343ms` / 速度 `329 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `12.11 Mbps` / `IPv4` / 起播 `1278ms` / 速度 `291 KB/s` (`best-fan-all`)
- **CCTV4** — `1920x1080` / `8.32 Mbps` / `IPv4` / 起播 `1250ms` / 速度 `346 KB/s` (`best-fan-all`)
- **CCTV4K** — `4K` / `38.23 Mbps` / `IPv4` / 起播 `1738ms` / 速度 `381 KB/s` (`vbskycn-ipv4`)
- **CCTV5** — `1920x1080` / `9.13 Mbps` / `IPv4` / 起播 `1334ms` / 速度 `434 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `7.99 Mbps` / `IPv4` / 起播 `1284ms` / 速度 `348 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `3.33 Mbps` / `IPv4` / 起播 `3225ms` / 速度 `407 KB/s` (`best-fan-all`)
- **CCTV7** — `1920x1080` / `9.62 Mbps` / `IPv4` / 起播 `1311ms` / 速度 `448 KB/s` (`best-fan-all`)
- **CCTV8** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `141ms` / 速度 `4091 KB/s` (`Guovin-iptv-api`)
- **CCTV8K** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `108ms` / 速度 `4130 KB/s` (`iptv-org-index`)
- **CCTV9** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `108ms` / 速度 `4004 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `10.29 Mbps` / `IPv4` / 起播 `1282ms` / 速度 `463 KB/s` (`best-fan-all`)
- **CCTV11** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `113ms` / 速度 `6839 KB/s` (`Guovin-iptv-api`)
- **CCTV12** — `1920x1080` / `3.69 Mbps` / `IPv4` / 起播 `172ms` / 速度 `3958 KB/s` (`Guovin-iptv-api`)
- **CCTV13** — `1920x1080` / `8.70 Mbps` / `IPv4` / 起播 `1203ms` / 速度 `383 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `8.92 Mbps` / `IPv4` / 起播 `1267ms` / 速度 `382 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1208ms` / 速度 `277 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `3.88 Mbps` / `IPv4` / 起播 `129ms` / 速度 `728 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `106ms` / 速度 `4022 KB/s` (`best-fan-all`)
- **CGTN** — `1920x1080` / `5.51 Mbps` / `IPv4` / 起播 `299ms` / 速度 `10087 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.17 Mbps` / `IPv4` / 起播 `455ms` / 速度 `6490 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.45 Mbps` / `IPv4` / 起播 `460ms` / 速度 `2804 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `1170ms` / 速度 `4876 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `459ms` / 速度 `2608 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.23 Mbps` / `IPv4` / 起播 `332ms` / 速度 `2103 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.46 Mbps` / `IPv4` / 起播 `589ms` / 速度 `2442 KB/s` (`iptv-org-index`)

### 全国卫视 (36)
- **北京卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1423ms` / 速度 `374 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `3.68 Mbps` / `IPv4` / 起播 `112ms` / 速度 `6794 KB/s` (`Guovin-iptv-api`)
- **浙江卫视** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `110ms` / 速度 `6629 KB/s` (`Guovin-iptv-api`)
- **江苏卫视** — `3840x2160` / `5.05 Mbps` / `IPv4` / 起播 `3108ms` / 速度 `467 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `7.97 Mbps` / `IPv4` / 起播 `1266ms` / 速度 `358 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `3.16 Mbps` / `IPv4` / 起播 `104ms` / 速度 `4120 KB/s` (`Guovin-iptv-api`)
- **广东卫视** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `169ms` / 速度 `4177 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `8.45 Mbps` / `IPv4` / 起播 `1243ms` / 速度 `346 KB/s` (`best-fan-all`)
- **河北卫视** — `3840x2160` / `7.18 Mbps` / `IPv4` / 起播 `3278ms` / 速度 `419 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `8.78 Mbps` / `IPv4` / 起播 `1221ms` / 速度 `269 KB/s` (`best-fan-all`)
- **安徽卫视** — `1920x1080` / `3.91 Mbps` / `IPv4` / 起播 `136ms` / 速度 `4872 KB/s` (`Guovin-iptv-api`)
- **湖北卫视** — `1920x1080` / `3.50 Mbps` / `IPv4` / 起播 `113ms` / 速度 `3942 KB/s` (`Guovin-iptv-api`)
- **黑龙江卫视** — `1920x1080` / `3.35 Mbps` / `IPv4` / 起播 `105ms` / 速度 `4832 KB/s` (`Guovin-iptv-api`)
- **辽宁卫视** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `106ms` / 速度 `6679 KB/s` (`Guovin-iptv-api`)
- **四川卫视** — `1920x1080` / `3.20 Mbps` / `IPv4` / 起播 `111ms` / 速度 `3964 KB/s` (`Guovin-iptv-api`)
- **河南卫视** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `99ms` / 速度 `4612 KB/s` (`best-fan-all`)
- **江西卫视** — `1920x1080` / `3.47 Mbps` / `IPv4` / 起播 `113ms` / 速度 `3943 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `117ms` / 速度 `3880 KB/s` (`Guovin-iptv-api`)
- **东南卫视** — `1920x1080` / `3.72 Mbps` / `IPv4` / 起播 `115ms` / 速度 `6811 KB/s` (`Guovin-iptv-api`)
- **云南卫视** — `1920x1080` / `4.23 Mbps` / `IPv4` / 起播 `95ms` / 速度 `5221 KB/s` (`Guovin-iptv-api`)
- **贵州卫视** — `1920x1080` / `3.39 Mbps` / `IPv4` / 起播 `115ms` / 速度 `3918 KB/s` (`Guovin-iptv-api`)
- **广西卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `89ms` / 速度 `5010 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `87ms` / 速度 `5223 KB/s` (`best-fan-all`)
- **陕西卫视** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `100ms` / 速度 `4977 KB/s` (`best-fan-all`)
- **吉林卫视** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `144ms` / 速度 `3978 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `108ms` / 速度 `4598 KB/s` (`Guovin-iptv-api`)
- **宁夏卫视** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `90ms` / 速度 `4942 KB/s` (`Guovin-iptv-api`)
- **青海卫视** — `1920x1080` / `3.20 Mbps` / `IPv4` / 起播 `113ms` / 速度 `3991 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.08 Mbps` / `IPv4` / 起播 `102ms` / 速度 `4114 KB/s` (`best-fan-all`)
- **新疆卫视** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `118ms` / 速度 `3867 KB/s` (`Guovin-iptv-api`)
- **西藏卫视** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `113ms` / 速度 `3922 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `95ms` / 速度 `4626 KB/s` (`best-fan-all`)
- **海峡卫视** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `1829ms` / 速度 `735 KB/s` (`suxuang-ipv4`)
- **大湾区卫视** — `1920x1080` / `3.84 Mbps` / `IPv4` / 起播 `118ms` / 速度 `3776 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.10 Mbps` / `IPv4` / 起播 `187ms` / 速度 `4024 KB/s` (`Guovin-iptv-api`)
- **延边卫视** — `1920x1080` / `1.87 Mbps` / `IPv4` / 起播 `2553ms` / 速度 `5321 KB/s` (`best-fan-all`)

### 河北地方 (7)
- **河北4K** — `3840x2160` / `7.43 Mbps` / `IPv4` / 起播 `1559ms` / 速度 `427 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.48 Mbps` / `IPv4` / 起播 `2438ms` / 速度 `456 KB/s` (`vbskycn-ipv4`)
- **邯郸新闻** — `1920x1080` / `2.50 Mbps` / `IPv4` / 起播 `2120ms` / 速度 `457 KB/s` (`vbskycn-ipv4`)
- **邯郸科技教育** — `1920x1080` / `3.09 Mbps` / `IPv4` / 起播 `2204ms` / 速度 `541 KB/s` (`vbskycn-ipv4`)
- **邯郸公共频道** — `1920x1080` / `1.12 Mbps` / `IPv4` / 起播 `1915ms` / 速度 `456 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `1.05 Mbps` / `IPv4` / 起播 `2270ms` / 速度 `484 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.98 Mbps` / `IPv4` / 起播 `1163ms` / 速度 `423 KB/s` (`suxuang-ipv4`)

### 港台频道 (22)
- **TVB翡翠台** — `3840x2160` / `15.35 Mbps` / `IPv4` / 起播 `475ms` / 速度 `2294 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `4.56 Mbps` / `IPv4` / 起播 `481ms` / 速度 `3030 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `4.60 Mbps` / `IPv4` / 起播 `605ms` / 速度 `4812 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `2.38 Mbps` / `IPv4` / 起播 `589ms` / 速度 `5340 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.37 Mbps` / `IPv4` / 起播 `419ms` / 速度 `5006 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `1.40 Mbps` / `IPv4` / 起播 `432ms` / 速度 `3808 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `497ms` / 速度 `3114 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `526ms` / 速度 `5016 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.69 Mbps` / `IPv4` / 起播 `359ms` / 速度 `2044 KB/s` (`suxuang-ipv4`)
- **港台电视32** — `1920x1080` / `5.26 Mbps` / `IPv4` / 起播 `383ms` / 速度 `2661 KB/s` (`suxuang-ipv4`)
- **TVBS亚洲** — `1920x1080` / `2.65 Mbps` / `IPv4` / 起播 `377ms` / 速度 `1771 KB/s` (`ChinaIPTV`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `919ms` / 速度 `328 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `902ms` / 速度 `261 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.21 Mbps` / `IPv4` / 起播 `251ms` / 速度 `794 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `912ms` / 速度 `327 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.17 Mbps` / `IPv4` / 起播 `270ms` / 速度 `2212 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.19 Mbps` / `IPv4` / 起播 `946ms` / 速度 `428 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.19 Mbps` / `IPv4` / 起播 `1563ms` / 速度 `293 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `488ms` / 速度 `2607 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.76 Mbps` / `IPv4` / 起播 `564ms` / 速度 `2142 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.87 Mbps` / `IPv4` / 起播 `428ms` / 速度 `4280 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.31 Mbps` / `IPv4` / 起播 `611ms` / 速度 `4460 KB/s` (`suxuang-ipv4`)

### HBO频道 (8)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `632ms` / 速度 `938 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.03 Mbps` / `IPv4` / 起播 `760ms` / 速度 `836 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America** — `1280x720` / `3.11 Mbps` / `IPv4` / 起播 `869ms` / 速度 `1936 KB/s` (`iptv-org-index`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.58 Mbps` / `IPv4` / 起播 `466ms` / 速度 `1330 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `620ms` / 速度 `941 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.06 Mbps` / `IPv4` / 起播 `760ms` / 速度 `876 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.12 Mbps` / `IPv4` / 起播 `628ms` / 速度 `942 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.68 Mbps` / `IPv4` / 起播 `849ms` / 速度 `1953 KB/s` (`iptv-org-index`)

### BBC频道 (19)
- **BBC America** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `336ms` / 速度 `1923 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.53 Mbps` / `IPv4` / 起播 `154ms` / 速度 `14089 KB/s` (`iptv-org-index`)
- **BBC Drama US** — `1920x1080` / `4.61 Mbps` / `IPv4` / 起播 `215ms` / 速度 `19431 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.43 Mbps` / `IPv4` / 起播 `164ms` / 速度 `15669 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.27 Mbps` / `IPv4` / 起播 `609ms` / 速度 `923 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.75 Mbps` / `IPv4` / 起播 `629ms` / 速度 `928 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.16 Mbps` / `IPv4` / 起播 `769ms` / 速度 `1889 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.11 Mbps` / `IPv4` / 起播 `587ms` / 速度 `995 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `368ms` / 速度 `5749 KB/s` (`iptv-org-index`)
- **BBC Four** — `1280x720` / `5.38 Mbps` / `IPv4` / 起播 `766ms` / 速度 `689 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.43 Mbps` / `IPv4` / 起播 `390ms` / 速度 `3088 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.92 Mbps` / `IPv4` / 起播 `449ms` / 速度 `4260 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `4.86 Mbps` / `IPv4` / 起播 `207ms` / 速度 `6914 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `847ms` / 速度 `754 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `350ms` / 速度 `933 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.45 Mbps` / `IPv4` / 起播 `1393ms` / 速度 `1049 KB/s` (`iptv-org-index`)
- **BBC Three** — `1920x1080` / `4.85 Mbps` / `IPv4` / 起播 `746ms` / 速度 `687 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.30 Mbps` / `IPv4` / 起播 `758ms` / 速度 `1148 KB/s` (`iptv-org-index`)
- **CBBC** — `720P` / `IPv4` / 起播 `313ms` / 速度 `495 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (64)
- **ABC News** — `1280x720` / `1.78 Mbps` / `IPv4` / 起播 `1146ms` / 速度 `9115 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `1.15 Mbps` / `IPv4` / 起播 `474ms` / 速度 `9545 KB/s` (`iptv-org-index`)
- **ABC News Live** — `720P` / `2.33 Mbps` / `IPv4` / 起播 `291ms` / 速度 `10021 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `4.95 Mbps` / `IPv4` / 起播 `222ms` / 速度 `6253 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.28 Mbps` / `IPv4` / 起播 `188ms` / 速度 `4836 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.35 Mbps` / `IPv4` / 起播 `269ms` / 速度 `5178 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.87 Mbps` / `IPv4` / 起播 `1279ms` / 速度 `2506 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.34 Mbps` / `IPv4` / 起播 `299ms` / 速度 `8035 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.41 Mbps` / `IPv4` / 起播 `426ms` / 速度 `6214 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `1.46 Mbps` / `IPv4` / 起播 `2098ms` / 速度 `972 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `3.33 Mbps` / `IPv4` / 起播 `289ms` / 速度 `6788 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `5.17 Mbps` / `IPv4` / 起播 `418ms` / 速度 `2337 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1280x720` / `1.43 Mbps` / `IPv4` / 起播 `422ms` / 速度 `5023 KB/s` (`Free-TV-IPTV`)
- **Bloomberg TV +** — `3840x2160` / `10.40 Mbps` / `IPv4` / 起播 `489ms` / 速度 `2119 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.20 Mbps` / `IPv4` / 起播 `660ms` / 速度 `1835 KB/s` (`iptv-org-index`)
- **Bloomberg TV Bulgaria** — `720P` / `IPv4` / 起播 `1003ms` / 速度 `224 KB/s` (`iptv-org-index`)
- **Bloomberg TV Europe** — `1920x1080` / `7.88 Mbps` / `IPv4` / 起播 `831ms` / 速度 `732 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `487ms` / 速度 `7060 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `2.19 Mbps` / `IPv4` / 起播 `646ms` / 速度 `6553 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.39 Mbps` / `IPv4` / 起播 `284ms` / 速度 `9252 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `5.18 Mbps` / `IPv4` / 起播 `299ms` / 速度 `10837 KB/s` (`suxuang-ipv6`)
- **CNA International** — `1280x720` / `2.01 Mbps` / `IPv4` / 起播 `2979ms` / 速度 `604 KB/s` (`iptv-org-index`)
- **CNBC Europe** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `461ms` / 速度 `2636 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `253ms` / 速度 `20535 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.63 Mbps` / `IPv4` / 起播 `451ms` / 速度 `3418 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.34 Mbps` / `IPv4` / 起播 `778ms` / 速度 `2524 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.13 Mbps` / `IPv4` / 起播 `1033ms` / 速度 `4878 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.13 Mbps` / `IPv4` / 起播 `352ms` / 速度 `4467 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `7.97 Mbps` / `IPv4` / 起播 `1030ms` / 速度 `2245 KB/s` (`iptv-org-index`)
- **DW English** — `1920x1080` / `5.53 Mbps` / `IPv4` / 起播 `246ms` / 速度 `4718 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `6.32 Mbps` / `IPv4` / 起播 `333ms` / 速度 `11992 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (India)** — `1920x1080` / `1.49 Mbps` / `IPv4` / 起播 `2209ms` / 速度 `369 KB/s` (`iptv-org-index`)
- **Discovery Channel (Russia)** — `1920x1080` / `3.97 Mbps` / `IPv4` / 起播 `1120ms` / 速度 `559 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.93 Mbps` / `IPv4` / 起播 `751ms` / 速度 `1143 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `4.93 Mbps` / `IPv4` / 起播 `329ms` / 速度 `2528 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `8.26 Mbps` / `IPv4` / 起播 `352ms` / 速度 `1949 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `2.39 Mbps` / `IPv4` / 起播 `1570ms` / 速度 `390 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.49 Mbps` / `IPv4` / 起播 `921ms` / 速度 `1000 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `1121ms` / 速度 `757 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.43 Mbps` / `IPv4` / 起播 `168ms` / 速度 `13341 KB/s` (`Free-TV-IPTV`)
- **Fox News International** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `470ms` / 速度 `1141 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `5.03 Mbps` / `IPv4` / 起播 `262ms` / 速度 `17500 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `3.02 Mbps` / `IPv4` / 起播 `775ms` / 速度 `903 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `7.06 Mbps` / `IPv4` / 起播 `346ms` / 速度 `1806 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `259ms` / 速度 `10267 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.17 Mbps` / `IPv4` / 起播 `659ms` / 速度 `1241 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `5.24 Mbps` / `IPv4` / 起播 `207ms` / 速度 `17495 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.52 Mbps` / `IPv4` / 起播 `627ms` / 速度 `1782 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `165ms` / 速度 `6756 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.57 Mbps` / `IPv4` / 起播 `205ms` / 速度 `10570 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.57 Mbps` / `IPv4` / 起播 `395ms` / 速度 `4109 KB/s` (`Free-TV-IPTV`)
- **National Geographic (United States)** — `1920x1080` / `9.87 Mbps` / `IPv4` / 起播 `387ms` / 速度 `373 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `2.62 Mbps` / `IPv4` / 起播 `373ms` / 速度 `599 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `3.22 Mbps` / `IPv4` / 起播 `218ms` / 速度 `20102 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.51 Mbps` / `IPv4` / 起播 `225ms` / 速度 `14967 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `1.44 Mbps` / `IPv4` / 起播 `243ms` / 速度 `17958 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `2.46 Mbps` / `IPv4` / 起播 `220ms` / 速度 `15345 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `2.08 Mbps` / `IPv4` / 起播 `165ms` / 速度 `8613 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.35 Mbps` / `IPv4` / 起播 `272ms` / 速度 `3850 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.51 Mbps` / `IPv4` / 起播 `248ms` / 速度 `18021 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.52 Mbps` / `IPv4` / 起播 `275ms` / 速度 `3485 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.97 Mbps` / `IPv4` / 起播 `728ms` / 速度 `2505 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `3.98 Mbps` / `IPv4` / 起播 `339ms` / 速度 `3992 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `4.02 Mbps` / `IPv4` / 起播 `936ms` / 速度 `1165 KB/s` (`Free-TV-IPTV`)

### 日本频道 (7)
- **Animax Asia India** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `872ms` / 速度 `540 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.76 Mbps` / `IPv4` / 起播 `1319ms` / 速度 `1141 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.45 Mbps` / `IPv4` / 起播 `760ms` / 速度 `1476 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `17.29 Mbps` / `IPv4` / 起播 `1528ms` / 速度 `4325 KB/s` (`iptv-org-jp`)
- **TV-U Yamagata** — `1440x1080` / `16.70 Mbps` / `IPv4` / 起播 `970ms` / 速度 `1447 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.44 Mbps` / `IPv4` / 起播 `1123ms` / 速度 `725 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `15.45 Mbps` / `IPv4` / 起播 `1076ms` / 速度 `5626 KB/s` (`iptv-org-jp`)

### 韩国频道 (16)
- **ABN** — `1280x720` / `1.21 Mbps` / `IPv4` / 起播 `3119ms` / 速度 `670 KB/s` (`iptv-org-kr`)
- **Arirang TV** — `1920x1080` / `3.87 Mbps` / `IPv4` / 起播 `975ms` / 速度 `8340 KB/s` (`Free-TV-IPTV`)
- **Arirang TV Korea** — `1920x1080` / `2.96 Mbps` / `IPv4` / 起播 `2207ms` / 速度 `569 KB/s` (`iptv-org-kr`)
- **Arirang TV UN** — `1920x1080` / `4.71 Mbps` / `IPv4` / 起播 `2224ms` / 速度 `646 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.16 Mbps` / `IPv4` / 起播 `1576ms` / 速度 `553 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.43 Mbps` / `IPv4` / 起播 `555ms` / 速度 `3495 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `3.00 Mbps` / `IPv4` / 起播 `541ms` / 速度 `3675 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `9.91 Mbps` / `IPv4` / 起播 `340ms` / 速度 `8425 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `10.02 Mbps` / `IPv4` / 起播 `1531ms` / 速度 `1129 KB/s` (`iptv-org-index`)
- **Gugbang TV** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `2193ms` / 速度 `345 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.78 Mbps` / `IPv4` / 起播 `1422ms` / 速度 `1081 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `4.26 Mbps` / `IPv4` / 起播 `1568ms` / 速度 `404 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.25 Mbps` / `IPv4` / 起播 `1832ms` / 速度 `521 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.68 Mbps` / `IPv4` / 起播 `623ms` / 速度 `1864 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `3.87 Mbps` / `IPv4` / 起播 `2507ms` / 速度 `570 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.69 Mbps` / `IPv4` / 起播 `2509ms` / 速度 `571 KB/s` (`iptv-org-kr`)
