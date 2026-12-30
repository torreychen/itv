# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-30 13:58:12`
- **耗时**: `151.5s`
- **真播 + 清晰度通过率**: `487 / 1791` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 27 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (27 个) |
| 全国卫视 | 38 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (38 个) |
| 河北地方 | 6 | 河北农民、邯郸新闻、邯郸科技教育、邢台生活、邢台综合、邯郸公共 |
| 港台频道 | 21 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、HOY TV、凤凰中文、凤凰资讯、港台电视31 等 (21 个) |
| HBO频道 | 9 | HBO Family Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO (Czech Republic) 等 (9 个) |
| BBC频道 | 19 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth US、BBC First Turkiye 等 (19 个) |
| 欧美新闻财经 | 61 | ABC News、ABC News (Australia)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg 等 (61 个) |
| 日本频道 | 8 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、Sakuranbo TV、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 16 | Arirang TV、Arirang TV Korea、Arirang TV UN、Arirang World、EBS Cinema、EBS Musika、EbS、EbS+ 等 (16 个) |

## 淘汰原因统计

- `URLError`: 493 条
- `HTTP 404`: 122 条
- `HTTP 403`: 95 条
- `slow speed N`: 91 条
- `TimeoutError`: 85 条
- `slow startup N`: 72 条
- `HTML page`: 62 条
- `SD N`: 61 条
- `HTTP 429`: 50 条
- `HTTP 500`: 41 条
- `low bitrate N`: 25 条
- `VOD/loop playlist`: 15 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 46 |
| 备用源 · 移动IPv6 | 4 |
| 备用源 · 国内公网(vbskycn) | 4 |
| 备用源 · 国内公网(suxuang) | 8 |
| 备用源 · 国内公网(ChinaIPTV) | 3 |
| 备用源 · 国内公网(Guovin) | 42 |
| 备用源 · 海外官方(Free-TV) | 12 |
| 备用源 · 海外(iptv-org) | 5 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (27)
- **CCTV1** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `237ms` / 速度 `3085 KB/s` (`best-fan-all`)
- **CCTV2** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `3376ms` / 速度 `278 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `235ms` / 速度 `2965 KB/s` (`best-fan-all`)
- **CCTV4** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `238ms` / 速度 `3274 KB/s` (`Guovin-iptv-api`)
- **CCTV4K** — `4K` / `33.58 Mbps` / `IPv4` / 起播 `2289ms` / 速度 `273 KB/s` (`vbskycn-ipv4`)
- **CCTV5** — `1920x1080` / `8.61 Mbps` / `IPv4` / 起播 `287ms` / 速度 `3066 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1068ms` / 速度 `527 KB/s` (`Guovin-iptv-api`)
- **CCTV6** — `1920x1080` / `2.73 Mbps` / `IPv4` / 起播 `240ms` / 速度 `2984 KB/s` (`Guovin-iptv-api`)
- **CCTV7** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `234ms` / 速度 `2954 KB/s` (`Guovin-iptv-api`)
- **CCTV8** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `297ms` / 速度 `2947 KB/s` (`Guovin-iptv-api`)
- **CCTV8K** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `236ms` / 速度 `3034 KB/s` (`iptv-org-index`)
- **CCTV9** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `246ms` / 速度 `3123 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `3.25 Mbps` / `IPv4` / 起播 `241ms` / 速度 `3195 KB/s` (`Guovin-iptv-api`)
- **CCTV11** — `1920x1080` / `8.93 Mbps` / `IPv4` / 起播 `1405ms` / 速度 `250 KB/s` (`best-fan-all`)
- **CCTV12** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `243ms` / 速度 `2976 KB/s` (`Guovin-iptv-api`)
- **CCTV13** — `1920x1080` / `8.57 Mbps` / `IPv4` / 起播 `1383ms` / 速度 `420 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `9.11 Mbps` / `IPv4` / 起播 `1372ms` / 速度 `422 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `233ms` / 速度 `3064 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `8.70 Mbps` / `IPv4` / 起播 `229ms` / 速度 `2933 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `242ms` / 速度 `2992 KB/s` (`best-fan-all`)
- **CGTN** — `1920x1080` / `5.21 Mbps` / `IPv4` / 起播 `587ms` / 速度 `19822 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.34 Mbps` / `IPv4` / 起播 `102ms` / 速度 `16086 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.03 Mbps` / `IPv4` / 起播 `485ms` / 速度 `18911 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.08 Mbps` / `IPv4` / 起播 `216ms` / 速度 `12838 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.46 Mbps` / `IPv4` / 起播 `257ms` / 速度 `3244 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `789ms` / 速度 `3689 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.31 Mbps` / `IPv4` / 起播 `138ms` / 速度 `19082 KB/s` (`iptv-org-index`)

### 全国卫视 (38)
- **北京卫视** — `1920x1080` / `8.03 Mbps` / `IPv4` / 起播 `1279ms` / 速度 `457 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `3.06 Mbps` / `IPv4` / 起播 `244ms` / 速度 `3021 KB/s` (`Guovin-iptv-api`)
- **浙江卫视** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `229ms` / 速度 `3052 KB/s` (`Guovin-iptv-api`)
- **江苏卫视** — `3840x2160` / `6.99 Mbps` / `IPv4` / 起播 `3093ms` / 速度 `555 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `231ms` / 速度 `3072 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `6.66 Mbps` / `IPv4` / 起播 `233ms` / 速度 `3091 KB/s` (`best-fan-all`)
- **广东卫视** — `1920x1080` / `8.15 Mbps` / `IPv4` / 起播 `1515ms` / 速度 `332 KB/s` (`best-fan-all`)
- **山东卫视** — `1920x1080` / `8.65 Mbps` / `IPv4` / 起播 `1423ms` / 速度 `242 KB/s` (`best-fan-all`)
- **河北卫视** — `3840x2160` / `7.16 Mbps` / `IPv4` / 起播 `2838ms` / 速度 `525 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `8.78 Mbps` / `IPv4` / 起播 `1364ms` / 速度 `252 KB/s` (`best-fan-all`)
- **安徽卫视** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `243ms` / 速度 `2321 KB/s` (`Guovin-iptv-api`)
- **湖北卫视** — `1920x1080` / `2.82 Mbps` / `IPv4` / 起播 `253ms` / 速度 `690 KB/s` (`Guovin-iptv-api`)
- **黑龙江卫视** — `1920x1080` / `4.04 Mbps` / `IPv4` / 起播 `201ms` / 速度 `3914 KB/s` (`Guovin-iptv-api`)
- **辽宁卫视** — `1920x1080` / `2.57 Mbps` / `IPv4` / 起播 `240ms` / 速度 `2917 KB/s` (`Guovin-iptv-api`)
- **四川卫视** — `1920x1080` / `3.01 Mbps` / `IPv4` / 起播 `233ms` / 速度 `2926 KB/s` (`Guovin-iptv-api`)
- **河南卫视** — `1920x1080` / `4.16 Mbps` / `IPv4` / 起播 `287ms` / 速度 `3044 KB/s` (`best-fan-all`)
- **江西卫视** — `1920x1080` / `3.25 Mbps` / `IPv4` / 起播 `232ms` / 速度 `557 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `205ms` / 速度 `3787 KB/s` (`best-fan-all`)
- **东南卫视** — `1920x1080` / `3.95 Mbps` / `IPv4` / 起播 `254ms` / 速度 `2720 KB/s` (`best-fan-all`)
- **云南卫视** — `1920x1080` / `4.17 Mbps` / `IPv4` / 起播 `199ms` / 速度 `3892 KB/s` (`Guovin-iptv-api`)
- **贵州卫视** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `235ms` / 速度 `3023 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `288ms` / 速度 `2661 KB/s` (`best-fan-all`)
- **山西卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `191ms` / 速度 `3938 KB/s` (`best-fan-all`)
- **陕西卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `193ms` / 速度 `3826 KB/s` (`best-fan-all`)
- **吉林卫视** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `192ms` / 速度 `3795 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `5.12 Mbps` / `IPv4` / 起播 `3393ms` / 速度 `345 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `196ms` / 速度 `3101 KB/s` (`Guovin-iptv-api`)
- **青海卫视** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `231ms` / 速度 `3053 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.94 Mbps` / `IPv4` / 起播 `231ms` / 速度 `3051 KB/s` (`best-fan-all`)
- **新疆卫视** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `237ms` / 速度 `3043 KB/s` (`Guovin-iptv-api`)
- **西藏卫视** — `720P` / `IPv4` / 起播 `144ms` / 速度 `874 KB/s` (`Guovin-iptv-api`)
- **海南卫视** — `1920x1080` / `4.38 Mbps` / `IPv4` / 起播 `2145ms` / 速度 `550 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `234ms` / 速度 `3019 KB/s` (`best-fan-all`)
- **海峡卫视** — `1920x1080` / `4.60 Mbps` / `IPv4` / 起播 `1844ms` / 速度 `1298 KB/s` (`suxuang-ipv4`)
- **大湾区卫视** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `230ms` / 速度 `3078 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.16 Mbps` / `IPv4` / 起播 `240ms` / 速度 `3263 KB/s` (`Guovin-iptv-api`)
- **延边卫视** — `1920x1080` / `1.87 Mbps` / `IPv4` / 起播 `3962ms` / 速度 `4532 KB/s` (`best-fan-all`)
- **金鹰卡通** — `720P` / `3.54 Mbps` / `IPv4` / 起播 `3828ms` / 速度 `243 KB/s` (`best-fan-all`)

