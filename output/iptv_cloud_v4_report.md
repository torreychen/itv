# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-23 22:46:48`
- **耗时**: `145.5s`
- **真播 + 清晰度通过率**: `449 / 1789` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 27 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (27 个) |
| 全国卫视 | 36 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (36 个) |
| 河北地方 | 6 | 河北4K、河北农民、邯郸新闻、邯郸科技教育、邯郸公共频道、邢台综合 |
| 港台频道 | 22 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (22 个) |
| HBO频道 | 11 | HBO Asia、HBO Family Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO (Czech Republic) 等 (11 个) |
| BBC频道 | 20 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth Middle East、BBC Earth US 等 (20 个) |
| 欧美新闻财经 | 66 | ABC News、ABC News (Australia)、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg、Bloomberg Asia 等 (66 个) |
| 日本频道 | 7 | Animax Asia India、NHK General TV、NHK World-Japan、Sakuranbo TV、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 14 | ABN、Arirang TV、Arirang World、EBS Cinema、EBS Musika、EbS、EbS+、Gugbang TV 等 (14 个) |

## 淘汰原因统计

- `URLError`: 494 条
- `HTTP 403`: 140 条
- `HTTP 404`: 114 条
- `TimeoutError`: 110 条
- `low bitrate N`: 97 条
- `SD N`: 70 条
- `HTML page`: 62 条
- `slow speed N`: 58 条
- `slow startup N`: 57 条
- `HTTP 500`: 41 条
- `VOD/loop playlist`: 17 条
- `HTTP 502`: 9 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 45 |
| 备用源 · 移动IPv6 | 4 |
| 备用源 · 国内公网(vbskycn) | 9 |
| 备用源 · 国内公网(suxuang) | 7 |
| 备用源 · 国内公网(ChinaIPTV) | 3 |
| 备用源 · 国内公网(Guovin) | 37 |
| 备用源 · 海外官方(Free-TV) | 9 |
| 备用源 · 海外(iptv-org) | 8 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (27)
- **CCTV1** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `328ms` / 速度 `2720 KB/s` (`Guovin-iptv-api`)
- **CCTV2** — `1280x720` / `2.38 Mbps` / `IPv4` / 起播 `259ms` / 速度 `2856 KB/s` (`Guovin-iptv-api`)
- **CCTV3** — `1920x1080` / `2.77 Mbps` / `IPv4` / 起播 `241ms` / 速度 `3059 KB/s` (`Guovin-iptv-api`)
- **CCTV4** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `254ms` / 速度 `3117 KB/s` (`Guovin-iptv-api`)
- **CCTV4K** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `233ms` / 速度 `3037 KB/s` (`best-fan-all`)
- **CCTV5** — `1280x720` / `1.05 Mbps` / `IPv4` / 起播 `234ms` / 速度 `3218 KB/s` (`Guovin-iptv-api`)
- **CCTV5+** — `1920x1080` / `13.28 Mbps` / `IPv4` / 起播 `984ms` / 速度 `451 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `10.58 Mbps` / `IPv4` / 起播 `1364ms` / 速度 `321 KB/s` (`best-fan-all`)
- **CCTV7** — `1920x1080` / `9.90 Mbps` / `IPv4` / 起播 `1395ms` / 速度 `315 KB/s` (`best-fan-all`)
- **CCTV8** — `1920x1080` / `4.22 Mbps` / `IPv4` / 起播 `320ms` / 速度 `3018 KB/s` (`Guovin-iptv-api`)
- **CCTV8K** — `1920x1080` / `4.16 Mbps` / `IPv4` / 起播 `243ms` / 速度 `3102 KB/s` (`iptv-org-index`)
- **CCTV9** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `329ms` / 速度 `3089 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `253ms` / 速度 `3059 KB/s` (`Guovin-iptv-api`)
- **CCTV11** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `239ms` / 速度 `2969 KB/s` (`Guovin-iptv-api`)
- **CCTV12** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `2972ms` / 速度 `363 KB/s` (`best-fan-all`)
- **CCTV13** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `2885ms` / 速度 `356 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `3.26 Mbps` / `IPv4` / 起播 `243ms` / 速度 `3052 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `3.68 Mbps` / `IPv4` / 起播 `241ms` / 速度 `2972 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `10.72 Mbps` / `IPv4` / 起播 `1382ms` / 速度 `320 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `10.53 Mbps` / `IPv4` / 起播 `1223ms` / 速度 `364 KB/s` (`best-fan-all`)
- **CGTN** — `1920x1080` / `5.13 Mbps` / `IPv4` / 起播 `155ms` / 速度 `19733 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.06 Mbps` / `IPv4` / 起播 `263ms` / 速度 `4386 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.38 Mbps` / `IPv4` / 起播 `294ms` / 速度 `14829 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `3.97 Mbps` / `IPv4` / 起播 `165ms` / 速度 `9639 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.38 Mbps` / `IPv4` / 起播 `509ms` / 速度 `3136 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.48 Mbps` / `IPv4` / 起播 `262ms` / 速度 `9632 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `383ms` / 速度 `2008 KB/s` (`iptv-org-index`)

