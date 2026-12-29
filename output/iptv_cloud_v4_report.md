# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-29 14:50:28`
- **耗时**: `149.7s`
- **真播 + 清晰度通过率**: `529 / 1844` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 26 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (26 个) |
| 全国卫视 | 34 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (34 个) |
| 河北地方 | 6 | 河北4K、河北农民、邯郸新闻、邯郸科技教育、邢台生活、邢台综合 |
| 港台频道 | 20 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (20 个) |
| HBO频道 | 11 | HBO Family Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO (Czech Republic) 等 (11 个) |
| BBC频道 | 20 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth US、BBC First Turkiye 等 (20 个) |
| 欧美新闻财经 | 64 | ABC News、ABC News (Australia)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg 等 (64 个) |
| 日本频道 | 8 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、Sakuranbo TV、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 17 | ABN、Arirang TV、Arirang TV Korea、Arirang TV UN、Arirang World、EBS Cinema、EBS Musika、EbS 等 (17 个) |

## 淘汰原因统计

- `URLError`: 493 条
- `HTTP 404`: 119 条
- `HTTP 403`: 106 条
- `slow speed N`: 97 条
- `SD N`: 93 条
- `TimeoutError`: 70 条
- `slow startup N`: 66 条
- `HTML page`: 64 条
- `HTTP 500`: 41 条
- `HTTP 429`: 38 条
- `low bitrate N`: 30 条
- `VOD/loop playlist`: 12 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 50 |
| 备用源 · 移动IPv6 | 4 |
| 备用源 · 国内公网(vbskycn) | 6 |
| 备用源 · 国内公网(suxuang) | 7 |
| 备用源 · 国内公网(ChinaIPTV) | 3 |
| 备用源 · 国内公网(Guovin) | 47 |
| 备用源 · 海外官方(Free-TV) | 10 |
| 备用源 · 海外(iptv-org) | 8 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (26)
- **CCTV1** — `1920x1080` / `3.17 Mbps` / `IPv4` / 起播 `242ms` / 速度 `2882 KB/s` (`best-fan-all`)
- **CCTV2** — `1920x1080` / `7.78 Mbps` / `IPv4` / 起播 `1236ms` / 速度 `464 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1488ms` / 速度 `355 KB/s` (`best-fan-all`)
- **CCTV4** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1490ms` / 速度 `230 KB/s` (`best-fan-all`)
- **CCTV4K** — `4K` / `37.86 Mbps` / `IPv4` / 起播 `1932ms` / 速度 `358 KB/s` (`vbskycn-ipv4`)
- **CCTV5** — `1920x1080` / `8.78 Mbps` / `IPv4` / 起播 `1259ms` / 速度 `258 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `1480ms` / 速度 `391 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `2.84 Mbps` / `IPv4` / 起播 `303ms` / 速度 `3015 KB/s` (`Guovin-iptv-api`)
- **CCTV7** — `1920x1080` / `3.57 Mbps` / `IPv4` / 起播 `239ms` / 速度 `3259 KB/s` (`Guovin-iptv-api`)
- **CCTV8** — `1920x1080` / `9.11 Mbps` / `IPv4` / 起播 `1279ms` / 速度 `270 KB/s` (`best-fan-all`)
- **CCTV9** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `324ms` / 速度 `2692 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `236ms` / 速度 `3295 KB/s` (`Guovin-iptv-api`)
- **CCTV11** — `1920x1080` / `3.76 Mbps` / `IPv4` / 起播 `238ms` / 速度 `3138 KB/s` (`Guovin-iptv-api`)
- **CCTV12** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1483ms` / 速度 `480 KB/s` (`best-fan-all`)
- **CCTV13** — `1920x1080` / `8.64 Mbps` / `IPv4` / 起播 `1251ms` / 速度 `477 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `3.37 Mbps` / `IPv4` / 起播 `233ms` / 速度 `2948 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `3.33 Mbps` / `IPv4` / 起播 `241ms` / 速度 `2983 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `3.87 Mbps` / `IPv4` / 起播 `266ms` / 速度 `2665 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `298ms` / 速度 `3049 KB/s` (`Guovin-iptv-api`)
- **CGTN** — `1920x1080` / `5.28 Mbps` / `IPv4` / 起播 `312ms` / 速度 `17087 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `413ms` / 速度 `3306 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.27 Mbps` / `IPv4` / 起播 `380ms` / 速度 `12858 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `1451ms` / 速度 `1636 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.53 Mbps` / `IPv4` / 起播 `268ms` / 速度 `3329 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `1975ms` / 速度 `6391 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.10 Mbps` / `IPv4` / 起播 `898ms` / 速度 `6939 KB/s` (`iptv-org-index`)

