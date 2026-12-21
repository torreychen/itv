# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-21 14:47:10`
- **耗时**: `144.5s`
- **真播 + 清晰度通过率**: `498 / 1816` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 27 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV5、CCTV5+、CCTV6、CCTV7 等 (27 个) |
| 全国卫视 | 36 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (36 个) |
| 河北地方 | 5 | 河北4K、河北农民、邯郸公共频道、邢台生活、邢台综合 |
| 港台频道 | 22 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (22 个) |
| HBO频道 | 16 | HBO Asia、HBO Family Latin America、HBO Family Latin America HD、HBO Signature Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3 (Czech Republic) 等 (16 个) |
| BBC频道 | 16 | BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth US、BBC First Turkiye、BBC Food 等 (16 个) |
| 欧美新闻财经 | 60 | ABC News、ABC News (Australia)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg 等 (60 个) |
| 日本频道 | 7 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、Sakuranbo TV、Weathernews、YTS Yamagata TV |
| 韩国频道 | 16 | Arirang TV、Arirang UN、Arirang World、EBS Cinema、EBS Musika、EbS、EbS+、Gugbang TV 等 (16 个) |

## 淘汰原因统计

- `URLError`: 489 条
- `HTTP 404`: 127 条
- `HTTP 403`: 114 条
- `SD N`: 87 条
- `slow startup N`: 81 条
- `slow speed N`: 78 条
- `TimeoutError`: 66 条
- `HTML page`: 62 条
- `HTTP 429`: 43 条
- `HTTP 500`: 41 条
- `low bitrate N`: 38 条
- `VOD/loop playlist`: 16 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 45 |
| 备用源 · 移动IPv6 | 5 |
| 备用源 · 国内公网(vbskycn) | 7 |
| 备用源 · 国内公网(suxuang) | 7 |
| 备用源 · 国内公网(ChinaIPTV) | 2 |
| 备用源 · 国内公网(Guovin) | 44 |
| 备用源 · 海外官方(Free-TV) | 7 |
| 备用源 · 海外(iptv-org) | 10 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (27)
- **CCTV1** — `1280x720` / `0.87 Mbps` / `IPv4` / 起播 `127ms` / 速度 `5669 KB/s` (`best-fan-all`)
- **CCTV2** — `1280x720` / `2.22 Mbps` / `IPv4` / 起播 `134ms` / 速度 `5724 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `127ms` / 速度 `6555 KB/s` (`Guovin-iptv-api`)
- **CCTV4** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `164ms` / 速度 `5159 KB/s` (`best-fan-all`)
- **CCTV5** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `165ms` / 速度 `5847 KB/s` (`Guovin-iptv-api`)
- **CCTV5+** — `1920x1080` / `13.11 Mbps` / `IPv4` / 起播 `906ms` / 速度 `503 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `9.25 Mbps` / `IPv4` / 起播 `1284ms` / 速度 `459 KB/s` (`best-fan-all`)
- **CCTV7** — `1920x1080` / `10.01 Mbps` / `IPv4` / 起播 `1293ms` / 速度 `343 KB/s` (`best-fan-all`)
- **CCTV8** — `1920x1080` / `9.23 Mbps` / `IPv4` / 起播 `1298ms` / 速度 `342 KB/s` (`best-fan-all`)
- **CCTV9** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1362ms` / 速度 `391 KB/s` (`best-fan-all`)
- **CCTV10** — `1920x1080` / `3.39 Mbps` / `IPv4` / 起播 `119ms` / 速度 `6441 KB/s` (`Guovin-iptv-api`)
- **CCTV11** — `1920x1080` / `3.39 Mbps` / `IPv4` / 起播 `117ms` / 速度 `6566 KB/s` (`best-fan-all`)
- **CCTV12** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `178ms` / 速度 `6766 KB/s` (`Guovin-iptv-api`)
- **CCTV13** — `1920x1080` / `10.31 Mbps` / `IPv4` / 起播 `1256ms` / 速度 `349 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `8.93 Mbps` / `IPv4` / 起播 `1257ms` / 速度 `349 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `156ms` / 速度 `5967 KB/s` (`Guovin-iptv-api`)
- **CCTV16** — `1920x1080` / `3.89 Mbps` / `IPv4` / 起播 `133ms` / 速度 `5496 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `120ms` / 速度 `6919 KB/s` (`best-fan-all`)
- **CCTV央视高网** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1389ms` / 速度 `282 KB/s` (`suxuang-ipv6`)
- **CCTV女性时尚** — `1920x1080` / `8.88 Mbps` / `IPv4` / 起播 `2367ms` / 速度 `246 KB/s` (`suxuang-ipv6`)
- **CGTN** — `1920x1080` / `5.22 Mbps` / `IPv4` / 起播 `381ms` / 速度 `4362 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `661ms` / 速度 `4727 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.60 Mbps` / `IPv4` / 起播 `740ms` / 速度 `1923 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.22 Mbps` / `IPv4` / 起播 `705ms` / 速度 `4741 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `639ms` / 速度 `1994 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.24 Mbps` / `IPv4` / 起播 `814ms` / 速度 `5190 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `362ms` / 速度 `3495 KB/s` (`iptv-org-index`)