### 全国卫视 (36)
- **北京卫视** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `256ms` / 速度 `3318 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `252ms` / 速度 `2925 KB/s` (`best-fan-all`)
- **浙江卫视** — `1920x1080` / `3.10 Mbps` / `IPv4` / 起播 `256ms` / 速度 `3049 KB/s` (`best-fan-all`)
- **江苏卫视** — `3840x2160` / `4.58 Mbps` / `IPv4` / 起播 `3186ms` / 速度 `365 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `242ms` / 速度 `2966 KB/s` (`Guovin-iptv-api`)
- **深圳卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `301ms` / 速度 `3077 KB/s` (`best-fan-all`)
- **广东卫视** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `304ms` / 速度 `3041 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `10.40 Mbps` / `IPv4` / 起播 `1364ms` / 速度 `322 KB/s` (`best-fan-all`)
- **河北卫视** — `3840x2160` / `7.03 Mbps` / `IPv4` / 起播 `3178ms` / 速度 `399 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `303ms` / 速度 `3301 KB/s` (`Guovin-iptv-api`)
- **安徽卫视** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `260ms` / 速度 `3300 KB/s` (`Guovin-iptv-api`)
- **湖北卫视** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `244ms` / 速度 `3050 KB/s` (`best-fan-all`)
- **黑龙江卫视** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `194ms` / 速度 `3294 KB/s` (`best-fan-all`)
- **辽宁卫视** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `240ms` / 速度 `2984 KB/s` (`Guovin-iptv-api`)
- **四川卫视** — `1920x1080` / `10.34 Mbps` / `IPv4` / 起播 `1409ms` / 速度 `320 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `9.83 Mbps` / `IPv4` / 起播 `1370ms` / 速度 `317 KB/s` (`best-fan-all`)
- **江西卫视** — `1920x1080` / `8.78 Mbps` / `IPv4` / 起播 `1271ms` / 速度 `352 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `285ms` / 速度 `2905 KB/s` (`Guovin-iptv-api`)
- **东南卫视** — `1920x1080` / `3.57 Mbps` / `IPv4` / 起播 `275ms` / 速度 `3334 KB/s` (`Guovin-iptv-api`)
- **云南卫视** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `199ms` / 速度 `3333 KB/s` (`Guovin-iptv-api`)
- **贵州卫视** — `1920x1080` / `3.18 Mbps` / `IPv4` / 起播 `197ms` / 速度 `3307 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `199ms` / 速度 `3317 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `3.17 Mbps` / `IPv4` / 起播 `279ms` / 速度 `3321 KB/s` (`Guovin-iptv-api`)
- **陕西卫视** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `233ms` / 速度 `3060 KB/s` (`best-fan-all`)
- **吉林卫视** — `1920x1080` / `9.50 Mbps` / `IPv4` / 起播 `1190ms` / 速度 `488 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `3.20 Mbps` / `IPv4` / 起播 `207ms` / 速度 `3308 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `2.83 Mbps` / `IPv4` / 起播 `260ms` / 速度 `3310 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `9.50 Mbps` / `IPv4` / 起播 `1208ms` / 速度 `375 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `304ms` / 速度 `3073 KB/s` (`best-fan-all`)
- **新疆卫视** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `245ms` / 速度 `3246 KB/s` (`Guovin-iptv-api`)
- **西藏卫视** — `1920x1080` / `3.76 Mbps` / `IPv4` / 起播 `198ms` / 速度 `3292 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `2675ms` / 速度 `356 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `205ms` / 速度 `3279 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `240ms` / 速度 `3011 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.14 Mbps` / `IPv4` / 起播 `298ms` / 速度 `3317 KB/s` (`Guovin-iptv-api`)
- **延边卫视** — `1920x1080` / `1.88 Mbps` / `IPv4` / 起播 `2853ms` / 速度 `3002 KB/s` (`best-fan-all`)

### 河北地方 (6)
- **河北4K** — `3840x2160` / `7.16 Mbps` / `IPv4` / 起播 `1591ms` / 速度 `402 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.32 Mbps` / `IPv4` / 起播 `2725ms` / 速度 `462 KB/s` (`vbskycn-ipv4`)
- **邯郸新闻** — `1920x1080` / `1.93 Mbps` / `IPv4` / 起播 `2791ms` / 速度 `449 KB/s` (`vbskycn-ipv4`)
- **邯郸科技教育** — `1920x1080` / `1.72 Mbps` / `IPv4` / 起播 `2823ms` / 速度 `442 KB/s` (`vbskycn-ipv4`)
- **邯郸公共频道** — `1920x1080` / `7.04 Mbps` / `IPv4` / 起播 `2720ms` / 速度 `461 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.97 Mbps` / `IPv4` / 起播 `1473ms` / 速度 `369 KB/s` (`suxuang-ipv4`)

### 港台频道 (22)
- **TVB翡翠台** — `3840x2160` / `16.09 Mbps` / `IPv4` / 起播 `252ms` / 速度 `5203 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `4.96 Mbps` / `IPv4` / 起播 `265ms` / 速度 `6195 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `4.37 Mbps` / `IPv4` / 起播 `531ms` / 速度 `5889 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `262ms` / 速度 `2811 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `193ms` / 速度 `7021 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `1.91 Mbps` / `IPv4` / 起播 `399ms` / 速度 `3221 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.81 Mbps` / `IPv4` / 起播 `621ms` / 速度 `6989 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `409ms` / 速度 `2784 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.72 Mbps` / `IPv4` / 起播 `291ms` / 速度 `2862 KB/s` (`suxuang-ipv4`)
- **港台电视32** — `1920x1080` / `5.86 Mbps` / `IPv4` / 起播 `244ms` / 速度 `2786 KB/s` (`suxuang-ipv4`)
- **TVBS亚洲** — `1920x1080` / `2.66 Mbps` / `IPv4` / 起播 `310ms` / 速度 `1913 KB/s` (`Guovin-iptv-api`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `972ms` / 速度 `259 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `980ms` / 速度 `237 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.19 Mbps` / `IPv4` / 起播 `305ms` / 速度 `1460 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `981ms` / 速度 `257 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.19 Mbps` / `IPv4` / 起播 `304ms` / 速度 `1441 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.16 Mbps` / `IPv4` / 起播 `307ms` / 速度 `1464 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.33 Mbps` / `IPv4` / 起播 `1693ms` / 速度 `314 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.81 Mbps` / `IPv4` / 起播 `311ms` / 速度 `5917 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.72 Mbps` / `IPv4` / 起播 `336ms` / 速度 `3819 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.92 Mbps` / `IPv4` / 起播 `285ms` / 速度 `6867 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `391ms` / 速度 `5603 KB/s` (`suxuang-ipv4`)