### 全国卫视 (34)
- **北京卫视** — `1920x1080` / `8.65 Mbps` / `IPv4` / 起播 `1265ms` / 速度 `357 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `3.73 Mbps` / `IPv4` / 起播 `295ms` / 速度 `2513 KB/s` (`Guovin-iptv-api`)
- **浙江卫视** — `1920x1080` / `9.58 Mbps` / `IPv4` / 起播 `1252ms` / 速度 `474 KB/s` (`best-fan-all`)
- **江苏卫视** — `3840x2160` / `5.41 Mbps` / `IPv4` / 起播 `3435ms` / 速度 `355 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `8.11 Mbps` / `IPv4` / 起播 `1210ms` / 速度 `493 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1481ms` / 速度 `473 KB/s` (`best-fan-all`)
- **广东卫视** — `1920x1080` / `3.37 Mbps` / `IPv4` / 起播 `251ms` / 速度 `2724 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `10.52 Mbps` / `IPv4` / 起播 `1368ms` / 速度 `418 KB/s` (`best-fan-all`)
- **河北卫视** — `1920x1080` / `8.52 Mbps` / `IPv4` / 起播 `1312ms` / 速度 `469 KB/s` (`best-fan-all`)
- **天津卫视** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `259ms` / 速度 `3771 KB/s` (`best-fan-all`)
- **安徽卫视** — `1920x1080` / `8.23 Mbps` / `IPv4` / 起播 `1220ms` / 速度 `369 KB/s` (`best-fan-all`)
- **湖北卫视** — `1920x1080` / `10.39 Mbps` / `IPv4` / 起播 `1442ms` / 速度 `392 KB/s` (`best-fan-all`)
- **黑龙江卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `256ms` / 速度 `3789 KB/s` (`best-fan-all`)
- **辽宁卫视** — `1920x1080` / `10.23 Mbps` / `IPv4` / 起播 `1396ms` / 速度 `410 KB/s` (`best-fan-all`)
- **四川卫视** — `1920x1080` / `9.22 Mbps` / `IPv4` / 起播 `1205ms` / 速度 `487 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `9.30 Mbps` / `IPv4` / 起播 `1271ms` / 速度 `451 KB/s` (`best-fan-all`)
- **江西卫视** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `246ms` / 速度 `2646 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `7.64 Mbps` / `IPv4` / 起播 `1223ms` / 速度 `469 KB/s` (`best-fan-all`)
- **东南卫视** — `1920x1080` / `8.43 Mbps` / `IPv4` / 起播 `1225ms` / 速度 `480 KB/s` (`best-fan-all`)
- **云南卫视** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `191ms` / 速度 `3844 KB/s` (`best-fan-all`)
- **贵州卫视** — `1920x1080` / `8.86 Mbps` / `IPv4` / 起播 `1220ms` / 速度 `478 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `234ms` / 速度 `3022 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `235ms` / 速度 `2982 KB/s` (`best-fan-all`)
- **陕西卫视** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `192ms` / 速度 `3875 KB/s` (`best-fan-all`)
- **吉林卫视** — `1920x1080` / `3.16 Mbps` / `IPv4` / 起播 `233ms` / 速度 `3084 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `3.35 Mbps` / `IPv4` / 起播 `234ms` / 速度 `2394 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `243ms` / 速度 `2692 KB/s` (`Guovin-iptv-api`)
- **青海卫视** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `199ms` / 速度 `3931 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.09 Mbps` / `IPv4` / 起播 `237ms` / 速度 `3088 KB/s` (`best-fan-all`)
- **新疆卫视** — `1920x1080` / `3.57 Mbps` / `IPv4` / 起播 `234ms` / 速度 `2967 KB/s` (`Guovin-iptv-api`)
- **西藏卫视** — `1920x1080` / `3.37 Mbps` / `IPv4` / 起播 `193ms` / 速度 `3723 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `236ms` / 速度 `3176 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.26 Mbps` / `IPv4` / 起播 `236ms` / 速度 `3114 KB/s` (`best-fan-all`)
- **延边卫视** — `1920x1080` / `1.87 Mbps` / `IPv4` / 起播 `2964ms` / 速度 `4183 KB/s` (`best-fan-all`)