### 全国卫视 (36)
- **北京卫视** — `1920x1080` / `3.13 Mbps` / `IPv4` / 起播 `127ms` / 速度 `6894 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `8.63 Mbps` / `IPv4` / 起播 `1243ms` / 速度 `360 KB/s` (`best-fan-all`)
- **浙江卫视** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `125ms` / 速度 `6648 KB/s` (`Guovin-iptv-api`)
- **江苏卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `185ms` / 速度 `6491 KB/s` (`Guovin-iptv-api`)
- **东方卫视** — `1920x1080` / `3.47 Mbps` / `IPv4` / 起播 `129ms` / 速度 `6617 KB/s` (`Guovin-iptv-api`)
- **深圳卫视** — `1920x1080` / `3.37 Mbps` / `IPv4` / 起播 `120ms` / 速度 `6555 KB/s` (`Guovin-iptv-api`)
- **广东卫视** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `141ms` / 速度 `5425 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `181ms` / 速度 `6216 KB/s` (`Guovin-iptv-api`)
- **河北卫视** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `178ms` / 速度 `4702 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `12.64 Mbps` / `IPv4` / 起播 `1150ms` / 速度 `487 KB/s` (`best-fan-all`)
- **安徽卫视** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `118ms` / 速度 `6455 KB/s` (`best-fan-all`)
- **湖北卫视** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `135ms` / 速度 `6931 KB/s` (`Guovin-iptv-api`)
- **黑龙江卫视** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `116ms` / 速度 `6494 KB/s` (`best-fan-all`)
- **辽宁卫视** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `121ms` / 速度 `5058 KB/s` (`Guovin-iptv-api`)
- **四川卫视** — `1920x1080` / `3.88 Mbps` / `IPv4` / 起播 `150ms` / 速度 `5652 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `123ms` / 速度 `4781 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `125ms` / 速度 `6378 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `8.74 Mbps` / `IPv4` / 起播 `1166ms` / 速度 `254 KB/s` (`best-fan-all`)
- **东南卫视** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `131ms` / 速度 `6564 KB/s` (`Guovin-iptv-api`)
- **云南卫视** — `1920x1080` / `3.43 Mbps` / `IPv4` / 起播 `101ms` / 速度 `4620 KB/s` (`Guovin-iptv-api`)
- **贵州卫视** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `114ms` / 速度 `6566 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `126ms` / 速度 `6730 KB/s` (`best-fan-all`)
- **山西卫视** — `1920x1080` / `8.95 Mbps` / `IPv4` / 起播 `1098ms` / 速度 `403 KB/s` (`vbskycn-ipv4`)
- **陕西卫视** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `123ms` / 速度 `6654 KB/s` (`Guovin-iptv-api`)
- **吉林卫视** — `1920x1080` / `13.12 Mbps` / `IPv4` / 起播 `1142ms` / 速度 `394 KB/s` (`vbskycn-ipv4`)
- **内蒙古卫视** — `1920x1080` / `2.97 Mbps` / `IPv4` / 起播 `115ms` / 速度 `6706 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `2.96 Mbps` / `IPv4` / 起播 `106ms` / 速度 `4599 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `3.81 Mbps` / `IPv4` / 起播 `106ms` / 速度 `4581 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `172ms` / 速度 `6391 KB/s` (`Guovin-iptv-api`)
- **新疆卫视** — `1920x1080` / `3.35 Mbps` / `IPv4` / 起播 `178ms` / 速度 `6906 KB/s` (`best-fan-all`)
- **西藏卫视** — `1920x1080` / `7.98 Mbps` / `IPv4` / 起播 `1159ms` / 速度 `395 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `2255ms` / 速度 `399 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `8.78 Mbps` / `IPv4` / 起播 `1153ms` / 速度 `382 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `4.10 Mbps` / `IPv4` / 起播 `128ms` / 速度 `6493 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `125ms` / 速度 `3760 KB/s` (`best-fan-all`)
- **延边卫视** — `1920x1080` / `1.87 Mbps` / `IPv4` / 起播 `3635ms` / 速度 `2481 KB/s` (`best-fan-all`)

