# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-20 17:07:21`
- **耗时**: `131.7s`
- **真播 + 清晰度通过率**: `602 / 1864` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 28 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (28 个) |
| 全国卫视 | 38 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (38 个) |
| 河北地方 | 1 | 河北4K |
| 港台频道 | 21 | TVB翡翠台、TVB明珠台、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯、港台电视31 等 (21 个) |
| HBO频道 | 14 | HBO Asia、HBO Family Latin America HD、HBO Signature Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland) 等 (14 个) |
| BBC频道 | 19 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth Middle East、BBC Earth US 等 (19 个) |
| 欧美新闻财经 | 61 | ABC News、ABC News (Australia)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg 等 (61 个) |
| 日本频道 | 7 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 18 | ABN、Arirang TV、Arirang UN、Arirang World、EBS Cinema、EBS Musika、EbS、EbS+ 等 (18 个) |

## 淘汰原因统计

- `URLError`: 503 条
- `HTTP 404`: 120 条
- `SD N`: 116 条
- `HTTP 403`: 105 条
- `TimeoutError`: 65 条
- `HTML page`: 63 条
- `slow speed N`: 62 条
- `HTTP 429`: 51 条
- `HTTP 500`: 41 条
- `low bitrate N`: 30 条
- `VOD/loop playlist`: 13 条
- `stale stream (2026-12-20)`: 12 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 53 |
| 备用源 · 移动IPv6 | 4 |
| 备用源 · 国内公网(vbskycn) | 9 |
| 备用源 · 国内公网(suxuang) | 7 |
| 备用源 · 国内公网(ChinaIPTV) | 2 |
| 备用源 · 国内公网(Guovin) | 47 |
| 备用源 · 海外官方(Free-TV) | 11 |
| 备用源 · 海外(iptv-org) | 10 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (28)
- **CCTV1** — `1920x1080` / `9.99 Mbps` / `IPv4` / 起播 `1106ms` / 速度 `417 KB/s` (`best-fan-all`)
- **CCTV2** — `1920x1080` / `9.33 Mbps` / `IPv4` / 起播 `1042ms` / 速度 `420 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `7.89 Mbps` / `IPv4` / 起播 `909ms` / 速度 `493 KB/s` (`best-fan-all`)
- **CCTV4** — `1920x1080` / `9.01 Mbps` / `IPv4` / 起播 `1320ms` / 速度 `394 KB/s` (`best-fan-all`)
- **CCTV4K** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `417ms` / 速度 `1504 KB/s` (`best-fan-all`)
- **CCTV5** — `1920x1080` / `8.82 Mbps` / `IPv4` / 起播 `1036ms` / 速度 `433 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `413ms` / 速度 `1518 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `2.83 Mbps` / `IPv4` / 起播 `531ms` / 速度 `1520 KB/s` (`best-fan-all`)
- **CCTV7** — `1920x1080` / `8.74 Mbps` / `IPv4` / 起播 `886ms` / 速度 `396 KB/s` (`best-fan-all`)
- **CCTV8** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `417ms` / 速度 `1550 KB/s` (`best-fan-all`)
- **CCTV9** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `418ms` / 速度 `1520 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1167ms` / 速度 `355 KB/s` (`best-fan-all`)
- **CCTV11** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `869ms` / 速度 `513 KB/s` (`best-fan-all`)
- **CCTV12** — `1920x1080` / `9.13 Mbps` / `IPv4` / 起播 `1025ms` / 速度 `426 KB/s` (`best-fan-all`)
- **CCTV13** — `1920x1080` / `10.43 Mbps` / `IPv4` / 起播 `1020ms` / 速度 `427 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `9.39 Mbps` / `IPv4` / 起播 `1011ms` / 速度 `441 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `928ms` / 速度 `497 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `3.87 Mbps` / `IPv4` / 起播 `353ms` / 速度 `1524 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1227ms` / 速度 `332 KB/s` (`best-fan-all`)
- **CCTV文化精品** — `720P` / `IPv4` / 起播 `517ms` / 速度 `244 KB/s` (`vbskycn-ipv4`)
- **CCTV风云剧场** — `1920x1080` / `8.90 Mbps` / `IPv4` / 起播 `960ms` / 速度 `359 KB/s` (`suxuang-ipv6`)
- **CGTN** — `1920x1080` / `5.35 Mbps` / `IPv4` / 起播 `766ms` / 速度 `2021 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `645ms` / 速度 `2154 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.12 Mbps` / `IPv4` / 起播 `877ms` / 速度 `998 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `1157ms` / 速度 `2021 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `753ms` / 速度 `1910 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `1352ms` / 速度 `1756 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `726ms` / 速度 `2039 KB/s` (`iptv-org-index`)

### 全国卫视 (38)
- **北京卫视** — `1920x1080` / `3.19 Mbps` / `IPv4` / 起播 `287ms` / 速度 `2012 KB/s` (`Guovin-iptv-api`)
- **湖南卫视** — `3840x2160` / `1.04 Mbps` / `IPv4` / 起播 `1220ms` / 速度 `1686 KB/s` (`vbskycn-ipv4`)
- **浙江卫视** — `1920x1080` / `8.02 Mbps` / `IPv4` / 起播 `1017ms` / 速度 `441 KB/s` (`best-fan-all`)
- **江苏卫视** — `3840x2160` / `4.30 Mbps` / `IPv4` / 起播 `2632ms` / 速度 `486 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `3.50 Mbps` / `IPv4` / 起播 `353ms` / 速度 `1501 KB/s` (`Guovin-iptv-api`)
- **深圳卫视** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `352ms` / 速度 `1553 KB/s` (`Guovin-iptv-api`)
- **广东卫视** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `353ms` / 速度 `1533 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `458ms` / 速度 `1993 KB/s` (`Guovin-iptv-api`)
- **河北卫视** — `3840x2160` / `7.42 Mbps` / `IPv4` / 起播 `1484ms` / 速度 `795 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `9.50 Mbps` / `IPv4` / 起播 `919ms` / 速度 `473 KB/s` (`best-fan-all`)
- **安徽卫视** — `1920x1080` / `9.10 Mbps` / `IPv4` / 起播 `1303ms` / 速度 `397 KB/s` (`best-fan-all`)
- **湖北卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1244ms` / 速度 `425 KB/s` (`best-fan-all`)
- **黑龙江卫视** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1250ms` / 速度 `283 KB/s` (`best-fan-all`)
- **辽宁卫视** — `1920x1080` / `3.33 Mbps` / `IPv4` / 起播 `354ms` / 速度 `1483 KB/s` (`Guovin-iptv-api`)
- **四川卫视** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `415ms` / 速度 `1532 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `3.79 Mbps` / `IPv4` / 起播 `420ms` / 速度 `1464 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — `1920x1080` / `8.31 Mbps` / `IPv4` / 起播 `1007ms` / 速度 `449 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `3.77 Mbps` / `IPv4` / 起播 `416ms` / 速度 `1504 KB/s` (`Guovin-iptv-api`)
- **东南卫视** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `281ms` / 速度 `1979 KB/s` (`best-fan-all`)
- **云南卫视** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `344ms` / 速度 `2005 KB/s` (`best-fan-all`)
- **贵州卫视** — `1920x1080` / `9.01 Mbps` / `IPv4` / 起播 `1239ms` / 速度 `427 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `417ms` / 速度 `1518 KB/s` (`best-fan-all`)
- **山西卫视** — `1920x1080` / `10.25 Mbps` / `IPv4` / 起播 `1042ms` / 速度 `445 KB/s` (`vbskycn-ipv4`)
- **陕西卫视** — `1920x1080` / `3.70 Mbps` / `IPv4` / 起播 `356ms` / 速度 `1536 KB/s` (`best-fan-all`)
- **吉林卫视** — `1920x1080` / `7.98 Mbps` / `IPv4` / 起播 `1685ms` / 速度 `418 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `3.35 Mbps` / `IPv4` / 起播 `427ms` / 速度 `1566 KB/s` (`Guovin-iptv-api`)
- **宁夏卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `422ms` / 速度 `1513 KB/s` (`Guovin-iptv-api`)
- **青海卫视** — `1920x1080` / `3.64 Mbps` / `IPv4` / 起播 `460ms` / 速度 `1999 KB/s` (`Guovin-iptv-api`)
- **甘肃卫视** — `1920x1080` / `3.10 Mbps` / `IPv4` / 起播 `355ms` / 速度 `1454 KB/s` (`best-fan-all`)
- **新疆卫视** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `417ms` / 速度 `1525 KB/s` (`best-fan-all`)
- **西藏卫视** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `282ms` / 速度 `2002 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `1437ms` / 速度 `472 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `420ms` / 速度 `1535 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `3.86 Mbps` / `IPv4` / 起播 `359ms` / 速度 `1461 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `417ms` / 速度 `1478 KB/s` (`best-fan-all`)
- **厦门卫视** — `1280x720` / `0.87 Mbps` / `IPv4` / 起播 `2498ms` / 速度 `1508 KB/s` (`Guovin-iptv-api`)
- **延边卫视** — `1920x1080` / `1.87 Mbps` / `IPv4` / 起播 `4069ms` / 速度 `2198 KB/s` (`best-fan-all`)
- **金鹰卡通** — `720P` / `3.68 Mbps` / `IPv4` / 起播 `1025ms` / 速度 `422 KB/s` (`best-fan-all`)

### 河北地方 (1)
- **河北4K** — `3840x2160` / `7.43 Mbps` / `IPv4` / 起播 `1085ms` / 速度 `822 KB/s` (`suxuang-ipv4`)

### 港台频道 (21)
- **TVB翡翠台** — `3840x2160` / `15.62 Mbps` / `IPv4` / 起播 `500ms` / 速度 `2683 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `5.25 Mbps` / `IPv4` / 起播 `312ms` / 速度 `7965 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `2.95 Mbps` / `IPv4` / 起播 `233ms` / 速度 `6502 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.62 Mbps` / `IPv4` / 起播 `199ms` / 速度 `5923 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `331ms` / 速度 `6609 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `542ms` / 速度 `3234 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.79 Mbps` / `IPv4` / 起播 `300ms` / 速度 `5820 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.28 Mbps` / `IPv4` / 起播 `292ms` / 速度 `2073 KB/s` (`suxuang-ipv4`)
- **港台电视32** — `1920x1080` / `5.40 Mbps` / `IPv4` / 起播 `284ms` / 速度 `2081 KB/s` (`suxuang-ipv4`)
- **TVBS亚洲** — `1920x1080` / `2.77 Mbps` / `IPv4` / 起播 `154ms` / 速度 `2918 KB/s` (`Guovin-iptv-api`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `799ms` / 速度 `321 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `992ms` / 速度 `275 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.13 Mbps` / `IPv4` / 起播 `154ms` / 速度 `2908 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `803ms` / 速度 `311 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.18 Mbps` / `IPv4` / 起播 `192ms` / 速度 `1070 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.24 Mbps` / `IPv4` / 起播 `152ms` / 速度 `3828 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.24 Mbps` / `IPv4` / 起播 `1435ms` / 速度 `319 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `176ms` / 速度 `6028 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.73 Mbps` / `IPv4` / 起播 `447ms` / 速度 `6200 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `331ms` / 速度 `4574 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `383ms` / 速度 `3367 KB/s` (`suxuang-ipv4`)

