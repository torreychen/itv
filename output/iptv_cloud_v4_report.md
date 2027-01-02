# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2027-01-02 05:39:51`
- **耗时**: `137.8s`
- **真播 + 清晰度通过率**: `551 / 1795` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 26 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (26 个) |
| 全国卫视 | 36 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (36 个) |
| 河北地方 | 7 | 河北4K、河北农民、邯郸新闻、邯郸科技教育、邢台生活、邢台综合、邯郸公共 |
| 港台频道 | 22 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (22 个) |
| HBO频道 | 12 | HBO Asia、HBO Family Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland) 等 (12 个) |
| BBC频道 | 20 | BBC Alba、BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Turkiye、BBC Earth US 等 (20 个) |
| 欧美新闻财经 | 62 | ABC News、ABC News (Australia)、ABC News (India)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN 等 (62 个) |
| 日本频道 | 7 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、Sakuranbo TV、Weathernews、YTS Yamagata TV |
| 韩国频道 | 20 | ABN、Arirang TV、Arirang TV Korea、Arirang TV UN、Arirang World、EBS Cinema、EBS Musika、EbS 等 (20 个) |

## 淘汰原因统计

- `URLError`: 491 条
- `HTTP 404`: 112 条
- `HTTP 403`: 94 条
- `TimeoutError`: 76 条
- `SD N`: 73 条
- `HTML page`: 63 条
- `slow speed N`: 62 条
- `low bitrate N`: 61 条
- `HTTP 429`: 59 条
- `HTTP 500`: 41 条
- `slow startup N`: 17 条
- `stale stream (2027-01-02)`: 11 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 50 |
| 备用源 · 移动IPv6 | 2 |
| 备用源 · 国内公网(vbskycn) | 4 |
| 备用源 · 国内公网(suxuang) | 7 |
| 备用源 · 国内公网(ChinaIPTV) | 4 |
| 备用源 · 国内公网(Guovin) | 44 |
| 备用源 · 海外官方(Free-TV) | 11 |
| 备用源 · 海外(iptv-org) | 6 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (26)
- **CCTV1** — `1920x1080` / `9.18 Mbps` / `IPv4` / 起播 `1190ms` / 速度 `366 KB/s` (`best-fan-all`)
- **CCTV2** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `2308ms` / 速度 `535 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `9.55 Mbps` / `IPv4` / 起播 `1148ms` / 速度 `306 KB/s` (`best-fan-all`)
- **CCTV4** — `1920x1080` / `3.27 Mbps` / `IPv4` / 起播 `167ms` / 速度 `3402 KB/s` (`iptv-org-index`)
- **CCTV4K** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `360ms` / 速度 `1515 KB/s` (`best-fan-all`)
- **CCTV5** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `355ms` / 速度 `1511 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `1602ms` / 速度 `582 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `9.33 Mbps` / `IPv4` / 起播 `1139ms` / 速度 `379 KB/s` (`best-fan-all`)
- **CCTV7** — `1920x1080` / `8.08 Mbps` / `IPv4` / 起播 `1223ms` / 速度 `386 KB/s` (`best-fan-all`)
- **CCTV8** — `1920x1080` / `9.16 Mbps` / `IPv4` / 起播 `1051ms` / 速度 `329 KB/s` (`best-fan-all`)
- **CCTV9** — `1920x1080` / `7.85 Mbps` / `IPv4` / 起播 `1076ms` / 速度 `429 KB/s` (`best-fan-all`)
- **CCTV10** — `1920x1080` / `3.37 Mbps` / `IPv4` / 起播 `432ms` / 速度 `1427 KB/s` (`best-fan-all`)
- **CCTV11** — `1920x1080` / `10.32 Mbps` / `IPv4` / 起播 `1161ms` / 速度 `247 KB/s` (`best-fan-all`)
- **CCTV12** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1058ms` / 速度 `419 KB/s` (`best-fan-all`)
- **CCTV13** — `1920x1080` / `8.67 Mbps` / `IPv4` / 起播 `1016ms` / 速度 `424 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `9.04 Mbps` / `IPv4` / 起播 `1177ms` / 速度 `374 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `10.66 Mbps` / `IPv4` / 起播 `1181ms` / 速度 `398 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `374ms` / 速度 `670 KB/s` (`Guovin-iptv-api`)
- **CCTV17** — `1920x1080` / `10.47 Mbps` / `IPv4` / 起播 `1082ms` / 速度 `401 KB/s` (`best-fan-all`)
- **CGTN** — `1920x1080` / `5.29 Mbps` / `IPv4` / 起播 `650ms` / 速度 `1001 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.07 Mbps` / `IPv4` / 起播 `1167ms` / 速度 `985 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.02 Mbps` / `IPv4` / 起播 `534ms` / 速度 `1948 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `3.93 Mbps` / `IPv4` / 起播 `1104ms` / 速度 `1741 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `787ms` / 速度 `1743 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.13 Mbps` / `IPv4` / 起播 `631ms` / 速度 `1575 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `1290ms` / 速度 `2333 KB/s` (`iptv-org-index`)

