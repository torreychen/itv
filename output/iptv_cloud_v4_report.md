# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-24 22:40:31`
- **耗时**: `133.1s`
- **真播 + 清晰度通过率**: `469 / 1796` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 28 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5+、CCTV6、CCTV7 等 (28 个) |
| 全国卫视 | 37 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (37 个) |
| 河北地方 | 5 | 河北4K、邯郸新闻、邯郸科技教育、邯郸公共频道、邢台综合 |
| 港台频道 | 22 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (22 个) |
| HBO频道 | 7 | HBO Asia、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO (Czech Republic)、HBO Comedy |
| BBC频道 | 20 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth Middle East、BBC Earth US 等 (20 个) |
| 欧美新闻财经 | 62 | ABC News、ABC News (Australia)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg 等 (62 个) |
| 日本频道 | 7 | Animax Asia India、NHK General TV、NHK World-Japan、Sakuranbo TV、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 18 | ABN、Arirang TV、Arirang TV Korea、Arirang TV UN、Arirang World、EBS Cinema、EBS Musika、EbS 等 (18 个) |

## 淘汰原因统计

- `URLError`: 504 条
- `HTTP 403`: 146 条
- `HTTP 404`: 123 条
- `low bitrate N`: 116 条
- `SD N`: 97 条
- `TimeoutError`: 70 条
- `slow speed N`: 62 条
- `HTML page`: 61 条
- `HTTP 500`: 41 条
- `VOD/loop playlist`: 14 条
- `slow startup N`: 9 条
- `HTTP 502`: 9 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 48 |
| 备用源 · 移动IPv6 | 3 |
| 备用源 · 国内公网(vbskycn) | 8 |
| 备用源 · 国内公网(suxuang) | 6 |
| 备用源 · 国内公网(ChinaIPTV) | 3 |
| 备用源 · 国内公网(Guovin) | 33 |
| 备用源 · 海外官方(Free-TV) | 12 |
| 备用源 · 海外(iptv-org) | 6 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (28)
- **CCTV1** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `153ms` / 速度 `6658 KB/s` (`Guovin-iptv-api`)
- **CCTV2** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `3520ms` / 速度 `402 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `2.08 Mbps` / `IPv4` / 起播 `139ms` / 速度 `6007 KB/s` (`Guovin-iptv-api`)
- **CCTV4** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `143ms` / 速度 `6271 KB/s` (`Guovin-iptv-api`)
- **CCTV4K** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `175ms` / 速度 `6452 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `130ms` / 速度 `5510 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `10.36 Mbps` / `IPv4` / 起播 `1204ms` / 速度 `376 KB/s` (`best-fan-all`)
- **CCTV7** — `1920x1080` / `10.40 Mbps` / `IPv4` / 起播 `1274ms` / 速度 `348 KB/s` (`best-fan-all`)
- **CCTV8** — `1920x1080` / `4.11 Mbps` / `IPv4` / 起播 `151ms` / 速度 `6829 KB/s` (`Guovin-iptv-api`)
- **CCTV8K** — `1920x1080` / `4.22 Mbps` / `IPv4` / 起播 `130ms` / 速度 `5501 KB/s` (`iptv-org-index`)
- **CCTV9** — `1920x1080` / `3.57 Mbps` / `IPv4` / 起播 `133ms` / 速度 `5532 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `135ms` / 速度 `6754 KB/s` (`Guovin-iptv-api`)
- **CCTV11** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `153ms` / 速度 `5547 KB/s` (`Guovin-iptv-api`)
- **CCTV12** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1356ms` / 速度 `384 KB/s` (`best-fan-all`)
- **CCTV13** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `148ms` / 速度 `6085 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `164ms` / 速度 `5275 KB/s` (`Guovin-iptv-api`)
- **CCTV15** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `124ms` / 速度 `6656 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `10.27 Mbps` / `IPv4` / 起播 `1287ms` / 速度 `456 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `10.25 Mbps` / `IPv4` / 起播 `1108ms` / 速度 `324 KB/s` (`best-fan-all`)
- **CCTV世界地理** — `1920x1080` / `8.81 Mbps` / `IPv4` / 起播 `1296ms` / 速度 `274 KB/s` (`suxuang-ipv6`)
- **CCTV女性时尚** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1321ms` / 速度 `240 KB/s` (`suxuang-ipv6`)
- **CGTN** — `1920x1080` / `5.31 Mbps` / `IPv4` / 起播 `453ms` / 速度 `3427 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.04 Mbps` / `IPv4` / 起播 `655ms` / 速度 `3865 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.26 Mbps` / `IPv4` / 起播 `644ms` / 速度 `4664 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.24 Mbps` / `IPv4` / 起播 `1116ms` / 速度 `4283 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `599ms` / 速度 `1966 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.31 Mbps` / `IPv4` / 起播 `547ms` / 速度 `4191 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `3.91 Mbps` / `IPv4` / 起播 `444ms` / 速度 `3756 KB/s` (`iptv-org-index`)

### 全国卫视 (37)
- **北京卫视** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `154ms` / 速度 `7039 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `8.57 Mbps` / `IPv4` / 起播 `1257ms` / 速度 `353 KB/s` (`best-fan-all`)
- **浙江卫视** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1319ms` / 速度 `405 KB/s` (`best-fan-all`)
- **江苏卫视** — `1920x1080` / `3.16 Mbps` / `IPv4` / 起播 `167ms` / 速度 `6650 KB/s` (`Guovin-iptv-api`)
- **东方卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1354ms` / 速度 `466 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `169ms` / 速度 `6159 KB/s` (`Guovin-iptv-api`)
- **广东卫视** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `151ms` / 速度 `6439 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `10.40 Mbps` / `IPv4` / 起播 `1241ms` / 速度 `346 KB/s` (`best-fan-all`)
- **河北卫视** — `3840x2160` / `7.43 Mbps` / `IPv4` / 起播 `1518ms` / 速度 `407 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `8.01 Mbps` / `IPv4` / 起播 `1242ms` / 速度 `387 KB/s` (`best-fan-all`)
- **安徽卫视** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `163ms` / 速度 `6122 KB/s` (`best-fan-all`)
- **湖北卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1329ms` / 速度 `528 KB/s` (`best-fan-all`)
- **黑龙江卫视** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `150ms` / 速度 `4658 KB/s` (`best-fan-all`)
- **辽宁卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `123ms` / 速度 `6417 KB/s` (`best-fan-all`)
- **四川卫视** — `1920x1080` / `10.31 Mbps` / `IPv4` / 起播 `1208ms` / 速度 `369 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `10.32 Mbps` / `IPv4` / 起播 `1227ms` / 速度 `347 KB/s` (`best-fan-all`)
- **江西卫视** — `1920x1080` / `3.25 Mbps` / `IPv4` / 起播 `124ms` / 速度 `5546 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `3.42 Mbps` / `IPv4` / 起播 `130ms` / 速度 `4686 KB/s` (`Guovin-iptv-api`)
- **东南卫视** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `153ms` / 速度 `6059 KB/s` (`Guovin-iptv-api`)
- **云南卫视** — `1920x1080` / `3.47 Mbps` / `IPv4` / 起播 `131ms` / 速度 `6195 KB/s` (`Guovin-iptv-api`)
- **贵州卫视** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `122ms` / 速度 `5688 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `112ms` / 速度 `5873 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `3.07 Mbps` / `IPv4` / 起播 `152ms` / 速度 `6034 KB/s` (`Guovin-iptv-api`)
- **陕西卫视** — `1920x1080` / `2.94 Mbps` / `IPv4` / 起播 `136ms` / 速度 `5425 KB/s` (`best-fan-all`)
- **吉林卫视** — `1920x1080` / `9.50 Mbps` / `IPv4` / 起播 `1097ms` / 速度 `408 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `3.15 Mbps` / `IPv4` / 起播 `159ms` / 速度 `6175 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `2.93 Mbps` / `IPv4` / 起播 `142ms` / 速度 `6601 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `9.50 Mbps` / `IPv4` / 起播 `1081ms` / 速度 `409 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `169ms` / 速度 `6531 KB/s` (`best-fan-all`)
- **新疆卫视** — `1920x1080` / `3.82 Mbps` / `IPv4` / 起播 `159ms` / 速度 `6976 KB/s` (`Guovin-iptv-api`)
- **西藏卫视** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `111ms` / 速度 `5950 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.31 Mbps` / `IPv4` / 起播 `1658ms` / 速度 `392 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `116ms` / 速度 `6184 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `4.07 Mbps` / `IPv4` / 起播 `138ms` / 速度 `5555 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `180ms` / 速度 `5634 KB/s` (`Guovin-iptv-api`)
- **延边卫视** — `1920x1080` / `1.87 Mbps` / `IPv4` / 起播 `3285ms` / 速度 `3258 KB/s` (`best-fan-all`)
- **金鹰卡通** — `720P` / `3.74 Mbps` / `IPv4` / 起播 `1370ms` / 速度 `310 KB/s` (`best-fan-all`)

### 河北地方 (5)
- **河北4K** — `3840x2160` / `7.66 Mbps` / `IPv4` / 起播 `1712ms` / 速度 `483 KB/s` (`suxuang-ipv4`)
- **邯郸新闻** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `2672ms` / 速度 `496 KB/s` (`vbskycn-ipv4`)
- **邯郸科技教育** — `1920x1080` / `1.75 Mbps` / `IPv4` / 起播 `2673ms` / 速度 `514 KB/s` (`vbskycn-ipv4`)
- **邯郸公共频道** — `1920x1080` / `2.87 Mbps` / `IPv4` / 起播 `2720ms` / 速度 `495 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.96 Mbps` / `IPv4` / 起播 `1286ms` / 速度 `385 KB/s` (`suxuang-ipv4`)

### 港台频道 (22)
- **TVB翡翠台** — `3840x2160` / `15.54 Mbps` / `IPv4` / 起播 `465ms` / 速度 `5688 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `2.23 Mbps` / `IPv4` / 起播 `513ms` / 速度 `2692 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `4.99 Mbps` / `IPv4` / 起播 `2723ms` / 速度 `3288 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `3.84 Mbps` / `IPv4` / 起播 `299ms` / 速度 `6034 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.53 Mbps` / `IPv4` / 起播 `260ms` / 速度 `6514 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `1.79 Mbps` / `IPv4` / 起播 `256ms` / 速度 `4582 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.65 Mbps` / `IPv4` / 起播 `611ms` / 速度 `3552 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `325ms` / 速度 `4903 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.69 Mbps` / `IPv4` / 起播 `446ms` / 速度 `5706 KB/s` (`suxuang-ipv6`)
- **港台电视32** — `1920x1080` / `5.89 Mbps` / `IPv4` / 起播 `259ms` / 速度 `3931 KB/s` (`suxuang-ipv4`)
- **TVBS亚洲** — `1920x1080` / `2.60 Mbps` / `IPv4` / 起播 `215ms` / 速度 `2144 KB/s` (`Guovin-iptv-api`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `1037ms` / 速度 `345 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `867ms` / 速度 `270 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.18 Mbps` / `IPv4` / 起播 `233ms` / 速度 `2165 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `859ms` / 速度 `298 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.16 Mbps` / `IPv4` / 起播 `216ms` / 速度 `2689 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.16 Mbps` / `IPv4` / 起播 `223ms` / 速度 `2746 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.32 Mbps` / `IPv4` / 起播 `1533ms` / 速度 `254 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.65 Mbps` / `IPv4` / 起播 `242ms` / 速度 `5246 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.89 Mbps` / `IPv4` / 起播 `417ms` / 速度 `3075 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.77 Mbps` / `IPv4` / 起播 `590ms` / 速度 `2373 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.17 Mbps` / `IPv4` / 起播 `286ms` / 速度 `4522 KB/s` (`suxuang-ipv4`)

### HBO频道 (7)
- **HBO Asia** — `720P` / `IPv4` / 起播 `859ms` / 速度 `236 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `703ms` / 速度 `838 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.07 Mbps` / `IPv4` / 起播 `819ms` / 速度 `787 KB/s` (`Free-TV-IPTV`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.27 Mbps` / `IPv4` / 起播 `679ms` / 速度 `643 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.16 Mbps` / `IPv4` / 起播 `806ms` / 速度 `800 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `687ms` / 速度 `621 KB/s` (`iptv-org-index`)
- **HBO Comedy** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `849ms` / 速度 `892 KB/s` (`iptv-org-index`)

### BBC频道 (20)
- **BBC America** — `1920x1080` / `1.74 Mbps` / `IPv4` / 起播 `313ms` / 速度 `2072 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `233ms` / 速度 `3772 KB/s` (`iptv-org-index`)
- **BBC Drama US** — `1920x1080` / `4.14 Mbps` / `IPv4` / 起播 `734ms` / 速度 `3500 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.52 Mbps` / `IPv4` / 起播 `429ms` / 速度 `3741 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.25 Mbps` / `IPv4` / 起播 `657ms` / 速度 `896 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.79 Mbps` / `IPv4` / 起播 `657ms` / 速度 `792 KB/s` (`iptv-org-index`)
- **BBC Earth Middle East** — `1920x1080` / `7.31 Mbps` / `IPv4` / 起播 `944ms` / 速度 `871 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.58 Mbps` / `IPv4` / 起播 `947ms` / 速度 `1120 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.17 Mbps` / `IPv4` / 起播 `666ms` / 速度 `895 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.38 Mbps` / `IPv4` / 起播 `490ms` / 速度 `2592 KB/s` (`iptv-org-index`)
- **BBC Four** — `1280x720` / `5.37 Mbps` / `IPv4` / 起播 `2162ms` / 速度 `1010 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.34 Mbps` / `IPv4` / 起播 `532ms` / 速度 `1197 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.53 Mbps` / `IPv4` / 起播 `603ms` / 速度 `1724 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.52 Mbps` / `IPv4` / 起播 `355ms` / 速度 `4282 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `980ms` / 速度 `646 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `2.92 Mbps` / `IPv4` / 起播 `332ms` / 速度 `2112 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.45 Mbps` / `IPv4` / 起播 `1418ms` / 速度 `952 KB/s` (`iptv-org-index`)
- **BBC One** — `1280x720` / `5.30 Mbps` / `IPv4` / 起播 `1789ms` / 速度 `969 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.50 Mbps` / `IPv4` / 起播 `1202ms` / 速度 `3326 KB/s` (`iptv-org-index`)
- **CBBC** — `720P` / `IPv4` / 起播 `325ms` / 速度 `467 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (62)
- **ABC News** — `1280x720` / `2.18 Mbps` / `IPv4` / 起播 `1210ms` / 速度 `3354 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `1.67 Mbps` / `IPv4` / 起播 `975ms` / 速度 `3352 KB/s` (`iptv-org-index`)
- **ABC News Live** — `720P` / `0.78 Mbps` / `IPv4` / 起播 `1180ms` / 速度 `6967 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `5.03 Mbps` / `IPv4` / 起播 `652ms` / 速度 `3220 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.47 Mbps` / `IPv4` / 起播 `393ms` / 速度 `4775 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.33 Mbps` / `IPv4` / 起播 `656ms` / 速度 `5316 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.89 Mbps` / `IPv4` / 起播 `889ms` / 速度 `5123 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.18 Mbps` / `IPv4` / 起播 `506ms` / 速度 `3085 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.66 Mbps` / `IPv4` / 起播 `539ms` / 速度 `4038 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `2.42 Mbps` / `IPv4` / 起播 `420ms` / 速度 `4410 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `5.54 Mbps` / `IPv4` / 起播 `625ms` / 速度 `1368 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1920x1080` / `2.90 Mbps` / `IPv4` / 起播 `359ms` / 速度 `759 KB/s` (`iptv-org-index`)
- **Bloomberg TV +** — `3840x2160` / `10.21 Mbps` / `IPv4` / 起播 `466ms` / 速度 `2805 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.28 Mbps` / `IPv4` / 起播 `611ms` / 速度 `4005 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `428ms` / 速度 `3588 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `2.57 Mbps` / `IPv4` / 起播 `708ms` / 速度 `1869 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.46 Mbps` / `IPv4` / 起播 `1047ms` / 速度 `3195 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `5.40 Mbps` / `IPv4` / 起播 `194ms` / 速度 `3666 KB/s` (`suxuang-ipv6`)
- **CNBC Europe** — `1920x1080` / `4.34 Mbps` / `IPv4` / 起播 `443ms` / 速度 `2158 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `555ms` / 速度 `3507 KB/s` (`iptv-org-index`)
- **CNBC-e** — `1920x1080` / `1.93 Mbps` / `IPv4` / 起播 `2622ms` / 速度 `790 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.37 Mbps` / `IPv4` / 起播 `736ms` / 速度 `1577 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.49 Mbps` / `IPv4` / 起播 `965ms` / 速度 `2433 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `977ms` / 速度 `6520 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.59 Mbps` / `IPv4` / 起播 `405ms` / 速度 `3128 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `7.88 Mbps` / `IPv4` / 起播 `1115ms` / 速度 `1401 KB/s` (`iptv-org-index`)
- **DW English** — `1920x1080` / `4.94 Mbps` / `IPv4` / 起播 `872ms` / 速度 `4428 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `5.17 Mbps` / `IPv4` / 起播 `502ms` / 速度 `3234 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (France)** — `1920x1080` / `4.97 Mbps` / `IPv4` / 起播 `858ms` / 速度 `863 KB/s` (`iptv-org-index`)
- **Discovery Channel (India)** — `1920x1080` / `1.57 Mbps` / `IPv4` / 起播 `1686ms` / 速度 `335 KB/s` (`iptv-org-index`)
- **Discovery Channel (Norway)** — `1280x720` / `2.02 Mbps` / `IPv4` / 起播 `830ms` / 速度 `858 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.89 Mbps` / `IPv4` / 起播 `807ms` / 速度 `793 KB/s` (`iptv-org-index`)
- **Discovery Channel Southeast Asia** — `720P` / `IPv4` / 起播 `985ms` / 速度 `240 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `8.55 Mbps` / `IPv4` / 起播 `333ms` / 速度 `1978 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `2.16 Mbps` / `IPv4` / 起播 `1579ms` / 速度 `488 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.59 Mbps` / `IPv4` / 起播 `1210ms` / 速度 `1050 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `2.53 Mbps` / `IPv4` / 起播 `1119ms` / 速度 `667 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.52 Mbps` / `IPv4` / 起播 `307ms` / 速度 `3619 KB/s` (`Free-TV-IPTV`)
- **Fox News International** — `1920x1080` / `4.80 Mbps` / `IPv4` / 起播 `508ms` / 速度 `1353 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `4.96 Mbps` / `IPv4` / 起播 `373ms` / 速度 `3855 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `2.78 Mbps` / `IPv4` / 起播 `845ms` / 速度 `849 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `4.67 Mbps` / `IPv4` / 起播 `449ms` / 速度 `3919 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.00 Mbps` / `IPv4` / 起播 `623ms` / 速度 `1372 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `5.06 Mbps` / `IPv4` / 起播 `328ms` / 速度 `5287 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.03 Mbps` / `IPv4` / 起播 `764ms` / 速度 `6453 KB/s` (`iptv-org-index`)
- **Investigation Discovery Europe** — `1280x720` / `3.28 Mbps` / `IPv4` / 起播 `867ms` / 速度 `901 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.11 Mbps` / `IPv4` / 起播 `490ms` / 速度 `3874 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.73 Mbps` / `IPv4` / 起播 `388ms` / 速度 `2178 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.73 Mbps` / `IPv4` / 起播 `398ms` / 速度 `2504 KB/s` (`Free-TV-IPTV`)
- **National Geographic (Sweden)** — `1920x1080` / `5.34 Mbps` / `IPv4` / 起播 `867ms` / 速度 `893 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `2.66 Mbps` / `IPv4` / 起播 `326ms` / 速度 `1995 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `3.74 Mbps` / `IPv4` / 起播 `384ms` / 速度 `4074 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.00 Mbps` / `IPv4` / 起播 `354ms` / 速度 `4976 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `1.86 Mbps` / `IPv4` / 起播 `415ms` / 速度 `4574 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `2.71 Mbps` / `IPv4` / 起播 `318ms` / 速度 `3958 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `2.76 Mbps` / `IPv4` / 起播 `290ms` / 速度 `3997 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.35 Mbps` / `IPv4` / 起播 `401ms` / 速度 `6267 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.02 Mbps` / `IPv4` / 起播 `323ms` / 速度 `5528 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.59 Mbps` / `IPv4` / 起播 `375ms` / 速度 `3289 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.22 Mbps` / `IPv4` / 起播 `870ms` / 速度 `1211 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.53 Mbps` / `IPv4` / 起播 `558ms` / 速度 `2140 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `3.58 Mbps` / `IPv4` / 起播 `669ms` / 速度 `4076 KB/s` (`Free-TV-IPTV`)

### 日本频道 (7)
- **Animax Asia India** — `1920x1080` / `4.68 Mbps` / `IPv4` / 起播 `557ms` / 速度 `1368 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.46 Mbps` / `IPv4` / 起播 `1342ms` / 速度 `6271 KB/s` (`iptv-org-jp`)
- **NHK World-Japan** — `1920x1080` / `4.10 Mbps` / `IPv4` / 起播 `2500ms` / 速度 `471 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `17.25 Mbps` / `IPv4` / 起播 `1311ms` / 速度 `6432 KB/s` (`iptv-org-jp`)
- **TV-U Yamagata** — `1440x1080` / `16.27 Mbps` / `IPv4` / 起播 `969ms` / 速度 `875 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.79 Mbps` / `IPv4` / 起播 `866ms` / 速度 `6790 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `16.14 Mbps` / `IPv4` / 起播 `1023ms` / 速度 `1528 KB/s` (`iptv-org-jp`)

### 韩国频道 (18)
- **ABN** — `1280x720` / `1.27 Mbps` / `IPv4` / 起播 `2199ms` / 速度 `757 KB/s` (`iptv-org-kr`)
- **Arirang TV** — `1920x1080` / `3.98 Mbps` / `IPv4` / 起播 `440ms` / 速度 `4665 KB/s` (`suxuang-ipv6`)
- **Arirang TV Korea** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `2347ms` / 速度 `636 KB/s` (`iptv-org-kr`)
- **Arirang TV UN** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `2964ms` / 速度 `378 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.50 Mbps` / `IPv4` / 起播 `1289ms` / 速度 `558 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.42 Mbps` / `IPv4` / 起播 `712ms` / 速度 `2445 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.66 Mbps` / `IPv4` / 起播 `708ms` / 速度 `2374 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `10.31 Mbps` / `IPv4` / 起播 `967ms` / 速度 `4647 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `10.04 Mbps` / `IPv4` / 起播 `1567ms` / 速度 `1427 KB/s` (`iptv-org-index`)
- **Gugbang TV** — `1920x1080` / `4.29 Mbps` / `IPv4` / 起播 `2100ms` / 速度 `433 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.21 Mbps` / `IPv4` / 起播 `1506ms` / 速度 `937 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `4.21 Mbps` / `IPv4` / 起播 `1473ms` / 速度 `440 KB/s` (`iptv-org-kr`)
- **KTV (South Korea)** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `4024ms` / 速度 `714 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.22 Mbps` / `IPv4` / 起播 `1659ms` / 速度 `564 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.70 Mbps` / `IPv4` / 起播 `740ms` / 速度 `6259 KB/s` (`iptv-org-kr`)
- **TBS TV** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `2730ms` / 速度 `757 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `3.78 Mbps` / `IPv4` / 起播 `2373ms` / 速度 `611 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.20 Mbps` / `IPv4` / 起播 `2619ms` / 速度 `582 KB/s` (`iptv-org-kr`)
