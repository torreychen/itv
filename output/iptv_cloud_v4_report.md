# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-29 01:41:25`
- **耗时**: `145.5s`
- **真播 + 清晰度通过率**: `564 / 1844` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 26 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (26 个) |
| 全国卫视 | 35 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (35 个) |
| 河北地方 | 5 | 河北4K、河北农民、邯郸公共频道、邢台生活、邢台综合 |
| 港台频道 | 19 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (19 个) |
| HBO频道 | 12 | HBO Asia、HBO Family Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland) 等 (12 个) |
| BBC频道 | 21 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth US、BBC First Turkiye 等 (21 个) |
| 欧美新闻财经 | 65 | ABC News、ABC News (Australia)、ABC News (India)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN 等 (65 个) |
| 日本频道 | 8 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、Sakuranbo TV、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 19 | ABN、Arirang TV、Arirang TV Korea、Arirang TV UN、Arirang World、EBS Cinema、EBS Musika、EbS 等 (19 个) |

## 淘汰原因统计

- `URLError`: 488 条
- `HTTP 404`: 118 条
- `slow speed N`: 113 条
- `HTTP 403`: 96 条
- `SD N`: 79 条
- `TimeoutError`: 70 条
- `HTML page`: 66 条
- `HTTP 429`: 44 条
- `low bitrate N`: 41 条
- `HTTP 500`: 41 条
- `slow startup N`: 25 条
- `VOD/loop playlist`: 12 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 51 |
| 备用源 · 移动IPv6 | 5 |
| 备用源 · 国内公网(vbskycn) | 7 |
| 备用源 · 国内公网(suxuang) | 7 |
| 备用源 · 国内公网(ChinaIPTV) | 3 |
| 备用源 · 国内公网(Guovin) | 50 |
| 备用源 · 海外官方(Free-TV) | 9 |
| 备用源 · 海外(iptv-org) | 8 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (26)
- **CCTV1** — `1920x1080` / `3.21 Mbps` / `IPv4` / 起播 `122ms` / 速度 `6729 KB/s` (`best-fan-all`)
- **CCTV2** — `720P` / `9.46 Mbps` / `IPv4` / 起播 `1260ms` / 速度 `354 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1127ms` / 速度 `396 KB/s` (`best-fan-all`)
- **CCTV4** — `1920x1080` / `3.26 Mbps` / `IPv4` / 起播 `124ms` / 速度 `6873 KB/s` (`Guovin-iptv-api`)
- **CCTV4K** — `4K` / `37.05 Mbps` / `IPv4` / 起播 `1581ms` / 速度 `387 KB/s` (`vbskycn-ipv4`)
- **CCTV5** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1115ms` / 速度 `396 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `3263ms` / 速度 `401 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `2.80 Mbps` / `IPv4` / 起播 `112ms` / 速度 `6549 KB/s` (`Guovin-iptv-api`)
- **CCTV7** — `1920x1080` / `2.71 Mbps` / `IPv4` / 起播 `117ms` / 速度 `6683 KB/s` (`Guovin-iptv-api`)
- **CCTV8** — `1920x1080` / `4.24 Mbps` / `IPv4` / 起播 `114ms` / 速度 `6753 KB/s` (`best-fan-all`)
- **CCTV9** — `1920x1080` / `7.82 Mbps` / `IPv4` / 起播 `1117ms` / 速度 `402 KB/s` (`best-fan-all`)
- **CCTV10** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1358ms` / 速度 `518 KB/s` (`best-fan-all`)
- **CCTV11** — `1920x1080` / `3.78 Mbps` / `IPv4` / 起播 `117ms` / 速度 `3639 KB/s` (`Guovin-iptv-api`)
- **CCTV12** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1124ms` / 速度 `404 KB/s` (`best-fan-all`)
- **CCTV13** — `1920x1080` / `8.65 Mbps` / `IPv4` / 起播 `1134ms` / 速度 `307 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1341ms` / 速度 `526 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `3.35 Mbps` / `IPv4` / 起播 `120ms` / 速度 `6576 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `10.13 Mbps` / `IPv4` / 起播 `1287ms` / 速度 `343 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `112ms` / 速度 `6605 KB/s` (`best-fan-all`)
- **CGTN** — `1920x1080` / `5.33 Mbps` / `IPv4` / 起播 `802ms` / 速度 `3788 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `552ms` / 速度 `4675 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.11 Mbps` / `IPv4` / 起播 `662ms` / 速度 `3320 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.10 Mbps` / `IPv4` / 起播 `1246ms` / 速度 `398 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `390ms` / 速度 `3385 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.10 Mbps` / `IPv4` / 起播 `775ms` / 速度 `4342 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.13 Mbps` / `IPv4` / 起播 `327ms` / 速度 `4333 KB/s` (`iptv-org-index`)