### 全国卫视 (36)
- **北京卫视** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `345ms` / 速度 `2006 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `542ms` / 速度 `1469 KB/s` (`Guovin-iptv-api`)
- **浙江卫视** — `1920x1080` / `3.19 Mbps` / `IPv4` / 起播 `426ms` / 速度 `1223 KB/s` (`Guovin-iptv-api`)
- **江苏卫视** — `3840x2160` / `5.53 Mbps` / `IPv4` / 起播 `2165ms` / 速度 `634 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `10.46 Mbps` / `IPv4` / 起播 `1083ms` / 速度 `412 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `358ms` / 速度 `1458 KB/s` (`Guovin-iptv-api`)
- **广东卫视** — `1920x1080` / `3.65 Mbps` / `IPv4` / 起播 `357ms` / 速度 `1473 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1021ms` / 速度 `438 KB/s` (`best-fan-all`)
- **河北卫视** — `1920x1080` / `9.30 Mbps` / `IPv4` / 起播 `1134ms` / 速度 `396 KB/s` (`best-fan-all`)
- **天津卫视** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `467ms` / 速度 `1935 KB/s` (`best-fan-all`)
- **安徽卫视** — `1920x1080` / `3.75 Mbps` / `IPv4` / 起播 `438ms` / 速度 `1241 KB/s` (`Guovin-iptv-api`)
- **湖北卫视** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `538ms` / 速度 `1498 KB/s` (`Guovin-iptv-api`)
- **黑龙江卫视** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `538ms` / 速度 `1477 KB/s` (`Guovin-iptv-api`)
- **辽宁卫视** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `359ms` / 速度 `1481 KB/s` (`best-fan-all`)
- **四川卫视** — `1920x1080` / `3.37 Mbps` / `IPv4` / 起播 `365ms` / 速度 `1485 KB/s` (`Guovin-iptv-api`)
- **河南卫视** — `1920x1080` / `3.65 Mbps` / `IPv4` / 起播 `470ms` / 速度 `1926 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `423ms` / 速度 `1457 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `284ms` / 速度 `1954 KB/s` (`best-fan-all`)
- **东南卫视** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `468ms` / 速度 `1962 KB/s` (`best-fan-all`)
- **云南卫视** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `347ms` / 速度 `1979 KB/s` (`best-fan-all`)
- **贵州卫视** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1434ms` / 速度 `365 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `3.73 Mbps` / `IPv4` / 起播 `286ms` / 速度 `1825 KB/s` (`best-fan-all`)
- **山西卫视** — `1920x1080` / `3.79 Mbps` / `IPv4` / 起播 `474ms` / 速度 `1949 KB/s` (`best-fan-all`)
- **陕西卫视** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `351ms` / 速度 `1891 KB/s` (`Guovin-iptv-api`)
- **吉林卫视** — `1920x1080` / `3.25 Mbps` / `IPv4` / 起播 `352ms` / 速度 `1529 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `4.92 Mbps` / `IPv4` / 起播 `1815ms` / 速度 `642 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `467ms` / 速度 `1875 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `3.39 Mbps` / `IPv4` / 起播 `354ms` / 速度 `1976 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `356ms` / 速度 `1481 KB/s` (`Guovin-iptv-api`)
- **新疆卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `360ms` / 速度 `1504 KB/s` (`Guovin-iptv-api`)
- **西藏卫视** — `1920x1080` / `2.45 Mbps` / `IPv4` / 起播 `1714ms` / 速度 `716 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.37 Mbps` / `IPv4` / 起播 `1219ms` / 速度 `406 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `3.76 Mbps` / `IPv4` / 起播 `357ms` / 速度 `1500 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.17 Mbps` / `IPv4` / 起播 `363ms` / 速度 `1495 KB/s` (`Guovin-iptv-api`)
- **厦门卫视** — `1280x720` / `0.95 Mbps` / `IPv4` / 起播 `1343ms` / 速度 `490 KB/s` (`Guovin-iptv-api`)
- **金鹰卡通** — `720P` / `3.71 Mbps` / `IPv4` / 起播 `1052ms` / 速度 `412 KB/s` (`best-fan-all`)

