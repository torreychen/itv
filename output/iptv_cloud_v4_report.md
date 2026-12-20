# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-20 11:54:20`
- **耗时**: `132.8s`
- **真播 + 清晰度通过率**: `507 / 1861` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 26 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (26 个) |
| 全国卫视 | 36 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (36 个) |
| 河北地方 | 5 | 河北4K、河北农民、邯郸公共频道、邢台生活、邢台综合 |
| 港台频道 | 19 | TVB翡翠台、TVB明珠台、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯、港台电视31 等 (19 个) |
| HBO频道 | 14 | HBO Family Latin America、HBO Family Latin America HD、HBO Signature Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland) 等 (14 个) |
| BBC频道 | 19 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth Middle East、BBC Earth US 等 (19 个) |
| 欧美新闻财经 | 60 | ABC News (Australia)、ABC News (India)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg 等 (60 个) |
| 日本频道 | 6 | Animax Asia India、NHK World Premium、NHK World-Japan、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 13 | Arirang TV、Arirang UN、Arirang World、EBS Cinema、EbS、EbS+、Gugbang TV、KBS TV 等 (13 个) |

## 淘汰原因统计

- `URLError`: 503 条
- `slow speed N`: 129 条
- `HTTP 404`: 127 条
- `HTTP 403`: 101 条
- `TimeoutError`: 91 条
- `slow startup N`: 75 条
- `SD N`: 64 条
- `HTML page`: 64 条
- `HTTP 429`: 45 条
- `HTTP 500`: 41 条
- `low bitrate N`: 18 条
- `stale stream (2026-12-20)`: 13 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 50 |
| 备用源 · 移动IPv6 | 3 |
| 备用源 · 国内公网(vbskycn) | 8 |
| 备用源 · 国内公网(suxuang) | 7 |
| 备用源 · 国内公网(ChinaIPTV) | 2 |
| 备用源 · 国内公网(Guovin) | 49 |
| 备用源 · 海外官方(Free-TV) | 13 |
| 备用源 · 海外(iptv-org) | 7 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (26)
- **CCTV1** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `240ms` / 速度 `2281 KB/s` (`best-fan-all`)
- **CCTV2** — `1920x1080` / `9.02 Mbps` / `IPv4` / 起播 `1328ms` / 速度 `305 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `239ms` / 速度 `3205 KB/s` (`Guovin-iptv-api`)
- **CCTV4** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `237ms` / 速度 `3212 KB/s` (`Guovin-iptv-api`)
- **CCTV4K** — `1920x1080` / `4.09 Mbps` / `IPv4` / 起播 `255ms` / 速度 `725 KB/s` (`best-fan-all`)
- **CCTV5** — `1920x1080` / `8.55 Mbps` / `IPv4` / 起播 `1297ms` / 速度 `330 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `235ms` / 速度 `3058 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `8.98 Mbps` / `IPv4` / 起播 `1370ms` / 速度 `324 KB/s` (`best-fan-all`)
- **CCTV7** — `1920x1080` / `10.14 Mbps` / `IPv4` / 起播 `1396ms` / 速度 `315 KB/s` (`best-fan-all`)
- **CCTV8** — `1920x1080` / `4.24 Mbps` / `IPv4` / 起播 `340ms` / 速度 `3028 KB/s` (`Guovin-iptv-api`)
- **CCTV9** — `1920x1080` / `9.10 Mbps` / `IPv4` / 起播 `1320ms` / 速度 `331 KB/s` (`best-fan-all`)
- **CCTV10** — `1920x1080` / `8.81 Mbps` / `IPv4` / 起播 `1325ms` / 速度 `288 KB/s` (`best-fan-all`)
- **CCTV11** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `242ms` / 速度 `3214 KB/s` (`Guovin-iptv-api`)
- **CCTV12** — `1920x1080` / `3.83 Mbps` / `IPv4` / 起播 `305ms` / 速度 `645 KB/s` (`best-fan-all`)
- **CCTV13** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `246ms` / 速度 `2942 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `3.86 Mbps` / `IPv4` / 起播 `239ms` / 速度 `1753 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `3.68 Mbps` / `IPv4` / 起播 `285ms` / 速度 `1804 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `3.70 Mbps` / `IPv4` / 起播 `237ms` / 速度 `3128 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `10.33 Mbps` / `IPv4` / 起播 `1235ms` / 速度 `364 KB/s` (`best-fan-all`)
- **CGTN** — `1920x1080` / `4.93 Mbps` / `IPv4` / 起播 `611ms` / 速度 `21692 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.14 Mbps` / `IPv4` / 起播 `686ms` / 速度 `5743 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.48 Mbps` / `IPv4` / 起播 `288ms` / 速度 `17225 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `731ms` / 速度 `13146 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `396ms` / 速度 `17731 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `3.85 Mbps` / `IPv4` / 起播 `848ms` / 速度 `15397 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `631ms` / 速度 `14810 KB/s` (`iptv-org-index`)

### 全国卫视 (36)
- **北京卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `259ms` / 速度 `3194 KB/s` (`Guovin-iptv-api`)
- **湖南卫视** — `1920x1080` / `3.81 Mbps` / `IPv4` / 起播 `240ms` / 速度 `2992 KB/s` (`Guovin-iptv-api`)
- **浙江卫视** — `1920x1080` / `3.22 Mbps` / `IPv4` / 起播 `254ms` / 速度 `3309 KB/s` (`Guovin-iptv-api`)
- **江苏卫视** — `3840x2160` / `6.94 Mbps` / `IPv4` / 起播 `3422ms` / 速度 `353 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `292ms` / 速度 `3035 KB/s` (`Guovin-iptv-api`)
- **深圳卫视** — `1920x1080` / `3.35 Mbps` / `IPv4` / 起播 `286ms` / 速度 `2725 KB/s` (`Guovin-iptv-api`)
- **广东卫视** — `1920x1080` / `8.99 Mbps` / `IPv4` / 起播 `1283ms` / 速度 `356 KB/s` (`best-fan-all`)
- **山东卫视** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `250ms` / 速度 `3171 KB/s` (`Guovin-iptv-api`)
- **河北卫视** — `3840x2160` / `7.40 Mbps` / `IPv4` / 起播 `3138ms` / 速度 `384 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `252ms` / 速度 `3195 KB/s` (`Guovin-iptv-api`)
- **安徽卫视** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `280ms` / 速度 `2427 KB/s` (`Guovin-iptv-api`)
- **湖北卫视** — `1920x1080` / `3.33 Mbps` / `IPv4` / 起播 `345ms` / 速度 `2634 KB/s` (`Guovin-iptv-api`)
- **黑龙江卫视** — `1920x1080` / `10.48 Mbps` / `IPv4` / 起播 `1414ms` / 速度 `309 KB/s` (`best-fan-all`)
- **辽宁卫视** — `1920x1080` / `3.21 Mbps` / `IPv4` / 起播 `237ms` / 速度 `2991 KB/s` (`Guovin-iptv-api`)
- **四川卫视** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `239ms` / 速度 `3111 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `213ms` / 速度 `3308 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — `1920x1080` / `10.64 Mbps` / `IPv4` / 起播 `1412ms` / 速度 `392 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `3.39 Mbps` / `IPv4` / 起播 `196ms` / 速度 `2437 KB/s` (`Guovin-iptv-api`)
- **东南卫视** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `261ms` / 速度 `1826 KB/s` (`best-fan-all`)
- **云南卫视** — `1920x1080` / `3.08 Mbps` / `IPv4` / 起播 `196ms` / 速度 `3343 KB/s` (`best-fan-all`)
- **贵州卫视** — `1920x1080` / `8.79 Mbps` / `IPv4` / 起播 `1282ms` / 速度 `349 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `215ms` / 速度 `1798 KB/s` (`best-fan-all`)
- **山西卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `203ms` / 速度 `3214 KB/s` (`best-fan-all`)
- **陕西卫视** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `234ms` / 速度 `3035 KB/s` (`Guovin-iptv-api`)
- **吉林卫视** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `192ms` / 速度 `3422 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `3.09 Mbps` / `IPv4` / 起播 `204ms` / 速度 `3232 KB/s` (`Guovin-iptv-api`)
- **宁夏卫视** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `240ms` / 速度 `3094 KB/s` (`Guovin-iptv-api`)
- **青海卫视** — `1920x1080` / `3.72 Mbps` / `IPv4` / 起播 `242ms` / 速度 `3100 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.04 Mbps` / `IPv4` / 起播 `236ms` / 速度 `2599 KB/s` (`best-fan-all`)
- **新疆卫视** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `243ms` / 速度 `2935 KB/s` (`best-fan-all`)
- **西藏卫视** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `194ms` / 速度 `3295 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.35 Mbps` / `IPv4` / 起播 `2457ms` / 速度 `350 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `8.83 Mbps` / `IPv4` / 起播 `1309ms` / 速度 `358 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `3.81 Mbps` / `IPv4` / 起播 `272ms` / 速度 `1012 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `250ms` / 速度 `3343 KB/s` (`best-fan-all`)
- **延边卫视** — `1920x1080` / `1.89 Mbps` / `IPv4` / 起播 `2665ms` / 速度 `3243 KB/s` (`best-fan-all`)

### 河北地方 (5)
- **河北4K** — `3840x2160` / `7.15 Mbps` / `IPv4` / 起播 `4035ms` / 速度 `392 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.44 Mbps` / `IPv4` / 起播 `2499ms` / 速度 `439 KB/s` (`vbskycn-ipv4`)
- **邯郸公共频道** — `1920x1080` / `1.48 Mbps` / `IPv4` / 起播 `2587ms` / 速度 `448 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `1.04 Mbps` / `IPv4` / 起播 `2646ms` / 速度 `515 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.97 Mbps` / `IPv4` / 起播 `1757ms` / 速度 `340 KB/s` (`suxuang-ipv4`)