### HBO频道 (14)
- **HBO Asia** — `720P` / `IPv4` / 起播 `646ms` / 速度 `252 KB/s` (`iptv-org-index`)
- **HBO Family Latin America HD** — `1920x1080` / `4.34 Mbps` / `IPv4` / 起播 `2098ms` / 速度 `744 KB/s` (`iptv-org-index`)
- **HBO Signature Latin America** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `1798ms` / 速度 `691 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `926ms` / 速度 `471 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.05 Mbps` / `IPv4` / 起播 `1018ms` / 速度 `612 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.48 Mbps` / `IPv4` / 起播 `826ms` / 速度 `783 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `948ms` / 速度 `474 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.18 Mbps` / `IPv4` / 起播 `1025ms` / 速度 `559 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.20 Mbps` / `IPv4` / 起播 `927ms` / 速度 `473 KB/s` (`iptv-org-index`)
- **HBO Latin America** — `1920x1080` / `3.02 Mbps` / `IPv4` / 起播 `1958ms` / 速度 `720 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.72 Mbps` / `IPv4` / 起播 `1371ms` / 速度 `1019 KB/s` (`iptv-org-index`)
- **HBO Pop Latin America** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `1781ms` / 速度 `716 KB/s` (`iptv-org-index`)
- **HBO Xtreme Latin America** — `1920x1080` / `3.50 Mbps` / `IPv4` / 起播 `1822ms` / 速度 `534 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `2.98 Mbps` / `IPv4` / 起播 `1769ms` / 速度 `561 KB/s` (`iptv-org-index`)

### BBC频道 (19)
- **BBC America** — `1920x1080` / `4.52 Mbps` / `IPv4` / 起播 `506ms` / 速度 `1249 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `442ms` / 速度 `2493 KB/s` (`iptv-org-index`)
- **BBC Drama US** — `1920x1080` / `4.38 Mbps` / `IPv4` / 起播 `136ms` / 速度 `8222 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.54 Mbps` / `IPv4` / 起播 `394ms` / 速度 `5572 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `1985ms` / 速度 `482 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.78 Mbps` / `IPv4` / 起播 `914ms` / 速度 `489 KB/s` (`iptv-org-index`)
- **BBC Earth Middle East** — `1920x1080` / `7.04 Mbps` / `IPv4` / 起播 `1991ms` / 速度 `406 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `1437ms` / 速度 `1312 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.18 Mbps` / `IPv4` / 起播 `904ms` / 速度 `484 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `3.90 Mbps` / `IPv4` / 起播 `123ms` / 速度 `7499 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.54 Mbps` / `IPv4` / 起播 `591ms` / 速度 `3105 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `150ms` / 速度 `7723 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.39 Mbps` / `IPv4` / 起播 `187ms` / 速度 `5044 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `1278ms` / 速度 `487 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `4.06 Mbps` / `IPv4` / 起播 `509ms` / 速度 `1204 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.39 Mbps` / `IPv4` / 起播 `1812ms` / 速度 `658 KB/s` (`iptv-org-index`)
- **BBC One** — `1280x720` / `5.28 Mbps` / `IPv4` / 起播 `2370ms` / 速度 `661 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.34 Mbps` / `IPv4` / 起播 `972ms` / 速度 `2782 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.39 Mbps` / `IPv4` / 起播 `1602ms` / 速度 `662 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (61)
- **ABC News** — `1280x720` / `1.30 Mbps` / `IPv4` / 起播 `2334ms` / 速度 `624 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `1.14 Mbps` / `IPv4` / 起播 `1350ms` / 速度 `696 KB/s` (`iptv-org-index`)
- **ABC News Live** — `1920x1080` / `4.73 Mbps` / `IPv4` / 起播 `741ms` / 速度 `2718 KB/s` (`suxuang-ipv6`)
- **ABC News Live 1** — `1920x1080` / `5.11 Mbps` / `IPv4` / 起播 `1553ms` / 速度 `1925 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.35 Mbps` / `IPv4` / 起播 `234ms` / 速度 `5033 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.30 Mbps` / `IPv4` / 起播 `1605ms` / 速度 `4705 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.83 Mbps` / `IPv4` / 起播 `968ms` / 速度 `596 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.78 Mbps` / `IPv4` / 起播 `206ms` / 速度 `5627 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.53 Mbps` / `IPv4` / 起播 `629ms` / 速度 `1379 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `0.94 Mbps` / `IPv4` / 起播 `2542ms` / 速度 `753 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `2.29 Mbps` / `IPv4` / 起播 `518ms` / 速度 `2333 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `5.36 Mbps` / `IPv4` / 起播 `529ms` / 速度 `4410 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1920x1080` / `3.77 Mbps` / `IPv4` / 起播 `503ms` / 速度 `1248 KB/s` (`iptv-org-index`)
- **Bloomberg TV +** — `3840x2160` / `10.28 Mbps` / `IPv4` / 起播 `1124ms` / 速度 `1830 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.54 Mbps` / `IPv4` / 起播 `721ms` / 速度 `1255 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `5.59 Mbps` / `IPv4` / 起播 `472ms` / 速度 `5106 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `862ms` / 速度 `5957 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.40 Mbps` / `IPv4` / 起播 `310ms` / 速度 `7141 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `4.54 Mbps` / `IPv4` / 起播 `274ms` / 速度 `4917 KB/s` (`suxuang-ipv6`)
- **CNBC Europe** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `321ms` / 速度 `1460 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `627ms` / 速度 `1907 KB/s` (`iptv-org-index`)
- **CNBC-e** — `1920x1080` / `2.51 Mbps` / `IPv4` / 起播 `3095ms` / 速度 `585 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.10 Mbps` / `IPv4` / 起播 `650ms` / 速度 `1902 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.72 Mbps` / `IPv4` / 起播 `1882ms` / 速度 `5275 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.23 Mbps` / `IPv4` / 起播 `1187ms` / 速度 `2165 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.11 Mbps` / `IPv4` / 起播 `136ms` / 速度 `5479 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `4.53 Mbps` / `IPv4` / 起播 `303ms` / 速度 `4622 KB/s` (`Free-TV-IPTV`)
- **DW English** — `1920x1080` / `5.30 Mbps` / `IPv4` / 起播 `444ms` / 速度 `4845 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `5.02 Mbps` / `IPv4` / 起播 `1381ms` / 速度 `1088 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (France)** — `1920x1080` / `5.04 Mbps` / `IPv4` / 起播 `1499ms` / 速度 `383 KB/s` (`iptv-org-index`)
- **Discovery Channel (Norway)** — `1280x720` / `4.49 Mbps` / `IPv4` / 起播 `1588ms` / 速度 `461 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.81 Mbps` / `IPv4` / 起播 `1237ms` / 速度 `508 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `4.94 Mbps` / `IPv4` / 起播 `501ms` / 速度 `1249 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `2.49 Mbps` / `IPv4` / 起播 `507ms` / 速度 `1242 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `4.39 Mbps` / `IPv4` / 起播 `1859ms` / 速度 `331 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.50 Mbps` / `IPv4` / 起播 `2540ms` / 速度 `648 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `1.68 Mbps` / `IPv4` / 起播 `1458ms` / 速度 `489 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.54 Mbps` / `IPv4` / 起播 `1457ms` / 速度 `6334 KB/s` (`Free-TV-IPTV`)
- **Fox Soul** — `1920x1080` / `5.09 Mbps` / `IPv4` / 起播 `342ms` / 速度 `2802 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `1.75 Mbps` / `IPv4` / 起播 `1308ms` / 速度 `485 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `4.92 Mbps` / `IPv4` / 起播 `1077ms` / 速度 `1283 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.22 Mbps` / `IPv4` / 起播 `217ms` / 速度 `2424 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `4.92 Mbps` / `IPv4` / 起播 `519ms` / 速度 `2157 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.16 Mbps` / `IPv4` / 起播 `218ms` / 速度 `2465 KB/s` (`iptv-org-index`)
- **France 24 English** — `1920x1080` / `5.50 Mbps` / `IPv4` / 起播 `3600ms` / 速度 `586 KB/s` (`iptv-org-index`)
- **Investigation Discovery Europe** — `1280x720` / `3.31 Mbps` / `IPv4` / 起播 `1768ms` / 速度 `375 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.55 Mbps` / `IPv4` / 起播 `746ms` / 速度 `5235 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.70 Mbps` / `IPv4` / 起播 `263ms` / 速度 `7131 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.70 Mbps` / `IPv4` / 起播 `404ms` / 速度 `4546 KB/s` (`Free-TV-IPTV`)
- **National Geographic (Sweden)** — `1920x1080` / `5.79 Mbps` / `IPv4` / 起播 `2219ms` / 速度 `440 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `2.97 Mbps` / `IPv4` / 起播 `504ms` / 速度 `1228 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `4.10 Mbps` / `IPv4` / 起播 `301ms` / 速度 `8561 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `321ms` / 速度 `6061 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `2.57 Mbps` / `IPv4` / 起播 `293ms` / 速度 `7757 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `3.03 Mbps` / `IPv4` / 起播 `243ms` / 速度 `7957 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `3.46 Mbps` / `IPv4` / 起播 `252ms` / 速度 `6964 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.37 Mbps` / `IPv4` / 起播 `259ms` / 速度 `6332 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.47 Mbps` / `IPv4` / 起播 `290ms` / 速度 `8875 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `183ms` / 速度 `7804 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `5.36 Mbps` / `IPv4` / 起播 `1788ms` / 速度 `3208 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `149ms` / 速度 `4414 KB/s` (`Free-TV-IPTV`)