### 河北地方 (7)
- **河北4K** — `3840x2160` / `7.44 Mbps` / `IPv4` / 起播 `1527ms` / 速度 `759 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.33 Mbps` / `IPv4` / 起播 `2921ms` / 速度 `501 KB/s` (`vbskycn-ipv4`)
- **邯郸新闻** — `1920x1080` / `0.85 Mbps` / `IPv4` / 起播 `2184ms` / 速度 `478 KB/s` (`vbskycn-ipv4`)
- **邯郸科技教育** — `1920x1080` / `0.98 Mbps` / `IPv4` / 起播 `1617ms` / 速度 `666 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `1.07 Mbps` / `IPv4` / 起播 `2461ms` / 速度 `567 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.98 Mbps` / `IPv4` / 起播 `1784ms` / 速度 `351 KB/s` (`vbskycn-ipv4`)
- **邯郸公共** — `1920x1080` / `1.98 Mbps` / `IPv4` / 起播 `1834ms` / 速度 `709 KB/s` (`vbskycn-ipv4`)

### 港台频道 (22)
- **TVB翡翠台** — `3840x2160` / `15.39 Mbps` / `IPv4` / 起播 `251ms` / 速度 `3078 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `2.59 Mbps` / `IPv4` / 起播 `347ms` / 速度 `2668 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `4.23 Mbps` / `IPv4` / 起播 `320ms` / 速度 `3041 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `2.81 Mbps` / `IPv4` / 起播 `328ms` / 速度 `5556 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.57 Mbps` / `IPv4` / 起播 `196ms` / 速度 `6285 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `1.94 Mbps` / `IPv4` / 起播 `204ms` / 速度 `7329 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `401ms` / 速度 `2665 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `313ms` / 速度 `7153 KB/s` (`suxuang-ipv4`)
- **凤凰香港** — `720P` / `IPv4` / 起播 `430ms` / 速度 `236 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.34 Mbps` / `IPv4` / 起播 `435ms` / 速度 `2928 KB/s` (`suxuang-ipv6`)
- **港台电视32** — `1920x1080` / `5.77 Mbps` / `IPv4` / 起播 `445ms` / 速度 `2547 KB/s` (`suxuang-ipv6`)
- **TVBS亚洲** — `1920x1080` / `1.43 Mbps` / `IPv4` / 起播 `151ms` / 速度 `3038 KB/s` (`Guovin-iptv-api`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `790ms` / 速度 `315 KB/s` (`suxuang-ipv6`)
- **东森超视** — `1920x1080` / `1.28 Mbps` / `IPv4` / 起播 `148ms` / 速度 `2993 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `821ms` / 速度 `303 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.21 Mbps` / `IPv4` / 起播 `301ms` / 速度 `663 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.19 Mbps` / `IPv4` / 起播 `149ms` / 速度 `3058 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.29 Mbps` / `IPv4` / 起播 `1447ms` / 速度 `361 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `193ms` / 速度 `6312 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `514ms` / 速度 `2952 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `391ms` / 速度 `2595 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.51 Mbps` / `IPv4` / 起播 `466ms` / 速度 `2206 KB/s` (`suxuang-ipv4`)

### HBO频道 (12)
- **HBO Asia** — `720P` / `IPv4` / 起播 `672ms` / 速度 `245 KB/s` (`iptv-org-index`)
- **HBO Family Latin America** — `1920x1080` / `2.49 Mbps` / `IPv4` / 起播 `858ms` / 速度 `545 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.22 Mbps` / `IPv4` / 起播 `972ms` / 速度 `453 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.10 Mbps` / `IPv4` / 起播 `1030ms` / 速度 `602 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America** — `1280x720` / `3.67 Mbps` / `IPv4` / 起播 `1864ms` / 速度 `1005 KB/s` (`iptv-org-index`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.74 Mbps` / `IPv4` / 起播 `860ms` / 速度 `575 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.42 Mbps` / `IPv4` / 起播 `948ms` / 速度 `464 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.15 Mbps` / `IPv4` / 起播 `1007ms` / 速度 `626 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `968ms` / 速度 `456 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.30 Mbps` / `IPv4` / 起播 `1299ms` / 速度 `1022 KB/s` (`iptv-org-index`)
- **HBO Pop Latin America** — `1920x1080` / `1.85 Mbps` / `IPv4` / 起播 `582ms` / 速度 `1186 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `2.60 Mbps` / `IPv4` / 起播 `570ms` / 速度 `1179 KB/s` (`iptv-org-index`)

### BBC频道 (20)
- **BBC Alba** — `1920x1080` / `6.35 Mbps` / `IPv4` / 起播 `1248ms` / 速度 `511 KB/s` (`iptv-org-index`)
- **BBC America** — `1920x1080` / `4.03 Mbps` / `IPv4` / 起播 `557ms` / 速度 `647 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `473ms` / 速度 `1591 KB/s` (`iptv-org-index`)
- **BBC Drama US** — `1920x1080` / `4.69 Mbps` / `IPv4` / 起播 `125ms` / 速度 `8357 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.57 Mbps` / `IPv4` / 起播 `351ms` / 速度 `6507 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.27 Mbps` / `IPv4` / 起播 `989ms` / 速度 `443 KB/s` (`iptv-org-index`)
- **BBC Earth Turkiye** — `1280x720` / `1.90 Mbps` / `IPv4` / 起播 `1521ms` / 速度 `989 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `3.96 Mbps` / `IPv4` / 起播 `384ms` / 速度 `2285 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.12 Mbps` / `IPv4` / 起播 `946ms` / 速度 `471 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `157ms` / 速度 `6399 KB/s` (`iptv-org-index`)
- **BBC Four** — `1920x1080` / `7.43 Mbps` / `IPv4` / 起播 `1263ms` / 速度 `508 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.39 Mbps` / `IPv4` / 起播 `476ms` / 速度 `5840 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `3.97 Mbps` / `IPv4` / 起播 `191ms` / 速度 `5768 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `6.15 Mbps` / `IPv4` / 起播 `574ms` / 速度 `4288 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `2.91 Mbps` / `IPv4` / 起播 `1311ms` / 速度 `474 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `3.47 Mbps` / `IPv4` / 起播 `576ms` / 速度 `458 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `7.23 Mbps` / `IPv4` / 起播 `1838ms` / 速度 `682 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.36 Mbps` / `IPv4` / 起播 `593ms` / 速度 `3048 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.43 Mbps` / `IPv4` / 起播 `1241ms` / 速度 `508 KB/s` (`iptv-org-index`)
- **CBBC** — `720P` / `IPv4` / 起播 `442ms` / 速度 `337 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (62)
- **ABC News** — `1280x720` / `1.92 Mbps` / `IPv4` / 起播 `1553ms` / 速度 `3649 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `1.16 Mbps` / `IPv4` / 起播 `1564ms` / 速度 `697 KB/s` (`iptv-org-index`)
- **ABC News (India)** — `1280x720` / `1.35 Mbps` / `IPv4` / 起播 `2580ms` / 速度 `1569 KB/s` (`iptv-org-index`)
- **ABC News Live** — `720P` / `0.77 Mbps` / `IPv4` / 起播 `959ms` / 速度 `6729 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `5.05 Mbps` / `IPv4` / 起播 `1158ms` / 速度 `1574 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.28 Mbps` / `IPv4` / 起播 `459ms` / 速度 `4505 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.35 Mbps` / `IPv4` / 起播 `635ms` / 速度 `5047 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.76 Mbps` / `IPv4` / 起播 `1261ms` / 速度 `1476 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.67 Mbps` / `IPv4` / 起播 `332ms` / 速度 `5033 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `0.82 Mbps` / `IPv4` / 起播 `697ms` / 速度 `1417 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `0.95 Mbps` / `IPv4` / 起播 `2720ms` / 速度 `778 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `5.02 Mbps` / `IPv4` / 起播 `623ms` / 速度 `4991 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `5.37 Mbps` / `IPv4` / 起播 `967ms` / 速度 `2025 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1280x720` / `1.60 Mbps` / `IPv4` / 起播 `485ms` / 速度 `4647 KB/s` (`Free-TV-IPTV`)
- **Bloomberg TV +** — `3840x2160` / `10.57 Mbps` / `IPv4` / 起播 `906ms` / 速度 `1970 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `0.93 Mbps` / `IPv4` / 起播 `611ms` / 速度 `1732 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `5.11 Mbps` / `IPv4` / 起播 `371ms` / 速度 `5552 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `5.30 Mbps` / `IPv4` / 起播 `785ms` / 速度 `3713 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.65 Mbps` / `IPv4` / 起播 `934ms` / 速度 `6057 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `4.85 Mbps` / `IPv4` / 起播 `76ms` / 速度 `6539 KB/s` (`suxuang-ipv6`)
- **CNA International** — `1280x720` / `2.01 Mbps` / `IPv4` / 起播 `3921ms` / 速度 `432 KB/s` (`iptv-org-index`)
- **CNBC Europe** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `178ms` / 速度 `3840 KB/s` (`Free-TV-IPTV`)
- **CNN Headlines** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `824ms` / 速度 `845 KB/s` (`iptv-org-index`)
- **CNN Headlines International** — `720P` / `2.48 Mbps` / `IPv4` / 起播 `345ms` / 速度 `6360 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `4.96 Mbps` / `IPv4` / 起播 `615ms` / 速度 `7128 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `1135ms` / 速度 `2110 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `322ms` / 速度 `2777 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `4.24 Mbps` / `IPv4` / 起播 `353ms` / 速度 `2600 KB/s` (`Free-TV-IPTV`)
- **DW English** — `1920x1080` / `4.68 Mbps` / `IPv4` / 起播 `608ms` / 速度 `1671 KB/s` (`iptv-org-index`)
- **Discovery Channel** — `1920x1080` / `5.60 Mbps` / `IPv4` / 起播 `1143ms` / 速度 `989 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (Bulgaria)** — `720P` / `IPv4` / 起播 `743ms` / 速度 `277 KB/s` (`iptv-org-index`)
- **Discovery Channel (Russia)** — `1920x1080` / `5.08 Mbps` / `IPv4` / 起播 `1541ms` / 速度 `403 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `3.43 Mbps` / `IPv4` / 起播 `518ms` / 速度 `1201 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `9.20 Mbps` / `IPv4` / 起播 `564ms` / 速度 `514 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `1.70 Mbps` / `IPv4` / 起播 `1859ms` / 速度 `337 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.52 Mbps` / `IPv4` / 起播 `2007ms` / 速度 `669 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `2.46 Mbps` / `IPv4` / 起播 `1546ms` / 速度 `473 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.57 Mbps` / `IPv4` / 起播 `257ms` / 速度 `6644 KB/s` (`Free-TV-IPTV`)
- **Fox News International** — `1920x1080` / `5.52 Mbps` / `IPv4` / 起播 `838ms` / 速度 `639 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `5.06 Mbps` / `IPv4` / 起播 `343ms` / 速度 `3271 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `8.39 Mbps` / `IPv4` / 起播 `529ms` / 速度 `966 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `4.50 Mbps` / `IPv4` / 起播 `945ms` / 速度 `5179 KB/s` (`iptv-org-index`)
- **France 24** — `1920x1080` / `5.37 Mbps` / `IPv4` / 起播 `374ms` / 速度 `4473 KB/s` (`iptv-org-index`)
- **Investigation Discovery (India)** — `1920x1080` / `1.46 Mbps` / `IPv4` / 起播 `3357ms` / 速度 `333 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.06 Mbps` / `IPv4` / 起播 `1030ms` / 速度 `4733 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `5.15 Mbps` / `IPv4` / 起播 `263ms` / 速度 `5161 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `5.15 Mbps` / `IPv4` / 起播 `371ms` / 速度 `6144 KB/s` (`Free-TV-IPTV`)
- **National Geographic (Turkiye)** — `1280x720` / `1.97 Mbps` / `IPv4` / 起播 `1109ms` / 速度 `990 KB/s` (`iptv-org-index`)
- **National Geographic (United States)** — `1920x1080` / `7.13 Mbps` / `IPv4` / 起播 `592ms` / 速度 `780 KB/s` (`iptv-org-index`)
- **National Geographic Wild (Turkiye)** — `1280x720` / `2.75 Mbps` / `IPv4` / 起播 `1455ms` / 速度 `990 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `2.40 Mbps` / `IPv4` / 起播 `576ms` / 速度 `433 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `2.99 Mbps` / `IPv4` / 起播 `253ms` / 速度 `6260 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.46 Mbps` / `IPv4` / 起播 `327ms` / 速度 `5897 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `0.82 Mbps` / `IPv4` / 起播 `280ms` / 速度 `6446 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `2.12 Mbps` / `IPv4` / 起播 `307ms` / 速度 `3268 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `2.79 Mbps` / `IPv4` / 起播 `333ms` / 速度 `3078 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `268ms` / 速度 `5408 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `510ms` / 速度 `7667 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `332ms` / 速度 `3094 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.54 Mbps` / `IPv4` / 起播 `1439ms` / 速度 `2118 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `5.04 Mbps` / `IPv4` / 起播 `169ms` / 速度 `3919 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `3.53 Mbps` / `IPv4` / 起播 `1798ms` / 速度 `602 KB/s` (`Free-TV-IPTV`)

### 日本频道 (7)
- **Animax Asia India** — `1920x1080` / `5.18 Mbps` / `IPv4` / 起播 `896ms` / 速度 `683 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.66 Mbps` / `IPv4` / 起播 `1283ms` / 速度 `2148 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.56 Mbps` / `IPv4` / 起播 `1009ms` / 速度 `1739 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `4.11 Mbps` / `IPv4` / 起播 `2473ms` / 速度 `439 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `17.27 Mbps` / `IPv4` / 起播 `786ms` / 速度 `1782 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.33 Mbps` / `IPv4` / 起播 `1564ms` / 速度 `802 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `15.82 Mbps` / `IPv4` / 起播 `1127ms` / 速度 `1526 KB/s` (`iptv-org-jp`)

### 韩国频道 (20)
- **ABN** — `1280x720` / `1.21 Mbps` / `IPv4` / 起播 `2274ms` / 速度 `726 KB/s` (`iptv-org-kr`)
- **Arirang TV** — `1920x1080` / `3.33 Mbps` / `IPv4` / 起播 `1732ms` / 速度 `653 KB/s` (`suxuang-ipv6`)
- **Arirang TV Korea** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `2548ms` / 速度 `412 KB/s` (`iptv-org-kr`)
- **Arirang TV UN** — `1920x1080` / `3.22 Mbps` / `IPv4` / 起播 `1593ms` / 速度 `808 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.61 Mbps` / `IPv4` / 起播 `1963ms` / 速度 `447 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.38 Mbps` / `IPv4` / 起播 `986ms` / 速度 `1479 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.49 Mbps` / `IPv4` / 起播 `984ms` / 速度 `1483 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `9.76 Mbps` / `IPv4` / 起播 `1437ms` / 速度 `1847 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `9.91 Mbps` / `IPv4` / 起播 `743ms` / 速度 `6140 KB/s` (`iptv-org-index`)
- **Gugak TV** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `3789ms` / 速度 `781 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.44 Mbps` / `IPv4` / 起播 `2021ms` / 速度 `702 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `3.93 Mbps` / `IPv4` / 起播 `1318ms` / 速度 `261 KB/s` (`iptv-org-kr`)
- **KTV (South Korea)** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `2638ms` / 速度 `887 KB/s` (`iptv-org-kr`)
- **NBS** — `1280x720` / `0.82 Mbps` / `IPv4` / 起播 `3408ms` / 速度 `267 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.22 Mbps` / `IPv4` / 起播 `1300ms` / 速度 `708 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.76 Mbps` / `IPv4` / 起播 `462ms` / 速度 `2302 KB/s` (`iptv-org-kr`)
- **TBS TV** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `2828ms` / 速度 `444 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `3.90 Mbps` / `IPv4` / 起播 `2000ms` / 速度 `483 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.07 Mbps` / `IPv4` / 起播 `2174ms` / 速度 `447 KB/s` (`iptv-org-kr`)
- **WBC TV** — `1920x1080` / `2.66 Mbps` / `IPv4` / 起播 `2307ms` / 速度 `541 KB/s` (`iptv-org-kr`)