### 全国卫视 (35)
- **北京卫视** — `1920x1080` / `8.03 Mbps` / `IPv4` / 起播 `1170ms` / 速度 `381 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `113ms` / 速度 `6669 KB/s` (`best-fan-all`)
- **浙江卫视** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `180ms` / 速度 `6621 KB/s` (`best-fan-all`)
- **江苏卫视** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1131ms` / 速度 `387 KB/s` (`best-fan-all`)
- **东方卫视** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `188ms` / 速度 `6545 KB/s` (`Guovin-iptv-api`)
- **深圳卫视** — `1920x1080` / `3.71 Mbps` / `IPv4` / 起播 `117ms` / 速度 `6653 KB/s` (`best-fan-all`)
- **广东卫视** — `1920x1080` / `7.64 Mbps` / `IPv4` / 起播 `1125ms` / 速度 `402 KB/s` (`best-fan-all`)
- **山东卫视** — `1920x1080` / `9.98 Mbps` / `IPv4` / 起播 `1268ms` / 速度 `342 KB/s` (`best-fan-all`)
- **河北卫视** — `3840x2160` / `7.42 Mbps` / `IPv4` / 起播 `1875ms` / 速度 `441 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `2.99 Mbps` / `IPv4` / 起播 `133ms` / 速度 `4731 KB/s` (`best-fan-all`)
- **安徽卫视** — `1920x1080` / `8.86 Mbps` / `IPv4` / 起播 `1100ms` / 速度 `403 KB/s` (`best-fan-all`)
- **湖北卫视** — `1920x1080` / `10.40 Mbps` / `IPv4` / 起播 `1239ms` / 速度 `371 KB/s` (`best-fan-all`)
- **黑龙江卫视** — `1920x1080` / `8.51 Mbps` / `IPv4` / 起播 `1097ms` / 速度 `409 KB/s` (`best-fan-all`)
- **辽宁卫视** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `120ms` / 速度 `6302 KB/s` (`best-fan-all`)
- **四川卫视** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `130ms` / 速度 `6622 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `8.71 Mbps` / `IPv4` / 起播 `1094ms` / 速度 `482 KB/s` (`best-fan-all`)
- **江西卫视** — `1920x1080` / `7.83 Mbps` / `IPv4` / 起播 `1109ms` / 速度 `402 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `8.40 Mbps` / `IPv4` / 起播 `1125ms` / 速度 `403 KB/s` (`best-fan-all`)
- **东南卫视** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `132ms` / 速度 `4833 KB/s` (`Guovin-iptv-api`)
- **云南卫视** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `94ms` / 速度 `4766 KB/s` (`best-fan-all`)
- **贵州卫视** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1334ms` / 速度 `400 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `2.96 Mbps` / `IPv4` / 起播 `115ms` / 速度 `6557 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `3.57 Mbps` / `IPv4` / 起播 `97ms` / 速度 `4693 KB/s` (`Guovin-iptv-api`)
- **陕西卫视** — `1920x1080` / `3.10 Mbps` / `IPv4` / 起播 `100ms` / 速度 `4752 KB/s` (`best-fan-all`)
- **吉林卫视** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `116ms` / 速度 `6671 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `119ms` / 速度 `6972 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `112ms` / 速度 `6668 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `3.69 Mbps` / `IPv4` / 起播 `112ms` / 速度 `6569 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `160ms` / 速度 `5662 KB/s` (`best-fan-all`)
- **新疆卫视** — `1920x1080` / `3.77 Mbps` / `IPv4` / 起播 `124ms` / 速度 `6927 KB/s` (`Guovin-iptv-api`)
- **西藏卫视** — `1920x1080` / `3.76 Mbps` / `IPv4` / 起播 `116ms` / 速度 `6644 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.38 Mbps` / `IPv4` / 起播 `2382ms` / 速度 `393 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `4.04 Mbps` / `IPv4` / 起播 `112ms` / 速度 `6391 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `112ms` / 速度 `6729 KB/s` (`best-fan-all`)
- **延边卫视** — `1920x1080` / `1.88 Mbps` / `IPv4` / 起播 `2408ms` / 速度 `2866 KB/s` (`best-fan-all`)