### 日本频道 (7)
- **Animax Asia India** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `962ms` / 速度 `740 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `13.37 Mbps` / `IPv4` / 起播 `1334ms` / 速度 `1873 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.48 Mbps` / `IPv4` / 起播 `414ms` / 速度 `7163 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `5.44 Mbps` / `IPv4` / 起播 `3027ms` / 速度 `552 KB/s` (`iptv-org-index`)
- **TV-U Yamagata** — `1440x1080` / `16.11 Mbps` / `IPv4` / 起播 `1023ms` / 速度 `2024 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.50 Mbps` / `IPv4` / 起播 `793ms` / 速度 `5305 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `16.28 Mbps` / `IPv4` / 起播 `822ms` / 速度 `6631 KB/s` (`iptv-org-jp`)

### 韩国频道 (18)
- **ABN** — `1280x720` / `1.22 Mbps` / `IPv4` / 起播 `2382ms` / 速度 `733 KB/s` (`iptv-org-kr`)
- **Arirang TV** — `1920x1080` / `3.75 Mbps` / `IPv4` / 起播 `2114ms` / 速度 `446 KB/s` (`suxuang-ipv6`)
- **Arirang UN** — `1920x1080` / `3.26 Mbps` / `IPv4` / 起播 `1998ms` / 速度 `791 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.62 Mbps` / `IPv4` / 起播 `2232ms` / 速度 `438 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.53 Mbps` / `IPv4` / 起播 `1015ms` / 速度 `1683 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.79 Mbps` / `IPv4` / 起播 `1022ms` / 速度 `1638 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `11.15 Mbps` / `IPv4` / 起播 `1325ms` / 速度 `1730 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `9.98 Mbps` / `IPv4` / 起播 `634ms` / 速度 `1996 KB/s` (`iptv-org-index`)
- **Gugak TV** — `1920x1080` / `4.38 Mbps` / `IPv4` / 起播 `3096ms` / 速度 `647 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.70 Mbps` / `IPv4` / 起播 `2034ms` / 速度 `648 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `4.14 Mbps` / `IPv4` / 起播 `1318ms` / 速度 `383 KB/s` (`iptv-org-kr`)
- **KTV (South Korea)** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `2615ms` / 速度 `898 KB/s` (`iptv-org-kr`)
- **NBS** — `1280x720` / `1.93 Mbps` / `IPv4` / 起播 `3209ms` / 速度 `274 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.10 Mbps` / `IPv4` / 起播 `1348ms` / 速度 `618 KB/s` (`iptv-org-kr`)
- **OUN** — `1920x1080` / `2.22 Mbps` / `IPv4` / 起播 `3076ms` / 速度 `734 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.64 Mbps` / `IPv4` / 起播 `464ms` / 速度 `2318 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `5.07 Mbps` / `IPv4` / 起播 `2019ms` / 速度 `431 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.27 Mbps` / `IPv4` / 起播 `2178ms` / 速度 `533 KB/s` (`iptv-org-kr`)