### HBO频道 (11)
- **HBO Asia** — `720P` / `IPv4` / 起播 `788ms` / 速度 `221 KB/s` (`iptv-org-index`)
- **HBO Family Latin America** — `1920x1080` / `2.46 Mbps` / `IPv4` / 起播 `541ms` / 速度 `1626 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `550ms` / 速度 `1049 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.12 Mbps` / `IPv4` / 起播 `615ms` / 速度 `1319 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.70 Mbps` / `IPv4` / 起播 `409ms` / 速度 `1632 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.22 Mbps` / `IPv4` / 起播 `541ms` / 速度 `826 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.15 Mbps` / `IPv4` / 起播 `624ms` / 速度 `1035 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `538ms` / 速度 `1060 KB/s` (`iptv-org-index`)
- **HBO Comedy** — `1920x1080` / `9.39 Mbps` / `IPv4` / 起播 `643ms` / 速度 `1150 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.74 Mbps` / `IPv4` / 起播 `792ms` / 速度 `2108 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `2.77 Mbps` / `IPv4` / 起播 `35ms` / 速度 `19936 KB/s` (`iptv-org-index`)

### BBC频道 (20)
- **BBC America** — `1920x1080` / `5.43 Mbps` / `IPv4` / 起播 `318ms` / 速度 `2652 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.47 Mbps` / `IPv4` / 起播 `403ms` / 速度 `3236 KB/s` (`Free-TV-IPTV`)
- **BBC Drama US** — `1920x1080` / `4.58 Mbps` / `IPv4` / 起播 `177ms` / 速度 `14773 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.49 Mbps` / `IPv4` / 起播 `85ms` / 速度 `7633 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `523ms` / 速度 `857 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.81 Mbps` / `IPv4` / 起播 `515ms` / 速度 `1156 KB/s` (`iptv-org-index`)
- **BBC Earth Middle East** — `1280x720` / `2.72 Mbps` / `IPv4` / 起播 `646ms` / 速度 `1157 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.07 Mbps` / `IPv4` / 起播 `620ms` / 速度 `1887 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.17 Mbps` / `IPv4` / 起播 `525ms` / 速度 `1109 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `385ms` / 速度 `3171 KB/s` (`iptv-org-index`)
- **BBC Four** — `1280x720` / `5.50 Mbps` / `IPv4` / 起播 `1529ms` / 速度 `1216 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.49 Mbps` / `IPv4` / 起播 `281ms` / 速度 `3272 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.34 Mbps` / `IPv4` / 起播 `319ms` / 速度 `9979 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.45 Mbps` / `IPv4` / 起播 `106ms` / 速度 `5649 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.21 Mbps` / `IPv4` / 起播 `741ms` / 速度 `856 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `4.05 Mbps` / `IPv4` / 起播 `333ms` / 速度 `2060 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.39 Mbps` / `IPv4` / 起播 `1099ms` / 速度 `1189 KB/s` (`iptv-org-index`)
- **BBC One** — `1280x720` / `5.42 Mbps` / `IPv4` / 起播 `1349ms` / 速度 `1274 KB/s` (`iptv-org-index`)
- **BBC Travel** — `1280x720` / `2.65 Mbps` / `IPv4` / 起播 `438ms` / 速度 `6396 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.44 Mbps` / `IPv4` / 起播 `946ms` / 速度 `1276 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (66)
- **ABC News** — `1280x720` / `2.64 Mbps` / `IPv4` / 起播 `674ms` / 速度 `6325 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `3.85 Mbps` / `IPv4` / 起播 `354ms` / 速度 `8591 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `5.00 Mbps` / `IPv4` / 起播 `402ms` / 速度 `1206 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.32 Mbps` / `IPv4` / 起播 `585ms` / 速度 `3769 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.30 Mbps` / `IPv4` / 起播 `373ms` / 速度 `3283 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.85 Mbps` / `IPv4` / 起播 `847ms` / 速度 `748 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.34 Mbps` / `IPv4` / 起播 `142ms` / 速度 `12094 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.32 Mbps` / `IPv4` / 起播 `215ms` / 速度 `5430 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `1.00 Mbps` / `IPv4` / 起播 `1360ms` / 速度 `1364 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `2.53 Mbps` / `IPv4` / 起播 `177ms` / 速度 `8110 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `4.11 Mbps` / `IPv4` / 起播 `263ms` / 速度 `10115 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1280x720` / `1.27 Mbps` / `IPv4` / 起播 `240ms` / 速度 `6987 KB/s` (`Free-TV-IPTV`)
- **Bloomberg TV +** — `3840x2160` / `10.23 Mbps` / `IPv4` / 起播 `388ms` / 速度 `11310 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.32 Mbps` / `IPv4` / 起播 `181ms` / 速度 `9507 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `3.43 Mbps` / `IPv4` / 起播 `207ms` / 速度 `11977 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `2.49 Mbps` / `IPv4` / 起播 `1193ms` / 速度 `3101 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `0.78 Mbps` / `IPv4` / 起播 `249ms` / 速度 `7490 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `4.49 Mbps` / `IPv4` / 起播 `61ms` / 速度 `17501 KB/s` (`suxuang-ipv6`)
- **CNBC Europe** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `388ms` / 速度 `3747 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `4.10 Mbps` / `IPv4` / 起播 `328ms` / 速度 `17622 KB/s` (`iptv-org-index`)
- **CNBC-e** — `1920x1080` / `1.67 Mbps` / `IPv4` / 起播 `2311ms` / 速度 `920 KB/s` (`iptv-org-index`)
- **CNN** — `1920x1080` / `1.07 Mbps` / `IPv4` / 起播 `826ms` / 速度 `752 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.46 Mbps` / `IPv4` / 起播 `359ms` / 速度 `3883 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.49 Mbps` / `IPv4` / 起播 `559ms` / 速度 `10408 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.29 Mbps` / `IPv4` / 起播 `721ms` / 速度 `6417 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `324ms` / 速度 `3848 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `4.71 Mbps` / `IPv4` / 起播 `185ms` / 速度 `7438 KB/s` (`Free-TV-IPTV`)
- **DW English** — `1920x1080` / `5.31 Mbps` / `IPv4` / 起播 `79ms` / 速度 `16220 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `6.77 Mbps` / `IPv4` / 起播 `571ms` / 速度 `4127 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (France)** — `1920x1080` / `5.47 Mbps` / `IPv4` / 起播 `626ms` / 速度 `1125 KB/s` (`iptv-org-index`)
- **Discovery Channel (India)** — `1920x1080` / `1.50 Mbps` / `IPv4` / 起播 `1724ms` / 速度 `367 KB/s` (`iptv-org-index`)
- **Discovery Channel (Norway)** — `1280x720` / `2.02 Mbps` / `IPv4` / 起播 `640ms` / 速度 `1138 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.79 Mbps` / `IPv4` / 起播 `634ms` / 速度 `1360 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `4.63 Mbps` / `IPv4` / 起播 `317ms` / 速度 `2124 KB/s` (`iptv-org-index`)
- **Discovery Channel Southeast Asia** — `720P` / `IPv4` / 起播 `1037ms` / 速度 `221 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `8.38 Mbps` / `IPv4` / 起播 `343ms` / 速度 `1744 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `5.15 Mbps` / `IPv4` / 起播 `1412ms` / 速度 `579 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.50 Mbps` / `IPv4` / 起播 `1140ms` / 速度 `1165 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `2.46 Mbps` / `IPv4` / 起播 `861ms` / 速度 `838 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.49 Mbps` / `IPv4` / 起播 `101ms` / 速度 `7004 KB/s` (`Free-TV-IPTV`)
- **Fox News International** — `1920x1080` / `4.48 Mbps` / `IPv4` / 起播 `388ms` / 速度 `1794 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `5.29 Mbps` / `IPv4` / 起播 `190ms` / 速度 `20624 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `1.82 Mbps` / `IPv4` / 起播 `655ms` / 速度 `1085 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `7.90 Mbps` / `IPv4` / 起播 `304ms` / 速度 `2805 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `3.76 Mbps` / `IPv4` / 起播 `268ms` / 速度 `5074 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.17 Mbps` / `IPv4` / 起播 `560ms` / 速度 `1643 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `5.18 Mbps` / `IPv4` / 起播 `232ms` / 速度 `18774 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.00 Mbps` / `IPv4` / 起播 `574ms` / 速度 `1828 KB/s` (`iptv-org-index`)
- **Investigation Discovery Europe** — `1280x720` / `3.23 Mbps` / `IPv4` / 起播 `702ms` / 速度 `1164 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `170ms` / 速度 `4864 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `5.18 Mbps` / `IPv4` / 起播 `251ms` / 速度 `3926 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `5.18 Mbps` / `IPv4` / 起播 `188ms` / 速度 `9859 KB/s` (`Free-TV-IPTV`)
- **National Geographic (Sweden)** — `1920x1080` / `1.06 Mbps` / `IPv4` / 起播 `673ms` / 速度 `1154 KB/s` (`iptv-org-index`)
- **National Geographic (United States)** — `1280x720` / `0.96 Mbps` / `IPv4` / 起播 `826ms` / 速度 `428 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `3.72 Mbps` / `IPv4` / 起播 `315ms` / 速度 `2089 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `2.71 Mbps` / `IPv4` / 起播 `245ms` / 速度 `16030 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.37 Mbps` / `IPv4` / 起播 `168ms` / 速度 `20537 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `2.69 Mbps` / `IPv4` / 起播 `239ms` / 速度 `15198 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `2.95 Mbps` / `IPv4` / 起播 `177ms` / 速度 `15603 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `2.58 Mbps` / `IPv4` / 起播 `163ms` / 速度 `11618 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.47 Mbps` / `IPv4` / 起播 `281ms` / 速度 `6396 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.50 Mbps` / `IPv4` / 起播 `154ms` / 速度 `17487 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `255ms` / 速度 `5814 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `5.42 Mbps` / `IPv4` / 起播 `905ms` / 速度 `2002 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.63 Mbps` / `IPv4` / 起播 `401ms` / 速度 `3616 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `4.06 Mbps` / `IPv4` / 起播 `511ms` / 速度 `3824 KB/s` (`Free-TV-IPTV`)

### 日本频道 (7)
- **Animax Asia India** — `1920x1080` / `4.73 Mbps` / `IPv4` / 起播 `436ms` / 速度 `2468 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.11 Mbps` / `IPv4` / 起播 `1971ms` / 速度 `1339 KB/s` (`iptv-org-jp`)
- **NHK World-Japan** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `2192ms` / 速度 `550 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `17.30 Mbps` / `IPv4` / 起播 `1372ms` / 速度 `1383 KB/s` (`iptv-org-jp`)
- **TV-U Yamagata** — `1440x1080` / `16.34 Mbps` / `IPv4` / 起播 `1114ms` / 速度 `1192 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.54 Mbps` / `IPv4` / 起播 `1229ms` / 速度 `671 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `16.42 Mbps` / `IPv4` / 起播 `1397ms` / 速度 `1571 KB/s` (`iptv-org-jp`)

### 韩国频道 (14)
- **ABN** — `1280x720` / `1.22 Mbps` / `IPv4` / 起播 `2943ms` / 速度 `644 KB/s` (`iptv-org-kr`)
- **Arirang TV** — `1920x1080` / `3.43 Mbps` / `IPv4` / 起播 `262ms` / 速度 `5229 KB/s` (`suxuang-ipv6`)
- **Arirang World** — `1280x720` / `2.37 Mbps` / `IPv4` / 起播 `1515ms` / 速度 `450 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.64 Mbps` / `IPv4` / 起播 `722ms` / 速度 `6125 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.90 Mbps` / `IPv4` / 起播 `427ms` / 速度 `6125 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `10.46 Mbps` / `IPv4` / 起播 `1211ms` / 速度 `1699 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `9.91 Mbps` / `IPv4` / 起播 `444ms` / 速度 `8236 KB/s` (`iptv-org-index`)
- **Gugbang TV** — `1920x1080` / `4.33 Mbps` / `IPv4` / 起播 `2305ms` / 速度 `381 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.86 Mbps` / `IPv4` / 起播 `1147ms` / 速度 `1793 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `4.13 Mbps` / `IPv4` / 起播 `1686ms` / 速度 `378 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.22 Mbps` / `IPv4` / 起播 `1919ms` / 速度 `483 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.67 Mbps` / `IPv4` / 起播 `491ms` / 速度 `22951 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `4.48 Mbps` / `IPv4` / 起播 `2580ms` / 速度 `519 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `1.92 Mbps` / `IPv4` / 起播 `2563ms` / 速度 `517 KB/s` (`iptv-org-kr`)