### 河北地方 (5)
- **河北4K** — `3840x2160` / `7.13 Mbps` / `IPv4` / 起播 `1589ms` / 速度 `431 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.47 Mbps` / `IPv4` / 起播 `2555ms` / 速度 `533 KB/s` (`vbskycn-ipv4`)
- **邯郸公共频道** — `1920x1080` / `1.15 Mbps` / `IPv4` / 起播 `2452ms` / 速度 `523 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `0.99 Mbps` / `IPv4` / 起播 `2844ms` / 速度 `571 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.84 Mbps` / `IPv4` / 起播 `1186ms` / 速度 `300 KB/s` (`suxuang-ipv4`)

### 港台频道 (19)
- **TVB翡翠台** — `3840x2160` / `15.55 Mbps` / `IPv4` / 起播 `821ms` / 速度 `2946 KB/s` (`suxuang-ipv6`)
- **TVB明珠台** — `1920x1080` / `2.72 Mbps` / `IPv4` / 起播 `487ms` / 速度 `1477 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `4.75 Mbps` / `IPv4` / 起播 `428ms` / 速度 `2118 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `2.79 Mbps` / `IPv4` / 起播 `270ms` / 速度 `3257 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.58 Mbps` / `IPv4` / 起播 `226ms` / 速度 `5670 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `1.99 Mbps` / `IPv4` / 起播 `264ms` / 速度 `5121 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `382ms` / 速度 `2599 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.73 Mbps` / `IPv4` / 起播 `248ms` / 速度 `3225 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.30 Mbps` / `IPv4` / 起播 `265ms` / 速度 `3164 KB/s` (`suxuang-ipv4`)
- **港台电视32** — `1920x1080` / `4.93 Mbps` / `IPv4` / 起播 `260ms` / 速度 `3069 KB/s` (`suxuang-ipv4`)
- **TVBS亚洲** — `1920x1080` / `2.72 Mbps` / `IPv4` / 起播 `209ms` / 速度 `2826 KB/s` (`Guovin-iptv-api`)
- **东森超视** — `1920x1080` / `1.20 Mbps` / `IPv4` / 起播 `1217ms` / 速度 `2174 KB/s` (`Guovin-iptv-api`)
- **台视新闻** — `1920x1080` / `1.14 Mbps` / `IPv4` / 起播 `401ms` / 速度 `2852 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.18 Mbps` / `IPv4` / 起播 `212ms` / 速度 `854 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.00 Mbps` / `IPv4` / 起播 `1473ms` / 速度 `358 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `278ms` / 速度 `5559 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.73 Mbps` / `IPv4` / 起播 `513ms` / 速度 `2118 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `385ms` / 速度 `3721 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.49 Mbps` / `IPv4` / 起播 `410ms` / 速度 `3053 KB/s` (`suxuang-ipv4`)

### HBO频道 (12)
- **HBO Asia** — `720P` / `IPv4` / 起播 `759ms` / 速度 `249 KB/s` (`iptv-org-index`)
- **HBO Family Latin America** — `1920x1080` / `2.77 Mbps` / `IPv4` / 起播 `585ms` / 速度 `1314 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `662ms` / 速度 `884 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.23 Mbps` / `IPv4` / 起播 `810ms` / 速度 `770 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America** — `1280x720` / `3.51 Mbps` / `IPv4` / 起播 `998ms` / 速度 `1675 KB/s` (`iptv-org-index`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.92 Mbps` / `IPv4` / 起播 `560ms` / 速度 `1258 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `666ms` / 速度 `863 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.16 Mbps` / `IPv4` / 起播 `790ms` / 速度 `804 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `658ms` / 速度 `932 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.77 Mbps` / `IPv4` / 起播 `1012ms` / 速度 `1614 KB/s` (`iptv-org-index`)
- **HBO Pop Latin America** — `1920x1080` / `2.01 Mbps` / `IPv4` / 起播 `249ms` / 速度 `2919 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `2.70 Mbps` / `IPv4` / 起播 `204ms` / 速度 `3572 KB/s` (`iptv-org-index`)

### BBC频道 (21)
- **BBC America** — `1920x1080` / `3.39 Mbps` / `IPv4` / 起播 `315ms` / 速度 `2730 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.55 Mbps` / `IPv4` / 起播 `516ms` / 速度 `2020 KB/s` (`Free-TV-IPTV`)
- **BBC Drama US** — `1920x1080` / `4.68 Mbps` / `IPv4` / 起播 `428ms` / 速度 `5875 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.52 Mbps` / `IPv4` / 起播 `220ms` / 速度 `7748 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `651ms` / 速度 `690 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.80 Mbps` / `IPv4` / 起播 `642ms` / 速度 `905 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.53 Mbps` / `IPv4` / 起播 `932ms` / 速度 `6482 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.10 Mbps` / `IPv4` / 起播 `635ms` / 速度 `940 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.08 Mbps` / `IPv4` / 起播 `563ms` / 速度 `2388 KB/s` (`iptv-org-index`)
- **BBC Four** — `1920x1080` / `7.38 Mbps` / `IPv4` / 起播 `819ms` / 速度 `802 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.52 Mbps` / `IPv4` / 起播 `473ms` / 速度 `2331 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `522ms` / 速度 `2340 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.36 Mbps` / `IPv4` / 起播 `662ms` / 速度 `2873 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.18 Mbps` / `IPv4` / 起播 `958ms` / 速度 `644 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1280x720` / `3.00 Mbps` / `IPv4` / 起播 `322ms` / 速度 `2716 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.43 Mbps` / `IPv4` / 起播 `1480ms` / 速度 `969 KB/s` (`iptv-org-index`)
- **BBC One** — `1280x720` / `5.43 Mbps` / `IPv4` / 起播 `2048ms` / 速度 `936 KB/s` (`iptv-org-index`)
- **BBC Three** — `1920x1080` / `5.18 Mbps` / `IPv4` / 起播 `848ms` / 速度 `1067 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.51 Mbps` / `IPv4` / 起播 `1172ms` / 速度 `1831 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.19 Mbps` / `IPv4` / 起播 `841ms` / 速度 `1056 KB/s` (`iptv-org-index`)
- **CBBC** — `1920x1080` / `IPv4` / 起播 `358ms` / 速度 `426 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (65)
- **ABC News** — `1280x720` / `1.53 Mbps` / `IPv4` / 起播 `1476ms` / 速度 `6346 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `1.29 Mbps` / `IPv4` / 起播 `327ms` / 速度 `3721 KB/s` (`iptv-org-index`)
- **ABC News (India)** — `1280x720` / `1.11 Mbps` / `IPv4` / 起播 `1454ms` / 速度 `4002 KB/s` (`iptv-org-index`)
- **ABC News Live** — `720P` / `2.51 Mbps` / `IPv4` / 起播 `760ms` / 速度 `7955 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `5.03 Mbps` / `IPv4` / 起播 `457ms` / 速度 `6635 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.30 Mbps` / `IPv4` / 起播 `326ms` / 速度 `5351 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.33 Mbps` / `IPv4` / 起播 `481ms` / 速度 `1786 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.85 Mbps` / `IPv4` / 起播 `1838ms` / 速度 `1129 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.30 Mbps` / `IPv4` / 起播 `541ms` / 速度 `2822 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.43 Mbps` / `IPv4` / 起播 `648ms` / 速度 `1667 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `2.17 Mbps` / `IPv4` / 起播 `474ms` / 速度 `2237 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `3.96 Mbps` / `IPv4` / 起播 `526ms` / 速度 `1719 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1280x720` / `1.48 Mbps` / `IPv4` / 起播 `630ms` / 速度 `2591 KB/s` (`Free-TV-IPTV`)
- **Bloomberg TV +** — `3840x2160` / `10.47 Mbps` / `IPv4` / 起播 `600ms` / 速度 `1581 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.62 Mbps` / `IPv4` / 起播 `561ms` / 速度 `4338 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `3.81 Mbps` / `IPv4` / 起播 `373ms` / 速度 `4409 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `5.41 Mbps` / `IPv4` / 起播 `932ms` / 速度 `1475 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.49 Mbps` / `IPv4` / 起播 `287ms` / 速度 `9670 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `4.91 Mbps` / `IPv4` / 起播 `326ms` / 速度 `6340 KB/s` (`suxuang-ipv6`)
- **CNBC Europe** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `488ms` / 速度 `1881 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `390ms` / 速度 `5580 KB/s` (`iptv-org-index`)
- **CNBC-e** — `1920x1080` / `2.08 Mbps` / `IPv4` / 起播 `2715ms` / 速度 `764 KB/s` (`iptv-org-index`)
- **CNN** — `1920x1080` / `1.07 Mbps` / `IPv4` / 起播 `1986ms` / 速度 `285 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `549ms` / 速度 `1877 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `6.28 Mbps` / `IPv4` / 起播 `726ms` / 速度 `2401 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.33 Mbps` / `IPv4` / 起播 `1010ms` / 速度 `2406 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `451ms` / 速度 `2621 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `4.35 Mbps` / `IPv4` / 起播 `428ms` / 速度 `3079 KB/s` (`Free-TV-IPTV`)
- **DW English** — `1920x1080` / `5.29 Mbps` / `IPv4` / 起播 `568ms` / 速度 `3922 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `5.35 Mbps` / `IPv4` / 起播 `675ms` / 速度 `2509 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (India)** — `1920x1080` / `1.50 Mbps` / `IPv4` / 起播 `1841ms` / 速度 `241 KB/s` (`iptv-org-index`)
- **Discovery Channel (Russia)** — `1920x1080` / `4.56 Mbps` / `IPv4` / 起播 `1200ms` / 速度 `500 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.68 Mbps` / `IPv4` / 起播 `799ms` / 速度 `792 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `3.96 Mbps` / `IPv4` / 起播 `340ms` / 速度 `729 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `8.21 Mbps` / `IPv4` / 起播 `308ms` / 速度 `2085 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `2.36 Mbps` / `IPv4` / 起播 `1579ms` / 速度 `397 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.52 Mbps` / `IPv4` / 起播 `1125ms` / 速度 `817 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `2.50 Mbps` / `IPv4` / 起播 `1050ms` / 速度 `708 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.52 Mbps` / `IPv4` / 起播 `226ms` / 速度 `7780 KB/s` (`Free-TV-IPTV`)
- **Fox News International** — `1920x1080` / `4.86 Mbps` / `IPv4` / 起播 `506ms` / 速度 `1366 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `4.89 Mbps` / `IPv4` / 起播 `272ms` / 速度 `4199 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `2.64 Mbps` / `IPv4` / 起播 `839ms` / 速度 `859 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `4.69 Mbps` / `IPv4` / 起播 `346ms` / 速度 `1126 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `4.80 Mbps` / `IPv4` / 起播 `638ms` / 速度 `3582 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.36 Mbps` / `IPv4` / 起播 `578ms` / 速度 `1596 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `4.99 Mbps` / `IPv4` / 起播 `425ms` / 速度 `3996 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.61 Mbps` / `IPv4` / 起播 `803ms` / 速度 `1227 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.82 Mbps` / `IPv4` / 起播 `356ms` / 速度 `4605 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.73 Mbps` / `IPv4` / 起播 `528ms` / 速度 `3044 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.73 Mbps` / `IPv4` / 起播 `508ms` / 速度 `2175 KB/s` (`Free-TV-IPTV`)
- **National Geographic (Bulgaria)** — `720P` / `IPv4` / 起播 `763ms` / 速度 `320 KB/s` (`iptv-org-index`)
- **National Geographic (United States)** — `1920x1080` / `6.45 Mbps` / `IPv4` / 起播 `320ms` / 速度 `2092 KB/s` (`iptv-org-index`)
- **National Geographic Wild (Bulgaria)** — `720P` / `IPv4` / 起播 `902ms` / 速度 `317 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `3.29 Mbps` / `IPv4` / 起播 `316ms` / 速度 `2512 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `3.78 Mbps` / `IPv4` / 起播 `401ms` / 速度 `4085 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.33 Mbps` / `IPv4` / 起播 `415ms` / 速度 `6589 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `1.55 Mbps` / `IPv4` / 起播 `294ms` / 速度 `5102 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `2.06 Mbps` / `IPv4` / 起播 `277ms` / 速度 `4416 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `3.74 Mbps` / `IPv4` / 起播 `245ms` / 速度 `4064 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.37 Mbps` / `IPv4` / 起播 `365ms` / 速度 `2205 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `326ms` / 速度 `4347 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.57 Mbps` / `IPv4` / 起播 `468ms` / 速度 `2331 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `5.36 Mbps` / `IPv4` / 起播 `1318ms` / 速度 `871 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `562ms` / 速度 `1696 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `2.94 Mbps` / `IPv4` / 起播 `1138ms` / 速度 `614 KB/s` (`Free-TV-IPTV`)