### 港台频道 (19)
- **TVB翡翠台** — `3840x2160` / `13.94 Mbps` / `IPv4` / 起播 `155ms` / 速度 `10325 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `4.03 Mbps` / `IPv4` / 起播 `192ms` / 速度 `9713 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `2.80 Mbps` / `IPv4` / 起播 `158ms` / 速度 `10424 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.43 Mbps` / `IPv4` / 起播 `178ms` / 速度 `10145 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `3.07 Mbps` / `IPv4` / 起播 `171ms` / 速度 `9381 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `553ms` / 速度 `5371 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `211ms` / 速度 `10141 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.27 Mbps` / `IPv4` / 起播 `469ms` / 速度 `2536 KB/s` (`suxuang-ipv6`)
- **港台电视32** — `1920x1080` / `5.97 Mbps` / `IPv4` / 起播 `268ms` / 速度 `2848 KB/s` (`suxuang-ipv4`)
- **TVBS亚洲** — `1920x1080` / `2.72 Mbps` / `IPv4` / 起播 `433ms` / 速度 `1463 KB/s` (`ChinaIPTV`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `970ms` / 速度 `301 KB/s` (`suxuang-ipv6`)
- **东森超视** — `1920x1080` / `1.15 Mbps` / `IPv4` / 起播 `304ms` / 速度 `1570 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `973ms` / 速度 `262 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.26 Mbps` / `IPv4` / 起播 `312ms` / 速度 `1876 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.16 Mbps` / `IPv4` / 起播 `311ms` / 速度 `1924 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.35 Mbps` / `IPv4` / 起播 `1681ms` / 速度 `314 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `211ms` / 速度 `10710 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.79 Mbps` / `IPv4` / 起播 `322ms` / 速度 `3039 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.73 Mbps` / `IPv4` / 起播 `168ms` / 速度 `3315 KB/s` (`Guovin-iptv-api`)

### HBO频道 (14)
- **HBO Family Latin America** — `1920x1080` / `2.59 Mbps` / `IPv4` / 起播 `430ms` / 速度 `1619 KB/s` (`iptv-org-index`)
- **HBO Family Latin America HD** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `985ms` / 速度 `1271 KB/s` (`iptv-org-index`)
- **HBO Signature Latin America** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `949ms` / 速度 `1563 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.27 Mbps` / `IPv4` / 起播 `545ms` / 速度 `1056 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.20 Mbps` / `IPv4` / 起播 `629ms` / 速度 `1339 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.74 Mbps` / `IPv4` / 起播 `394ms` / 速度 `1760 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `547ms` / 速度 `805 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.14 Mbps` / `IPv4` / 起播 `660ms` / 速度 `1228 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `542ms` / 速度 `817 KB/s` (`iptv-org-index`)
- **HBO Latin America** — `1920x1080` / `3.16 Mbps` / `IPv4` / 起播 `920ms` / 速度 `1552 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.64 Mbps` / `IPv4` / 起播 `2702ms` / 速度 `2098 KB/s` (`iptv-org-index`)
- **HBO Pop Latin America** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `1037ms` / 速度 `1565 KB/s` (`iptv-org-index`)
- **HBO Xtreme Latin America** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `943ms` / 速度 `1434 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `3.10 Mbps` / `IPv4` / 起播 `1110ms` / 速度 `1997 KB/s` (`iptv-org-index`)