### 河北地方 (6)
- **河北农民** — `1280x720` / `2.23 Mbps` / `IPv4` / 起播 `3163ms` / 速度 `513 KB/s` (`vbskycn-ipv4`)
- **邯郸新闻** — `1920x1080` / `0.79 Mbps` / `IPv4` / 起播 `2617ms` / 速度 `484 KB/s` (`vbskycn-ipv4`)
- **邯郸科技教育** — `1920x1080` / `1.19 Mbps` / `IPv4` / 起播 `2369ms` / 速度 `515 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `1.04 Mbps` / `IPv4` / 起播 `2785ms` / 速度 `469 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.91 Mbps` / `IPv4` / 起播 `1357ms` / 速度 `237 KB/s` (`suxuang-ipv4`)
- **邯郸公共** — `1920x1080` / `0.89 Mbps` / `IPv4` / 起播 `2824ms` / 速度 `464 KB/s` (`vbskycn-ipv4`)

### 港台频道 (21)
- **TVB翡翠台** — `3840x2160` / `15.81 Mbps` / `IPv4` / 起播 `397ms` / 速度 `5675 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `3.15 Mbps` / `IPv4` / 起播 `421ms` / 速度 `3427 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `5.05 Mbps` / `IPv4` / 起播 `835ms` / 速度 `2404 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `3.42 Mbps` / `IPv4` / 起播 `207ms` / 速度 `10041 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `1.64 Mbps` / `IPv4` / 起播 `203ms` / 速度 `6219 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `276ms` / 速度 `4201 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.57 Mbps` / `IPv4` / 起播 `195ms` / 速度 `13989 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.32 Mbps` / `IPv4` / 起播 `283ms` / 速度 `2847 KB/s` (`suxuang-ipv4`)
- **港台电视32** — `1920x1080` / `5.85 Mbps` / `IPv4` / 起播 `388ms` / 速度 `5662 KB/s` (`suxuang-ipv6`)
- **TVBS亚洲** — `1920x1080` / `2.73 Mbps` / `IPv4` / 起播 `431ms` / 速度 `1929 KB/s` (`Guovin-iptv-api`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `969ms` / 速度 `303 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `964ms` / 速度 `243 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.22 Mbps` / `IPv4` / 起播 `305ms` / 速度 `1466 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `965ms` / 速度 `261 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.85 Mbps` / `IPv4` / 起播 `310ms` / 速度 `471 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.19 Mbps` / `IPv4` / 起播 `572ms` / 速度 `1929 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.12 Mbps` / `IPv4` / 起播 `1686ms` / 速度 `308 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `258ms` / 速度 `10238 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `393ms` / 速度 `2574 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.91 Mbps` / `IPv4` / 起播 `336ms` / 速度 `2595 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `374ms` / 速度 `2797 KB/s` (`suxuang-ipv4`)

### HBO频道 (9)
- **HBO Family Latin America** — `1920x1080` / `2.45 Mbps` / `IPv4` / 起播 `400ms` / 速度 `1546 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.42 Mbps` / `IPv4` / 起播 `553ms` / 速度 `1028 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.11 Mbps` / `IPv4` / 起播 `602ms` / 速度 `1059 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America** — `1280x720` / `3.58 Mbps` / `IPv4` / 起播 `2031ms` / 速度 `2096 KB/s` (`iptv-org-index`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.79 Mbps` / `IPv4` / 起播 `394ms` / 速度 `1667 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `561ms` / 速度 `1053 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.08 Mbps` / `IPv4` / 起播 `600ms` / 速度 `1374 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `555ms` / 速度 `1030 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.69 Mbps` / `IPv4` / 起播 `1315ms` / 速度 `3137 KB/s` (`iptv-org-index`)

### BBC频道 (19)
- **BBC America** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `305ms` / 速度 `2063 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.07 Mbps` / `IPv4` / 起播 `99ms` / 速度 `16249 KB/s` (`iptv-org-index`)
- **BBC Drama US** — `1920x1080` / `4.54 Mbps` / `IPv4` / 起播 `259ms` / 速度 `19535 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.23 Mbps` / `IPv4` / 起播 `91ms` / 速度 `8546 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `523ms` / 速度 `1065 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.90 Mbps` / `IPv4` / 起播 `540ms` / 速度 `1060 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.08 Mbps` / `IPv4` / 起播 `199ms` / 速度 `6929 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.15 Mbps` / `IPv4` / 起播 `516ms` / 速度 `1110 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.69 Mbps` / `IPv4` / 起播 `291ms` / 速度 `8373 KB/s` (`iptv-org-index`)
- **BBC Four** — `1920x1080` / `7.39 Mbps` / `IPv4` / 起播 `640ms` / 速度 `1007 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.23 Mbps` / `IPv4` / 起播 `367ms` / 速度 `2330 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `232ms` / 速度 `13633 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.22 Mbps` / `IPv4` / 起播 `225ms` / 速度 `3451 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `742ms` / 速度 `1019 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `3.98 Mbps` / `IPv4` / 起播 `302ms` / 速度 `2786 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.01 Mbps` / `IPv4` / 起播 `1156ms` / 速度 `1210 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.54 Mbps` / `IPv4` / 起播 `1142ms` / 速度 `2056 KB/s` (`iptv-org-index`)
- **BBC Two** — `1920x1080` / `7.27 Mbps` / `IPv4` / 起播 `655ms` / 速度 `1356 KB/s` (`iptv-org-index`)
- **CBBC** — `720P` / `IPv4` / 起播 `278ms` / 速度 `551 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (61)
- **ABC News** — `1280x720` / `4.49 Mbps` / `IPv4` / 起播 `2901ms` / 速度 `505 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `2.16 Mbps` / `IPv4` / 起播 `512ms` / 速度 `12188 KB/s` (`iptv-org-index`)
- **ABC News Live** — `720P` / `2.57 Mbps` / `IPv4` / 起播 `253ms` / 速度 `7680 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `4.95 Mbps` / `IPv4` / 起播 `131ms` / 速度 `6550 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.52 Mbps` / `IPv4` / 起播 `84ms` / 速度 `7694 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.16 Mbps` / `IPv4` / 起播 `546ms` / 速度 `3070 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.68 Mbps` / `IPv4` / 起播 `1309ms` / 速度 `3085 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.46 Mbps` / `IPv4` / 起播 `141ms` / 速度 `12829 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.97 Mbps` / `IPv4` / 起播 `152ms` / 速度 `13699 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `3.03 Mbps` / `IPv4` / 起播 `213ms` / 速度 `7037 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `5.24 Mbps` / `IPv4` / 起播 `180ms` / 速度 `10557 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1280x720` / `1.37 Mbps` / `IPv4` / 起播 `209ms` / 速度 `25117 KB/s` (`Free-TV-IPTV`)
- **Bloomberg TV +** — `3840x2160` / `10.13 Mbps` / `IPv4` / 起播 `231ms` / 速度 `12248 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.94 Mbps` / `IPv4` / 起播 `415ms` / 速度 `8763 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `3.19 Mbps` / `IPv4` / 起播 `199ms` / 速度 `4536 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `2.45 Mbps` / `IPv4` / 起播 `1648ms` / 速度 `2705 KB/s` (`Free-TV-IPTV`)
- **CNA** — `1920x1080` / `4.48 Mbps` / `IPv4` / 起播 `303ms` / 速度 `20771 KB/s` (`suxuang-ipv6`)
- **CNA International** — `1280x720` / `1.99 Mbps` / `IPv4` / 起播 `2961ms` / 速度 `865 KB/s` (`iptv-org-index`)
- **CNBC Europe** — `1920x1080` / `4.35 Mbps` / `IPv4` / 起播 `306ms` / 速度 `4248 KB/s` (`Free-TV-IPTV`)
- **CNBC-e** — `1920x1080` / `2.43 Mbps` / `IPv4` / 起播 `2382ms` / 速度 `956 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.49 Mbps` / `IPv4` / 起播 `266ms` / 速度 `4525 KB/s` (`iptv-org-index`)
- **CNN Headlines International** — `720P` / `2.47 Mbps` / `IPv4` / 起播 `1028ms` / 速度 `3445 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.04 Mbps` / `IPv4` / 起播 `545ms` / 速度 `18513 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `672ms` / 速度 `11784 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.31 Mbps` / `IPv4` / 起播 `397ms` / 速度 `4250 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `7.87 Mbps` / `IPv4` / 起播 `684ms` / 速度 `2166 KB/s` (`iptv-org-index`)
- **DW English** — `1920x1080` / `5.30 Mbps` / `IPv4` / 起播 `212ms` / 速度 `7119 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `7.20 Mbps` / `IPv4` / 起播 `337ms` / 速度 `4985 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (India)** — `1920x1080` / `1.72 Mbps` / `IPv4` / 起播 `1954ms` / 速度 `498 KB/s` (`iptv-org-index`)
- **Discovery Channel (Russia)** — `1920x1080` / `5.22 Mbps` / `IPv4` / 起播 `1058ms` / 速度 `584 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.88 Mbps` / `IPv4` / 起播 `619ms` / 速度 `1045 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `4.45 Mbps` / `IPv4` / 起播 `300ms` / 速度 `2798 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `5.18 Mbps` / `IPv4` / 起播 `306ms` / 速度 `2793 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `2.28 Mbps` / `IPv4` / 起播 `1377ms` / 速度 `595 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.57 Mbps` / `IPv4` / 起播 `183ms` / 速度 `6789 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `1.58 Mbps` / `IPv4` / 起播 `868ms` / 速度 `818 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.23 Mbps` / `IPv4` / 起播 `121ms` / 速度 `7508 KB/s` (`Free-TV-IPTV`)
- **Fox News International** — `1920x1080` / `2.79 Mbps` / `IPv4` / 起播 `380ms` / 速度 `1460 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `5.02 Mbps` / `IPv4` / 起播 `218ms` / 速度 `7502 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `7.92 Mbps` / `IPv4` / 起播 `318ms` / 速度 `2072 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `359ms` / 速度 `8403 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.21 Mbps` / `IPv4` / 起播 `458ms` / 速度 `1825 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `4.52 Mbps` / `IPv4` / 起播 `185ms` / 速度 `23393 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.13 Mbps` / `IPv4` / 起播 `492ms` / 速度 `2958 KB/s` (`iptv-org-index`)
- **Investigation Discovery (India)** — `1920x1080` / `1.39 Mbps` / `IPv4` / 起播 `2830ms` / 速度 `443 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.98 Mbps` / `IPv4` / 起播 `159ms` / 速度 `5289 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.81 Mbps` / `IPv4` / 起播 `239ms` / 速度 `6738 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.81 Mbps` / `IPv4` / 起播 `239ms` / 速度 `8248 KB/s` (`Free-TV-IPTV`)
- **National Geographic (United States)** — `1920x1080` / `7.04 Mbps` / `IPv4` / 起播 `306ms` / 速度 `2790 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `3.85 Mbps` / `IPv4` / 起播 `301ms` / 速度 `2109 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `302ms` / 速度 `15769 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `276ms` / 速度 `20617 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `2.39 Mbps` / `IPv4` / 起播 `233ms` / 速度 `13171 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `2.63 Mbps` / `IPv4` / 起播 `180ms` / 速度 `12962 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `2.18 Mbps` / `IPv4` / 起播 `125ms` / 速度 `12722 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `370ms` / 速度 `2334 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.52 Mbps` / `IPv4` / 起播 `156ms` / 速度 `19840 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.46 Mbps` / `IPv4` / 起播 `232ms` / 速度 `5192 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.62 Mbps` / `IPv4` / 起播 `985ms` / 速度 `1682 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `370ms` / 速度 `3929 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `5.11 Mbps` / `IPv4` / 起播 `857ms` / 速度 `976 KB/s` (`Free-TV-IPTV`)

### 日本频道 (8)
- **Animax Asia India** — `1920x1080` / `4.75 Mbps` / `IPv4` / 起播 `498ms` / 速度 `1596 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.54 Mbps` / `IPv4` / 起播 `941ms` / 速度 `1226 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.54 Mbps` / `IPv4` / 起播 `493ms` / 速度 `7769 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `4.02 Mbps` / `IPv4` / 起播 `2332ms` / 速度 `498 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `17.54 Mbps` / `IPv4` / 起播 `1394ms` / 速度 `1546 KB/s` (`iptv-org-jp`)
- **TV-U Yamagata** — `1440x1080` / `15.81 Mbps` / `IPv4` / 起播 `680ms` / 速度 `1605 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.77 Mbps` / `IPv4` / 起播 `1167ms` / 速度 `531 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `16.11 Mbps` / `IPv4` / 起播 `1561ms` / 速度 `918 KB/s` (`iptv-org-jp`)

### 韩国频道 (16)
- **Arirang TV** — `1920x1080` / `3.96 Mbps` / `IPv4` / 起播 `265ms` / 速度 `15447 KB/s` (`iptv-org-index`)
- **Arirang TV Korea** — `1920x1080` / `3.68 Mbps` / `IPv4` / 起播 `2630ms` / 速度 `507 KB/s` (`iptv-org-kr`)
- **Arirang TV UN** — `1920x1080` / `3.76 Mbps` / `IPv4` / 起播 `2225ms` / 速度 `465 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.24 Mbps` / `IPv4` / 起播 `1818ms` / 速度 `485 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.40 Mbps` / `IPv4` / 起播 `399ms` / 速度 `4825 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `3.01 Mbps` / `IPv4` / 起播 `395ms` / 速度 `2016 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `9.79 Mbps` / `IPv4` / 起播 `1113ms` / 速度 `1873 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `9.86 Mbps` / `IPv4` / 起播 `600ms` / 速度 `24762 KB/s` (`iptv-org-index`)
- **Gugbang TV** — `1920x1080` / `4.34 Mbps` / `IPv4` / 起播 `2305ms` / 速度 `311 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.13 Mbps` / `IPv4` / 起播 `1278ms` / 速度 `1794 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `3.70 Mbps` / `IPv4` / 起播 `1709ms` / 速度 `308 KB/s` (`iptv-org-kr`)
- **NBS** — `1280x720` / `1.25 Mbps` / `IPv4` / 起播 `3942ms` / 速度 `248 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.10 Mbps` / `IPv4` / 起播 `1904ms` / 速度 `481 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.62 Mbps` / `IPv4` / 起播 `693ms` / 速度 `1931 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `5.43 Mbps` / `IPv4` / 起播 `2842ms` / 速度 `505 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.12 Mbps` / `IPv4` / 起播 `2455ms` / 速度 `512 KB/s` (`iptv-org-kr`)