### 日本频道 (8)
- **Animax Asia India** — `1920x1080` / `4.49 Mbps` / `IPv4` / 起播 `702ms` / 速度 `6603 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `10.61 Mbps` / `IPv4` / 起播 `1400ms` / 速度 `1139 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.59 Mbps` / `IPv4` / 起播 `1800ms` / 速度 `1093 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `4.07 Mbps` / `IPv4` / 起播 `2404ms` / 速度 `494 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `16.71 Mbps` / `IPv4` / 起播 `1228ms` / 速度 `971 KB/s` (`iptv-org-jp`)
- **TV-U Yamagata** — `1440x1080` / `16.38 Mbps` / `IPv4` / 起播 `1067ms` / 速度 `4470 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `1511ms` / 速度 `789 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `15.86 Mbps` / `IPv4` / 起播 `1032ms` / 速度 `1207 KB/s` (`iptv-org-jp`)

### 韩国频道 (19)
- **ABN** — `1280x720` / `1.23 Mbps` / `IPv4` / 起播 `1910ms` / 速度 `1116 KB/s` (`iptv-org-kr`)
- **Arirang TV** — `1920x1080` / `3.02 Mbps` / `IPv4` / 起播 `1314ms` / 速度 `4281 KB/s` (`Free-TV-IPTV`)
- **Arirang TV Korea** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `2351ms` / 速度 `494 KB/s` (`iptv-org-kr`)
- **Arirang TV UN** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `2183ms` / 速度 `570 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.19 Mbps` / `IPv4` / 起播 `1733ms` / 速度 `566 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.58 Mbps` / `IPv4` / 起播 `792ms` / 速度 `2504 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.85 Mbps` / `IPv4` / 起播 `736ms` / 速度 `2480 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `10.84 Mbps` / `IPv4` / 起播 `264ms` / 速度 `10337 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `10.05 Mbps` / `IPv4` / 起播 `1458ms` / 速度 `1607 KB/s` (`iptv-org-index`)
- **Gugbang TV** — `1920x1080` / `4.34 Mbps` / `IPv4` / 起播 `2155ms` / 速度 `364 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.18 Mbps` / `IPv4` / 起播 `1552ms` / 速度 `926 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `4.11 Mbps` / `IPv4` / 起播 `1452ms` / 速度 `434 KB/s` (`iptv-org-kr`)
- **KTV (South Korea)** — `1920x1080` / `4.29 Mbps` / `IPv4` / 起播 `3937ms` / 速度 `698 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.22 Mbps` / `IPv4` / 起播 `1697ms` / 速度 `449 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.67 Mbps` / `IPv4` / 起播 `771ms` / 速度 `6124 KB/s` (`iptv-org-kr`)
- **TBS TV** — `1920x1080` / `3.97 Mbps` / `IPv4` / 起播 `4001ms` / 速度 `751 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `4.32 Mbps` / `IPv4` / 起播 `2506ms` / 速度 `608 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.32 Mbps` / `IPv4` / 起播 `2737ms` / 速度 `600 KB/s` (`iptv-org-kr`)
- **WBC TV** — `1920x1080` / `2.74 Mbps` / `IPv4` / 起播 `3959ms` / 速度 `747 KB/s` (`iptv-org-kr`)