### 河北地方 (5)
- **河北4K** — `3840x2160` / `7.43 Mbps` / `IPv4` / 起播 `3187ms` / 速度 `398 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.33 Mbps` / `IPv4` / 起播 `2227ms` / 速度 `510 KB/s` (`vbskycn-ipv4`)
- **邯郸公共频道** — `1920x1080` / `1.16 Mbps` / `IPv4` / 起播 `2350ms` / 速度 `472 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `0.94 Mbps` / `IPv4` / 起播 `2150ms` / 速度 `523 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.78 Mbps` / `IPv4` / 起播 `1171ms` / 速度 `303 KB/s` (`suxuang-ipv4`)

### 港台频道 (22)
- **TVB翡翠台** — `3840x2160` / `15.62 Mbps` / `IPv4` / 起播 `838ms` / 速度 `3218 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `2.60 Mbps` / `IPv4` / 起播 `667ms` / 速度 `3067 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `5.01 Mbps` / `IPv4` / 起播 `912ms` / 速度 `2896 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `656ms` / 速度 `2920 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.55 Mbps` / `IPv4` / 起播 `558ms` / 速度 `3654 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `2.35 Mbps` / `IPv4` / 起播 `711ms` / 速度 `2797 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `1033ms` / 速度 `2774 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `689ms` / 速度 `2903 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.56 Mbps` / `IPv4` / 起播 `400ms` / 速度 `2561 KB/s` (`suxuang-ipv4`)
- **港台电视32** — `1920x1080` / `5.21 Mbps` / `IPv4` / 起播 `364ms` / 速度 `2712 KB/s` (`suxuang-ipv4`)
- **TVBS亚洲** — `1920x1080` / `2.69 Mbps` / `IPv4` / 起播 `309ms` / 速度 `2715 KB/s` (`ChinaIPTV`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `858ms` / 速度 `295 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `855ms` / 速度 `272 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.22 Mbps` / `IPv4` / 起播 `272ms` / 速度 `1771 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `862ms` / 速度 `294 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.20 Mbps` / `IPv4` / 起播 `259ms` / 速度 `2182 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.19 Mbps` / `IPv4` / 起播 `257ms` / 速度 `1846 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.25 Mbps` / `IPv4` / 起播 `1479ms` / 速度 `357 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `625ms` / 速度 `3931 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.80 Mbps` / `IPv4` / 起播 `791ms` / 速度 `3620 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.88 Mbps` / `IPv4` / 起播 `951ms` / 速度 `2824 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `812ms` / 速度 `3460 KB/s` (`suxuang-ipv4`)

### HBO频道 (16)
- **HBO Asia** — `720P` / `IPv4` / 起播 `708ms` / 速度 `244 KB/s` (`iptv-org-index`)
- **HBO Family Latin America** — `1920x1080` / `2.91 Mbps` / `IPv4` / 起播 `501ms` / 速度 `1307 KB/s` (`iptv-org-index`)
- **HBO Family Latin America HD** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `1467ms` / 速度 `1211 KB/s` (`iptv-org-index`)
- **HBO Signature Latin America** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `1184ms` / 速度 `1239 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.20 Mbps` / `IPv4` / 起播 `658ms` / 速度 `871 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.13 Mbps` / `IPv4` / 起播 `810ms` / 速度 `783 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.58 Mbps` / `IPv4` / 起播 `554ms` / 速度 `1261 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `700ms` / 速度 `630 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.13 Mbps` / `IPv4` / 起播 `817ms` / 速度 `748 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `680ms` / 速度 `868 KB/s` (`iptv-org-index`)
- **HBO Comedy** — `1920x1080` / `5.81 Mbps` / `IPv4` / 起播 `861ms` / 速度 `891 KB/s` (`iptv-org-index`)
- **HBO Latin America** — `1920x1080` / `3.02 Mbps` / `IPv4` / 起播 `1334ms` / 速度 `1242 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.78 Mbps` / `IPv4` / 起播 `970ms` / 速度 `1627 KB/s` (`iptv-org-index`)
- **HBO Pop Latin America** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `1247ms` / 速度 `1058 KB/s` (`iptv-org-index`)
- **HBO Xtreme Latin America** — `1920x1080` / `3.42 Mbps` / `IPv4` / 起播 `1336ms` / 速度 `1245 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `3.18 Mbps` / `IPv4` / 起播 `1295ms` / 速度 `1434 KB/s` (`iptv-org-index`)