### 河北地方 (6)
- **河北4K** — `3840x2160` / `8.01 Mbps` / `IPv4` / 起播 `1646ms` / 速度 `519 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.37 Mbps` / `IPv4` / 起播 `2781ms` / 速度 `451 KB/s` (`vbskycn-ipv4`)
- **邯郸新闻** — `1920x1080` / `0.80 Mbps` / `IPv4` / 起播 `1972ms` / 速度 `517 KB/s` (`vbskycn-ipv4`)
- **邯郸科技教育** — `1920x1080` / `0.78 Mbps` / `IPv4` / 起播 `1732ms` / 速度 `503 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `1.04 Mbps` / `IPv4` / 起播 `2947ms` / 速度 `557 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.99 Mbps` / `IPv4` / 起播 `1375ms` / 速度 `465 KB/s` (`suxuang-ipv4`)

### 港台频道 (20)
- **TVB翡翠台** — `3840x2160` / `16.51 Mbps` / `IPv4` / 起播 `286ms` / 速度 `4210 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `338ms` / 速度 `2465 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `290ms` / 速度 `2972 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `3.17 Mbps` / `IPv4` / 起播 `248ms` / 速度 `6991 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.64 Mbps` / `IPv4` / 起播 `294ms` / 速度 `3238 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `337ms` / 速度 `8434 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.69 Mbps` / `IPv4` / 起播 `297ms` / 速度 `6815 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `313ms` / 速度 `5252 KB/s` (`suxuang-ipv4`)
- **凤凰香港** — `720P` / `IPv4` / 起播 `503ms` / 速度 `394 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.19 Mbps` / `IPv4` / 起播 `284ms` / 速度 `2795 KB/s` (`suxuang-ipv4`)
- **港台电视32** — `1920x1080` / `5.46 Mbps` / `IPv4` / 起播 `359ms` / 速度 `2809 KB/s` (`suxuang-ipv4`)
- **TVBS亚洲** — `1920x1080` / `2.76 Mbps` / `IPv4` / 起播 `309ms` / 速度 `1850 KB/s` (`Guovin-iptv-api`)
- **东森超视** — `1920x1080` / `1.15 Mbps` / `IPv4` / 起播 `305ms` / 速度 `446 KB/s` (`Guovin-iptv-api`)
- **台视新闻** — `1920x1080` / `1.16 Mbps` / `IPv4` / 起播 `308ms` / 速度 `1882 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.21 Mbps` / `IPv4` / 起播 `365ms` / 速度 `1919 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.30 Mbps` / `IPv4` / 起播 `1679ms` / 速度 `295 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.69 Mbps` / `IPv4` / 起播 `353ms` / 速度 `3203 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.81 Mbps` / `IPv4` / 起播 `505ms` / 速度 `2224 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.82 Mbps` / `IPv4` / 起播 `222ms` / 速度 `9104 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `350ms` / 速度 `4409 KB/s` (`suxuang-ipv4`)

### HBO频道 (11)
- **HBO Family Latin America** — `1920x1080` / `2.76 Mbps` / `IPv4` / 起播 `440ms` / 速度 `1543 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `542ms` / 速度 `1060 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.15 Mbps` / `IPv4` / 起播 `632ms` / 速度 `1024 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America** — `1280x720` / `3.78 Mbps` / `IPv4` / 起播 `831ms` / 速度 `2305 KB/s` (`iptv-org-index`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.63 Mbps` / `IPv4` / 起播 `443ms` / 速度 `1658 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `551ms` / 速度 `810 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.13 Mbps` / `IPv4` / 起播 `625ms` / 速度 `1058 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.20 Mbps` / `IPv4` / 起播 `547ms` / 速度 `1042 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.69 Mbps` / `IPv4` / 起播 `872ms` / 速度 `3099 KB/s` (`iptv-org-index`)
- **HBO Pop Latin America** — `1920x1080` / `2.48 Mbps` / `IPv4` / 起播 `24ms` / 速度 `22872 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `2.64 Mbps` / `IPv4` / 起播 `24ms` / 速度 `20806 KB/s` (`iptv-org-index`)