### BBC频道 (19)
- **BBC America** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `316ms` / 速度 `2094 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `166ms` / 速度 `17384 KB/s` (`iptv-org-index`)
- **BBC Drama US** — `1920x1080` / `4.57 Mbps` / `IPv4` / 起播 `257ms` / 速度 `21051 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.57 Mbps` / `IPv4` / 起播 `77ms` / 速度 `19185 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `518ms` / 速度 `846 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.74 Mbps` / `IPv4` / 起播 `523ms` / 速度 `1129 KB/s` (`iptv-org-index`)
- **BBC Earth Middle East** — `1920x1080` / `7.04 Mbps` / `IPv4` / 起播 `737ms` / 速度 `1044 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `167ms` / 速度 `9512 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.16 Mbps` / `IPv4` / 起播 `522ms` / 速度 `1115 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.37 Mbps` / `IPv4` / 起播 `396ms` / 速度 `12019 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.38 Mbps` / `IPv4` / 起播 `193ms` / 速度 `3533 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `163ms` / 速度 `16359 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `4.72 Mbps` / `IPv4` / 起播 `161ms` / 速度 `13907 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `742ms` / 速度 `850 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `306ms` / 速度 `2081 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.45 Mbps` / `IPv4` / 起播 `1197ms` / 速度 `1184 KB/s` (`iptv-org-index`)
- **BBC One** — `1280x720` / `5.45 Mbps` / `IPv4` / 起播 `1627ms` / 速度 `1252 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.34 Mbps` / `IPv4` / 起播 `346ms` / 速度 `4616 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.31 Mbps` / `IPv4` / 起播 `995ms` / 速度 `1267 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (60)
- **ABC News (Australia)** — `1280x720` / `1.10 Mbps` / `IPv4` / 起播 `526ms` / 速度 `16324 KB/s` (`iptv-org-index`)
- **ABC News (India)** — `1280x720` / `1.29 Mbps` / `IPv4` / 起播 `4044ms` / 速度 `600 KB/s` (`iptv-org-index`)
- **ABC News Live** — `1920x1080` / `4.75 Mbps` / `IPv4` / 起播 `310ms` / 速度 `3136 KB/s` (`suxuang-ipv6`)
- **ABC News Live 1** — `1920x1080` / `5.06 Mbps` / `IPv4` / 起播 `221ms` / 速度 `12898 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.35 Mbps` / `IPv4` / 起播 `229ms` / 速度 `4007 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.68 Mbps` / `IPv4` / 起播 `333ms` / 速度 `3923 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.68 Mbps` / `IPv4` / 起播 `726ms` / 速度 `646 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.43 Mbps` / `IPv4` / 起播 `275ms` / 速度 `2709 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.31 Mbps` / `IPv4` / 起播 `168ms` / 速度 `18860 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `1.35 Mbps` / `IPv4` / 起播 `1804ms` / 速度 `1362 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `2.34 Mbps` / `IPv4` / 起播 `153ms` / 速度 `10222 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `4.87 Mbps` / `IPv4` / 起播 `299ms` / 速度 `10535 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1920x1080` / `3.80 Mbps` / `IPv4` / 起播 `316ms` / 速度 `2131 KB/s` (`iptv-org-index`)
- **Bloomberg TV +** — `3840x2160` / `10.35 Mbps` / `IPv4` / 起播 `267ms` / 速度 `13494 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.32 Mbps` / `IPv4` / 起播 `318ms` / 速度 `15273 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `2.82 Mbps` / `IPv4` / 起播 `130ms` / 速度 `14027 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `5.38 Mbps` / `IPv4` / 起播 `351ms` / 速度 `3211 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.48 Mbps` / `IPv4` / 起播 `252ms` / 速度 `5956 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `4.72 Mbps` / `IPv4` / 起播 `121ms` / 速度 `20405 KB/s` (`suxuang-ipv6`)
- **CNBC Europe** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `412ms` / 速度 `3698 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `592ms` / 速度 `19596 KB/s` (`iptv-org-index`)
- **CNBC-e** — `1920x1080` / `2.35 Mbps` / `IPv4` / 起播 `2638ms` / 速度 `925 KB/s` (`iptv-org-index`)
- **CNN** — `1920x1080` / `1.07 Mbps` / `IPv4` / 起播 `826ms` / 速度 `598 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.23 Mbps` / `IPv4` / 起播 `269ms` / 速度 `9698 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.06 Mbps` / `IPv4` / 起播 `797ms` / 速度 `6376 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `859ms` / 速度 `11406 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `506ms` / 速度 `4174 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `7.67 Mbps` / `IPv4` / 起播 `788ms` / 速度 `1604 KB/s` (`iptv-org-index`)
- **DW English** — `1920x1080` / `5.60 Mbps` / `IPv4` / 起播 `143ms` / 速度 `19588 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `6.03 Mbps` / `IPv4` / 起播 `458ms` / 速度 `2143 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (France)** — `1280x720` / `4.24 Mbps` / `IPv4` / 起播 `716ms` / 速度 `1065 KB/s` (`iptv-org-index`)
- **Discovery Channel (Norway)** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `719ms` / 速度 `1071 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.98 Mbps` / `IPv4` / 起播 `635ms` / 速度 `1367 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `2.95 Mbps` / `IPv4` / 起播 `306ms` / 速度 `2027 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `3.25 Mbps` / `IPv4` / 起播 `304ms` / 速度 `2821 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `2.72 Mbps` / `IPv4` / 起播 `824ms` / 速度 `1375 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `1032ms` / 速度 `849 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.57 Mbps` / `IPv4` / 起播 `1082ms` / 速度 `18845 KB/s` (`Free-TV-IPTV`)
- **Fox Soul** — `1920x1080` / `5.34 Mbps` / `IPv4` / 起播 `127ms` / 速度 `7945 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `2.58 Mbps` / `IPv4` / 起播 `654ms` / 速度 `1091 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `1.06 Mbps` / `IPv4` / 起播 `225ms` / 速度 `18083 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.19 Mbps` / `IPv4` / 起播 `434ms` / 速度 `2498 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `5.23 Mbps` / `IPv4` / 起播 `286ms` / 速度 `7867 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.17 Mbps` / `IPv4` / 起播 `679ms` / 速度 `1768 KB/s` (`iptv-org-index`)
- **Investigation Discovery Europe** — `1920x1080` / `7.31 Mbps` / `IPv4` / 起播 `667ms` / 速度 `1154 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.38 Mbps` / `IPv4` / 起播 `113ms` / 速度 `10408 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.71 Mbps` / `IPv4` / 起播 `315ms` / 速度 `6263 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.71 Mbps` / `IPv4` / 起播 `289ms` / 速度 `3560 KB/s` (`Free-TV-IPTV`)
- **National Geographic (United States)** — `1280x720` / `1.03 Mbps` / `IPv4` / 起播 `831ms` / 速度 `992 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `4.24 Mbps` / `IPv4` / 起播 `300ms` / 速度 `2131 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `1.82 Mbps` / `IPv4` / 起播 `377ms` / 速度 `19019 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.37 Mbps` / `IPv4` / 起播 `155ms` / 速度 `21026 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `3.62 Mbps` / `IPv4` / 起播 `247ms` / 速度 `13013 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `1.93 Mbps` / `IPv4` / 起播 `200ms` / 速度 `8718 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `3.15 Mbps` / `IPv4` / 起播 `198ms` / 速度 `10563 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `286ms` / 速度 `8039 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.24 Mbps` / `IPv4` / 起播 `162ms` / 速度 `23514 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.51 Mbps` / `IPv4` / 起播 `187ms` / 速度 `14133 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.67 Mbps` / `IPv4` / 起播 `509ms` / 速度 `2217 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `2.82 Mbps` / `IPv4` / 起播 `622ms` / 速度 `2786 KB/s` (`Free-TV-IPTV`)