### BBC频道 (16)
- **BBC Drama** — `1920x1080` / `4.55 Mbps` / `IPv4` / 起播 `478ms` / 速度 `1886 KB/s` (`Free-TV-IPTV`)
- **BBC Drama US** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `350ms` / 速度 `5482 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.25 Mbps` / `IPv4` / 起播 `399ms` / 速度 `4063 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `679ms` / 速度 `878 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.69 Mbps` / `IPv4` / 起播 `671ms` / 速度 `878 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.64 Mbps` / `IPv4` / 起播 `1017ms` / 速度 `6595 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.16 Mbps` / `IPv4` / 起播 `670ms` / 速度 `734 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.24 Mbps` / `IPv4` / 起播 `430ms` / 速度 `2489 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.25 Mbps` / `IPv4` / 起播 `456ms` / 速度 `2480 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.31 Mbps` / `IPv4` / 起播 `400ms` / 速度 `1817 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `4.96 Mbps` / `IPv4` / 起播 `359ms` / 速度 `4465 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `2.70 Mbps` / `IPv4` / 起播 `924ms` / 速度 `681 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.39 Mbps` / `IPv4` / 起播 `1530ms` / 速度 `949 KB/s` (`iptv-org-index`)
- **BBC One** — `1280x720` / `5.38 Mbps` / `IPv4` / 起播 `2037ms` / 速度 `948 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.42 Mbps` / `IPv4` / 起播 `1019ms` / 速度 `6611 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.79 Mbps` / `IPv4` / 起播 `1237ms` / 速度 `933 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (60)
- **ABC News** — `1280x720` / `3.33 Mbps` / `IPv4` / 起播 `2575ms` / 速度 `599 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `2.81 Mbps` / `IPv4` / 起播 `688ms` / 速度 `4130 KB/s` (`iptv-org-index`)
- **ABC News Live** — `1920x1080` / `5.60 Mbps` / `IPv4` / 起播 `473ms` / 速度 `2527 KB/s` (`suxuang-ipv6`)
- **ABC News Live 1** — `1920x1080` / `4.94 Mbps` / `IPv4` / 起播 `838ms` / 速度 `4894 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `5.94 Mbps` / `IPv4` / 起播 `325ms` / 速度 `5401 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.31 Mbps` / `IPv4` / 起播 `834ms` / 速度 `2341 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.85 Mbps` / `IPv4` / 起播 `1175ms` / 速度 `3128 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.26 Mbps` / `IPv4` / 起播 `360ms` / 速度 `4619 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `2.36 Mbps` / `IPv4` / 起播 `1169ms` / 速度 `1153 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `1.66 Mbps` / `IPv4` / 起播 `2636ms` / 速度 `1074 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `4.78 Mbps` / `IPv4` / 起播 `470ms` / 速度 `3311 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `5.04 Mbps` / `IPv4` / 起播 `554ms` / 速度 `1565 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1920x1080` / `4.81 Mbps` / `IPv4` / 起播 `323ms` / 速度 `2648 KB/s` (`iptv-org-index`)
- **Bloomberg TV +** — `3840x2160` / `10.56 Mbps` / `IPv4` / 起播 `448ms` / 速度 `2698 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.67 Mbps` / `IPv4` / 起播 `1428ms` / 速度 `3901 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `5.19 Mbps` / `IPv4` / 起播 `378ms` / 速度 `4588 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `4.08 Mbps` / `IPv4` / 起播 `1576ms` / 速度 `1522 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `0.78 Mbps` / `IPv4` / 起播 `385ms` / 速度 `4670 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `5.03 Mbps` / `IPv4` / 起播 `185ms` / 速度 `4721 KB/s` (`suxuang-ipv6`)
- **CNA International** — `1920x1080` / `5.26 Mbps` / `IPv4` / 起播 `3914ms` / 速度 `567 KB/s` (`iptv-org-index`)
- **CNBC Europe** — `1920x1080` / `4.17 Mbps` / `IPv4` / 起播 `411ms` / 速度 `2125 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `796ms` / 速度 `5144 KB/s` (`iptv-org-index`)
- **CNBC-e** — `1920x1080` / `1.46 Mbps` / `IPv4` / 起播 `3802ms` / 速度 `749 KB/s` (`iptv-org-index`)
- **CNN** — `1920x1080` / `0.99 Mbps` / `IPv4` / 起播 `1037ms` / 速度 `479 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `563ms` / 速度 `1875 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.40 Mbps` / `IPv4` / 起播 `560ms` / 速度 `2251 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.29 Mbps` / `IPv4` / 起播 `724ms` / 速度 `2586 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.13 Mbps` / `IPv4` / 起播 `379ms` / 速度 `2961 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `4.60 Mbps` / `IPv4` / 起播 `401ms` / 速度 `3094 KB/s` (`Free-TV-IPTV`)
- **DW English** — `1920x1080` / `5.24 Mbps` / `IPv4` / 起播 `370ms` / 速度 `4029 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `6.46 Mbps` / `IPv4` / 起播 `608ms` / 速度 `1590 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (Norway)** — `1920x1080` / `3.71 Mbps` / `IPv4` / 起播 `904ms` / 速度 `819 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.97 Mbps` / `IPv4` / 起播 `804ms` / 速度 `939 KB/s` (`iptv-org-index`)
- **Discovery Channel Southeast Asia** — `720P` / `IPv4` / 起播 `1022ms` / 速度 `248 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `2.61 Mbps` / `IPv4` / 起播 `1603ms` / 速度 `386 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.49 Mbps` / `IPv4` / 起播 `1172ms` / 速度 `1073 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `3.82 Mbps` / `IPv4` / 起播 `1093ms` / 速度 `713 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.25 Mbps` / `IPv4` / 起播 `281ms` / 速度 `4362 KB/s` (`Free-TV-IPTV`)
- **Fox Soul** — `1920x1080` / `5.29 Mbps` / `IPv4` / 起播 `262ms` / 速度 `4074 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1920x1080` / `3.84 Mbps` / `IPv4` / 起播 `852ms` / 速度 `849 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `8.37 Mbps` / `IPv4` / 起播 `333ms` / 速度 `1997 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `1.04 Mbps` / `IPv4` / 起播 `430ms` / 速度 `3683 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.14 Mbps` / `IPv4` / 起播 `684ms` / 速度 `1548 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `5.24 Mbps` / `IPv4` / 起播 `381ms` / 速度 `5061 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `766ms` / 速度 `6371 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `3.33 Mbps` / `IPv4` / 起播 `458ms` / 速度 `3060 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `346ms` / 速度 `2664 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `621ms` / 速度 `3500 KB/s` (`Free-TV-IPTV`)
- **National Geographic (Sweden)** — `1280x720` / `2.65 Mbps` / `IPv4` / 起播 `843ms` / 速度 `873 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `1.90 Mbps` / `IPv4` / 起播 `324ms` / 速度 `5442 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.35 Mbps` / `IPv4` / 起播 `339ms` / 速度 `3769 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `1.69 Mbps` / `IPv4` / 起播 `372ms` / 速度 `5260 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `2.85 Mbps` / `IPv4` / 起播 `308ms` / 速度 `5905 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `3.15 Mbps` / `IPv4` / 起播 `293ms` / 速度 `3690 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `458ms` / 速度 `2527 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `341ms` / 速度 `5675 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `2.52 Mbps` / `IPv4` / 起播 `441ms` / 速度 `1804 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.77 Mbps` / `IPv4` / 起播 `734ms` / 速度 `1539 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `466ms` / 速度 `2227 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `4.46 Mbps` / `IPv4` / 起播 `1338ms` / 速度 `1273 KB/s` (`Free-TV-IPTV`)

### 日本频道 (7)
- **Animax Asia India** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `1492ms` / 速度 `589 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `11.49 Mbps` / `IPv4` / 起播 `1655ms` / 速度 `2869 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `0.79 Mbps` / `IPv4` / 起播 `1832ms` / 速度 `1266 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `4.07 Mbps` / `IPv4` / 起播 `2766ms` / 速度 `480 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `17.26 Mbps` / `IPv4` / 起播 `1279ms` / 速度 `3295 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.69 Mbps` / `IPv4` / 起播 `1193ms` / 速度 `744 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `16.19 Mbps` / `IPv4` / 起播 `1333ms` / 速度 `2859 KB/s` (`iptv-org-jp`)