### BBC频道 (20)
- **BBC America** — `1920x1080` / `4.02 Mbps` / `IPv4` / 起播 `307ms` / 速度 `2114 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.47 Mbps` / `IPv4` / 起播 `480ms` / 速度 `2722 KB/s` (`Free-TV-IPTV`)
- **BBC Drama US** — `1920x1080` / `4.29 Mbps` / `IPv4` / 起播 `298ms` / 速度 `17598 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.54 Mbps` / `IPv4` / 起播 `102ms` / 速度 `7464 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.25 Mbps` / `IPv4` / 起播 `518ms` / 速度 `856 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.82 Mbps` / `IPv4` / 起播 `524ms` / 速度 `1099 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.31 Mbps` / `IPv4` / 起播 `665ms` / 速度 `1895 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `515ms` / 速度 `1125 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.35 Mbps` / `IPv4` / 起播 `364ms` / 速度 `3253 KB/s` (`iptv-org-index`)
- **BBC Four** — `1920x1080` / `7.27 Mbps` / `IPv4` / 起播 `638ms` / 速度 `1023 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.54 Mbps` / `IPv4` / 起播 `924ms` / 速度 `9023 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `5.02 Mbps` / `IPv4` / 起播 `443ms` / 速度 `10992 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.12 Mbps` / `IPv4` / 起播 `71ms` / 速度 `14963 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `728ms` / 速度 `1119 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `4.47 Mbps` / `IPv4` / 起播 `304ms` / 速度 `2708 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.48 Mbps` / `IPv4` / 起播 `1096ms` / 速度 `1187 KB/s` (`iptv-org-index`)
- **BBC One** — `1920x1080` / `6.69 Mbps` / `IPv4` / 起播 `684ms` / 速度 `1162 KB/s` (`iptv-org-index`)
- **BBC Three** — `1920x1080` / `10.45 Mbps` / `IPv4` / 起播 `656ms` / 速度 `1360 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.34 Mbps` / `IPv4` / 起播 `630ms` / 速度 `1035 KB/s` (`iptv-org-index`)
- **CBBC** — `720P` / `IPv4` / 起播 `259ms` / 速度 `585 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (64)
- **ABC News** — `1280x720` / `3.30 Mbps` / `IPv4` / 起播 `2541ms` / 速度 `522 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `1.89 Mbps` / `IPv4` / 起播 `393ms` / 速度 `12104 KB/s` (`iptv-org-index`)
- **ABC News Live** — `720P` / `2.40 Mbps` / `IPv4` / 起播 `271ms` / 速度 `28546 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `4.98 Mbps` / `IPv4` / 起播 `265ms` / 速度 `2984 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.20 Mbps` / `IPv4` / 起播 `164ms` / 速度 `7171 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.56 Mbps` / `IPv4` / 起播 `599ms` / 速度 `5396 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.69 Mbps` / `IPv4` / 起播 `938ms` / 速度 `3110 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.67 Mbps` / `IPv4` / 起播 `139ms` / 速度 `12170 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.12 Mbps` / `IPv4` / 起播 `138ms` / 速度 `9251 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `0.82 Mbps` / `IPv4` / 起播 `1596ms` / 速度 `1490 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `2.91 Mbps` / `IPv4` / 起播 `118ms` / 速度 `13684 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `209ms` / 速度 `10160 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1920x1080` / `4.07 Mbps` / `IPv4` / 起播 `301ms` / 速度 `2762 KB/s` (`iptv-org-index`)
- **Bloomberg TV +** — `3840x2160` / `10.90 Mbps` / `IPv4` / 起播 `240ms` / 速度 `11551 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.02 Mbps` / `IPv4` / 起播 `118ms` / 速度 `12124 KB/s` (`iptv-org-index`)
- **Bloomberg TV Europe** — `1920x1080` / `7.85 Mbps` / `IPv4` / 起播 `685ms` / 速度 `1218 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `2.76 Mbps` / `IPv4` / 起播 `122ms` / 速度 `21661 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `1.27 Mbps` / `IPv4` / 起播 `389ms` / 速度 `2340 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.44 Mbps` / `IPv4` / 起播 `279ms` / 速度 `22964 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `4.87 Mbps` / `IPv4` / 起播 `321ms` / 速度 `21909 KB/s` (`suxuang-ipv6`)
- **CNA International** — `1280x720` / `1.99 Mbps` / `IPv4` / 起播 `2776ms` / 速度 `925 KB/s` (`iptv-org-index`)
- **CNBC Europe** — `1920x1080` / `4.17 Mbps` / `IPv4` / 起播 `404ms` / 速度 `4044 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `214ms` / 速度 `18710 KB/s` (`iptv-org-index`)
- **CNN** — `1920x1080` / `1.16 Mbps` / `IPv4` / 起播 `827ms` / 速度 `428 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.79 Mbps` / `IPv4` / 起播 `353ms` / 速度 `3601 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `4.90 Mbps` / `IPv4` / 起播 `795ms` / 速度 `3636 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `693ms` / 速度 `8319 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.29 Mbps` / `IPv4` / 起播 `308ms` / 速度 `4353 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `8.08 Mbps` / `IPv4` / 起播 `1075ms` / 速度 `2611 KB/s` (`iptv-org-index`)
- **DW English** — `1920x1080` / `5.10 Mbps` / `IPv4` / 起播 `58ms` / 速度 `15012 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `5.98 Mbps` / `IPv4` / 起播 `933ms` / 速度 `3465 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (Russia)** — `1920x1080` / `5.05 Mbps` / `IPv4` / 起播 `2047ms` / 速度 `812 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.05 Mbps` / `IPv4` / 起播 `618ms` / 速度 `1381 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `4.84 Mbps` / `IPv4` / 起播 `299ms` / 速度 `2856 KB/s` (`iptv-org-index`)
- **Discovery Channel Southeast Asia** — `720P` / `IPv4` / 起播 `742ms` / 速度 `222 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `9.99 Mbps` / `IPv4` / 起播 `308ms` / 速度 `2807 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `5.51 Mbps` / `IPv4` / 起播 `1390ms` / 速度 `452 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.51 Mbps` / `IPv4` / 起播 `1110ms` / 速度 `1358 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `870ms` / 速度 `1101 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.54 Mbps` / `IPv4` / 起播 `106ms` / 速度 `8384 KB/s` (`Free-TV-IPTV`)
- **Fox News International** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `1453ms` / 速度 `1780 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `5.07 Mbps` / `IPv4` / 起播 `317ms` / 速度 `6932 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1920x1080` / `4.45 Mbps` / `IPv4` / 起播 `646ms` / 速度 `1096 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `8.18 Mbps` / `IPv4` / 起播 `305ms` / 速度 `2726 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `1.07 Mbps` / `IPv4` / 起播 `318ms` / 速度 `8144 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.09 Mbps` / `IPv4` / 起播 `647ms` / 速度 `1801 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `5.09 Mbps` / `IPv4` / 起播 `316ms` / 速度 `9400 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.19 Mbps` / `IPv4` / 起播 `621ms` / 速度 `1267 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.00 Mbps` / `IPv4` / 起播 `114ms` / 速度 `18417 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `5.16 Mbps` / `IPv4` / 起播 `199ms` / 速度 `5392 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `5.16 Mbps` / `IPv4` / 起播 `114ms` / 速度 `7433 KB/s` (`Free-TV-IPTV`)
- **National Geographic (United States)** — `1920x1080` / `7.03 Mbps` / `IPv4` / 起播 `302ms` / 速度 `2798 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `3.61 Mbps` / `IPv4` / 起播 `309ms` / 速度 `2696 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `4.05 Mbps` / `IPv4` / 起播 `191ms` / 速度 `19203 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `175ms` / 速度 `19226 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `2.91 Mbps` / `IPv4` / 起播 `164ms` / 速度 `18543 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `2.81 Mbps` / `IPv4` / 起播 `122ms` / 速度 `13796 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `3.26 Mbps` / `IPv4` / 起播 `132ms` / 速度 `16090 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.44 Mbps` / `IPv4` / 起播 `287ms` / 速度 `3548 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.45 Mbps` / `IPv4` / 起播 `204ms` / 速度 `24164 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `344ms` / 速度 `2408 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.85 Mbps` / `IPv4` / 起播 `1193ms` / 速度 `2099 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.78 Mbps` / `IPv4` / 起播 `390ms` / 速度 `3993 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `2.94 Mbps` / `IPv4` / 起播 `208ms` / 速度 `14593 KB/s` (`Free-TV-IPTV`)

### 日本频道 (8)
- **Animax Asia India** — `1920x1080` / `4.87 Mbps` / `IPv4` / 起播 `481ms` / 速度 `1976 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.49 Mbps` / `IPv4` / 起播 `2056ms` / 速度 `1191 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.48 Mbps` / `IPv4` / 起播 `841ms` / 速度 `1242 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `4.05 Mbps` / `IPv4` / 起播 `2301ms` / 速度 `468 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `17.22 Mbps` / `IPv4` / 起播 `1466ms` / 速度 `4879 KB/s` (`iptv-org-jp`)
- **TV-U Yamagata** — `1440x1080` / `14.26 Mbps` / `IPv4` / 起播 `978ms` / 速度 `1606 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.83 Mbps` / `IPv4` / 起播 `1161ms` / 速度 `639 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `16.10 Mbps` / `IPv4` / 起播 `1063ms` / 速度 `1057 KB/s` (`iptv-org-jp`)