### 日本频道 (6)
- **Animax Asia India** — `1920x1080` / `3.06 Mbps` / `IPv4` / 起播 `501ms` / 速度 `1755 KB/s` (`iptv-org-index`)
- **NHK World Premium** — `1280x720` / `1.42 Mbps` / `IPv4` / 起播 `424ms` / 速度 `6943 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `3329ms` / 速度 `479 KB/s` (`iptv-org-index`)
- **TV-U Yamagata** — `1440x1080` / `16.16 Mbps` / `IPv4` / 起播 `1112ms` / 速度 `1517 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.27 Mbps` / `IPv4` / 起播 `1309ms` / 速度 `567 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `16.39 Mbps` / `IPv4` / 起播 `1475ms` / 速度 `1344 KB/s` (`iptv-org-jp`)

### 韩国频道 (13)
- **Arirang TV** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `755ms` / 速度 `2639 KB/s` (`iptv-org-kr`)
- **Arirang UN** — `1920x1080` / `3.03 Mbps` / `IPv4` / 起播 `2089ms` / 速度 `482 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `1.84 Mbps` / `IPv4` / 起播 `1279ms` / 速度 `511 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.50 Mbps` / `IPv4` / 起播 `338ms` / 速度 `2211 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `10.16 Mbps` / `IPv4` / 起播 `917ms` / 速度 `1848 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `10.01 Mbps` / `IPv4` / 起播 `213ms` / 速度 `12901 KB/s` (`iptv-org-index`)
- **Gugbang TV** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `2320ms` / 速度 `317 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.15 Mbps` / `IPv4` / 起播 `1145ms` / 速度 `1207 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `3.20 Mbps` / `IPv4` / 起播 `1694ms` / 速度 `377 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.10 Mbps` / `IPv4` / 起播 `1884ms` / 速度 `488 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.68 Mbps` / `IPv4` / 起播 `718ms` / 速度 `2001 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `4.86 Mbps` / `IPv4` / 起播 `2930ms` / 速度 `523 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.02 Mbps` / `IPv4` / 起播 `3012ms` / 速度 `506 KB/s` (`iptv-org-kr`)