### 韩国频道 (16)
- **Arirang TV** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `966ms` / 速度 `3059 KB/s` (`Free-TV-IPTV`)
- **Arirang UN** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `2113ms` / 速度 `657 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.21 Mbps` / `IPv4` / 起播 `1672ms` / 速度 `536 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.51 Mbps` / `IPv4` / 起播 `762ms` / 速度 `2579 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.91 Mbps` / `IPv4` / 起播 `759ms` / 速度 `2658 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `9.92 Mbps` / `IPv4` / 起播 `1558ms` / 速度 `1655 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `9.91 Mbps` / `IPv4` / 起播 `1476ms` / 速度 `1383 KB/s` (`iptv-org-index`)
- **Gugbang TV** — `1920x1080` / `4.26 Mbps` / `IPv4` / 起播 `2078ms` / 速度 `359 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.73 Mbps` / `IPv4` / 起播 `1518ms` / 速度 `950 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `4.01 Mbps` / `IPv4` / 起播 `1466ms` / 速度 `360 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.10 Mbps` / `IPv4` / 起播 `1724ms` / 速度 `536 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.68 Mbps` / `IPv4` / 起播 `674ms` / 速度 `1618 KB/s` (`iptv-org-kr`)
- **TBS TV** — `1920x1080` / `4.99 Mbps` / `IPv4` / 起播 `4187ms` / 速度 `743 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `3.49 Mbps` / `IPv4` / 起播 `2786ms` / 速度 `583 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.24 Mbps` / `IPv4` / 起播 `2327ms` / 速度 `571 KB/s` (`iptv-org-kr`)
- **WBC TV** — `1920x1080` / `2.66 Mbps` / `IPv4` / 起播 `3908ms` / 速度 `1073 KB/s` (`iptv-org-kr`)