### 韩国频道 (17)
- **ABN** — `1280x720` / `1.22 Mbps` / `IPv4` / 起播 `2564ms` / 速度 `968 KB/s` (`iptv-org-kr`)
- **Arirang TV** — `1920x1080` / `3.83 Mbps` / `IPv4` / 起播 `408ms` / 速度 `6201 KB/s` (`suxuang-ipv6`)
- **Arirang TV Korea** — `1920x1080` / `2.95 Mbps` / `IPv4` / 起播 `2505ms` / 速度 `465 KB/s` (`iptv-org-kr`)
- **Arirang TV UN** — `1920x1080` / `3.26 Mbps` / `IPv4` / 起播 `1783ms` / 速度 `313 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.34 Mbps` / `IPv4` / 起播 `2097ms` / 速度 `458 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.51 Mbps` / `IPv4` / 起播 `438ms` / 速度 `2780 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.87 Mbps` / `IPv4` / 起播 `338ms` / 速度 `2739 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `9.44 Mbps` / `IPv4` / 起播 `1022ms` / 速度 `1763 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `9.74 Mbps` / `IPv4` / 起播 `246ms` / 速度 `20380 KB/s` (`iptv-org-index`)
- **Gugbang TV** — `1920x1080` / `4.33 Mbps` / `IPv4` / 起播 `2409ms` / 速度 `268 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.58 Mbps` / `IPv4` / 起播 `1109ms` / 速度 `1212 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `4.32 Mbps` / `IPv4` / 起播 `1683ms` / 速度 `312 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.10 Mbps` / `IPv4` / 起播 `1895ms` / 速度 `487 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.68 Mbps` / `IPv4` / 起播 `665ms` / 速度 `1972 KB/s` (`iptv-org-kr`)
- **TBS TV** — `1920x1080` / `5.57 Mbps` / `IPv4` / 起播 `3718ms` / 速度 `649 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `3.48 Mbps` / `IPv4` / 起播 `2565ms` / 速度 `512 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `1.93 Mbps` / `IPv4` / 起播 `2175ms` / 速度 `511 KB/s` (`iptv-org-kr`)
