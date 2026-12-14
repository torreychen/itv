# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-14 22:17:09`
- **耗时**: `165.8s`
- **真播 + 清晰度通过率**: `438 / 2003` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 29 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV5、CCTV5+、CCTV6、CCTV7 等 (29 个) |
| 全国卫视 | 35 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (35 个) |
| 北京地方 | 8 | BRTV体育休闲、BRTV新闻、BRTV文艺、BRTV纪实科教、BRTV影视、BRTV财经、BRTV生活、BRTV国际 |
| 河北地方 | 6 | 河北4K、河北农民、邯郸科技教育、邯郸公共频道、邢台生活、邢台综合 |
| 港台频道 | 19 | TVB翡翠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯、凤凰香港 等 (19 个) |
| HBO频道 | 6 | HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO (Czech Republic) |
| BBC频道 | 5 | BBC Earth Czechia、BBC Earth Hungary、BBC First Turkiye、BBC News North America、CBeebies Asia Vietnam |
| 欧美新闻财经 | 36 | ABC News (Australia)、ABC News Live、ABC News Live 1、Al Jazeera、Bloomberg Asia、Bloomberg Originals、Bloomberg TV、Bloomberg TV Bulgaria 等 (36 个) |
| 日本频道 | 9 | CNNj、Cartoon Network (Japan)、Disney Channel (Japan)、MTV (Japan)、NHK World Premium、NHK World-Japan、TV-U Yamagata、Weathernews 等 (9 个) |
| 韩国频道 | 13 | Arirang TV、Arirang UN、Arirang World、Gugak TV、Gugbang TV、NBS、NHTV、OUN 等 (13 个) |

## 淘汰原因统计

- `RemoteDisconnected`: 299 条
- `slow speed N`: 183 条
- `HTTP 404`: 139 条
- `slow startup N`: 121 条
- `HTTP 403`: 119 条
- `HTTP 503`: 118 条
- `URLError`: 111 条
- `SD N`: 98 条
- `timeout`: 79 条
- `HTML page`: 66 条
- `HTTP 429`: 42 条
- `HTTP 500`: 41 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 49 |
| 备用源 · 移动IPv6 | 27 |
| 备用源 · 国内公网(vbskycn) | 3 |
| 备用源 · 国内公网(suxuang) | 6 |
| 备用源 · 国内公网(ChinaIPTV) | 3 |
| 备用源 · 国内公网(Guovin) | 27 |
| 备用源 · 海外官方(Free-TV) | 6 |
| 备用源 · 海外(iptv-org) | 3 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (29)
- **CCTV1** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `251ms` / 速度 `668 KB/s` (`best-fan-all`)
- **CCTV2** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `228ms` / 速度 `1393 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `226ms` / 速度 `764 KB/s` (`best-fan-all`)
- **CCTV4** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `245ms` / 速度 `659 KB/s` (`best-fan-all`)
- **CCTV5** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `2436ms` / 速度 `297 KB/s` (`Guovin-iptv-api`)
- **CCTV5+** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `3518ms` / 速度 `1228 KB/s` (`iptv-org-index`)
- **CCTV6** — `1920x1080` / `17.65 Mbps` / `IPv4` / 起播 `481ms` / 速度 `637 KB/s` (`best-fan-all`)
- **CCTV7** — `1920x1080` / `9.75 Mbps` / `IPv4` / 起播 `943ms` / 速度 `1721 KB/s` (`best-fan-all`)
- **CCTV8** — `1920x1080` / `2.47 Mbps` / `IPv4` / 起播 `2325ms` / 速度 `1109 KB/s` (`best-fan-all`)
- **CCTV8K** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `2367ms` / 速度 `578 KB/s` (`iptv-org-index`)
- **CCTV9** — `1920x1080` / `7.81 Mbps` / `IPv4` / 起播 `974ms` / 速度 `1541 KB/s` (`best-fan-all`)
- **CCTV10** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `415ms` / 速度 `1214 KB/s` (`best-fan-all`)
- **CCTV11** — `1920x1080` / `4.00 Mbps` / `IPv4` / 起播 `1233ms` / 速度 `268 KB/s` (`best-fan-all`)
- **CCTV12** — `1920x1080` / `8.89 Mbps` / `IPv4` / 起播 `1602ms` / 速度 `378 KB/s` (`best-fan-all`)
- **CCTV13** — `1920x1080` / `5.59 Mbps` / `IPv4` / 起播 `1647ms` / 速度 `562 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `5.59 Mbps` / `IPv4` / 起播 `1372ms` / 速度 `533 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `1131ms` / 速度 `892 KB/s` (`best-fan-all`)
- **CCTV16** — `720P` / `10.29 Mbps` / `IPv4` / 起播 `1167ms` / 速度 `285 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `4.34 Mbps` / `IPv4` / 起播 `573ms` / 速度 `1231 KB/s` (`best-fan-all`)
- **CCTV央视台球** — `1920x1080` / `8.90 Mbps` / `IPv4` / 起播 `614ms` / 速度 `321 KB/s` (`suxuang-ipv6`)
- **CCTV央视高网** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `686ms` / 速度 `389 KB/s` (`suxuang-ipv6`)
- **CCTV风云音乐** — `1920x1080` / `8.64 Mbps` / `IPv4` / 起播 `748ms` / 速度 `247 KB/s` (`suxuang-ipv6`)
- **CGTN** — `1920x1080` / `5.33 Mbps` / `IPv4` / 起播 `3090ms` / 速度 `1213 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `3363ms` / 速度 `1144 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.17 Mbps` / `IPv4` / 起播 `3621ms` / 速度 `1429 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `3200ms` / 速度 `1642 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.50 Mbps` / `IPv4` / 起播 `2384ms` / 速度 `936 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `3193ms` / 速度 `1133 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `3169ms` / 速度 `1213 KB/s` (`iptv-org-index`)

### 全国卫视 (35)
- **北京卫视** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `627ms` / 速度 `1347 KB/s` (`best-fan-all`)
- **湖南卫视** — `3840x2160` / `1.48 Mbps` / `IPv4` / 起播 `497ms` / 速度 `4948 KB/s` (`vbskycn-ipv4`)
- **浙江卫视** — `1920x1080` / `8.03 Mbps` / `IPv4` / 起播 `494ms` / 速度 `661 KB/s` (`best-fan-all`)
- **江苏卫视** — `3840x2160` / `5.78 Mbps` / `IPv4` / 起播 `3159ms` / 速度 `1779 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `2687ms` / 速度 `259 KB/s` (`Guovin-iptv-api`)
- **深圳卫视** — `1920x1080` / `3.41 Mbps` / `IPv4` / 起播 `2065ms` / 速度 `565 KB/s` (`best-fan-all`)
- **广东卫视** — `1920x1080` / `7.97 Mbps` / `IPv4` / 起播 `519ms` / 速度 `467 KB/s` (`best-fan-all`)
- **山东卫视** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `2544ms` / 速度 `575 KB/s` (`best-fan-all`)
- **河北卫视** — `3840x2160` / `7.15 Mbps` / `IPv4` / 起播 `337ms` / 速度 `1672 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `184ms` / 速度 `635 KB/s` (`best-fan-all`)
- **安徽卫视** — `1920x1080` / `4.34 Mbps` / `IPv4` / 起播 `204ms` / 速度 `5596 KB/s` (`best-fan-all`)
- **湖北卫视** — `1920x1080` / `8.02 Mbps` / `IPv4` / 起播 `451ms` / 速度 `255 KB/s` (`best-fan-all`)
- **黑龙江卫视** — `1920x1080` / `3.33 Mbps` / `IPv4` / 起播 `304ms` / 速度 `2704 KB/s` (`best-fan-all`)
- **辽宁卫视** — `1920x1080` / `8.70 Mbps` / `IPv4` / 起播 `425ms` / 速度 `1199 KB/s` (`best-fan-all`)
- **四川卫视** — `1920x1080` / `10.38 Mbps` / `IPv4` / 起播 `603ms` / 速度 `548 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `3.27 Mbps` / `IPv4` / 起播 `1631ms` / 速度 `486 KB/s` (`best-fan-all`)
- **江西卫视** — `1920x1080` / `12.36 Mbps` / `IPv4` / 起播 `596ms` / 速度 `1332 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `229ms` / 速度 `5943 KB/s` (`best-fan-all`)
- **东南卫视** — `1920x1080` / `3.09 Mbps` / `IPv4` / 起播 `2229ms` / 速度 `575 KB/s` (`best-fan-all`)
- **云南卫视** — `1920x1080` / `4.34 Mbps` / `IPv4` / 起播 `960ms` / 速度 `458 KB/s` (`best-fan-all`)
- **贵州卫视** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `470ms` / 速度 `2335 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `8.90 Mbps` / `IPv4` / 起播 `442ms` / 速度 `909 KB/s` (`best-fan-all`)
- **山西卫视** — `1920x1080` / `10.11 Mbps` / `IPv4` / 起播 `532ms` / 速度 `918 KB/s` (`best-fan-all`)
- **陕西卫视** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `172ms` / 速度 `752 KB/s` (`best-fan-all`)
- **吉林卫视** — `1920x1080` / `8.24 Mbps` / `IPv4` / 起播 `670ms` / 速度 `245 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `4.69 Mbps` / `IPv4` / 起播 `317ms` / 速度 `2789 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `2.46 Mbps` / `IPv4` / 起播 `469ms` / 速度 `989 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `3.16 Mbps` / `IPv4` / 起播 `2313ms` / 速度 `261 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.65 Mbps` / `IPv4` / 起播 `1942ms` / 速度 `384 KB/s` (`best-fan-all`)
- **新疆卫视** — `1920x1080` / `2.46 Mbps` / `IPv4` / 起播 `486ms` / 速度 `622 KB/s` (`best-fan-all`)
- **西藏卫视** — `1920x1080` / `2.46 Mbps` / `IPv4` / 起播 `551ms` / 速度 `225 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `9.95 Mbps` / `IPv4` / 起播 `774ms` / 速度 `221 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `9.20 Mbps` / `IPv4` / 起播 `1591ms` / 速度 `460 KB/s` (`best-fan-all`)
- **三沙卫视** — `1920x1080` / `4.17 Mbps` / `IPv4` / 起播 `2437ms` / 速度 `263 KB/s` (`best-fan-all`)
- **延边卫视** — `1920x1080` / `1.87 Mbps` / `IPv4` / 起播 `906ms` / 速度 `880 KB/s` (`best-fan-all`)

### 北京地方 (8)
- **BRTV体育休闲** — `720P` / `8.01 Mbps` / `IPv6` / 起播 `158ms` / 速度 `2186 KB/s` (`suxuang-ipv6`)
- **BRTV新闻** — `720P` / `8.01 Mbps` / `IPv6` / 起播 `158ms` / 速度 `2281 KB/s` (`suxuang-ipv6`)
- **BRTV文艺** — `720P` / `8.01 Mbps` / `IPv6` / 起播 `109ms` / 速度 `4870 KB/s` (`suxuang-ipv6`)
- **BRTV纪实科教** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV影视** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV财经** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV生活** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV国际** — `720P` / `8.01 Mbps` / `IPv6` / 起播 `180ms` / 速度 `1563 KB/s` (`suxuang-ipv6`)

### 河北地方 (6)
- **河北4K** — `3840x2160` / `7.40 Mbps` / `IPv4` / 起播 `700ms` / 速度 `760 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.33 Mbps` / `IPv4` / 起播 `904ms` / 速度 `785 KB/s` (`vbskycn-ipv4`)
- **邯郸科技教育** — `1920x1080` / `0.97 Mbps` / `IPv4` / 起播 `1371ms` / 速度 `895 KB/s` (`vbskycn-ipv4`)
- **邯郸公共频道** — `1920x1080` / `1.12 Mbps` / `IPv4` / 起播 `1463ms` / 速度 `782 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `1.04 Mbps` / `IPv4` / 起播 `1546ms` / 速度 `783 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.98 Mbps` / `IPv4` / 起播 `1620ms` / 速度 `559 KB/s` (`vbskycn-ipv4`)

### 港台频道 (19)
- **TVB翡翠台** — `1920x1080` / `8.60 Mbps` / `IPv4` / 起播 `2008ms` / 速度 `1982 KB/s` (`suxuang-ipv6`)
- **TVB Plus** — `1920x1080` / `4.98 Mbps` / `IPv4` / 起播 `4097ms` / 速度 `1349 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1280x720` / `1.49 Mbps` / `IPv4` / 起播 `3298ms` / 速度 `1165 KB/s` (`Guovin-iptv-api`)
- **ViuTV** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `1714ms` / 速度 `3435 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `3.80 Mbps` / `IPv4` / 起播 `2456ms` / 速度 `879 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `720P` / `IPv4` / 起播 `689ms` / 速度 `633 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `720P` / `8.91 Mbps` / `IPv4` / 起播 `783ms` / 速度 `567 KB/s` (`best-fan-all`)
- **凤凰香港** — `720P` / `IPv4` / 起播 `670ms` / 速度 `581 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `6.30 Mbps` / `IPv4` / 起播 `2626ms` / 速度 `3218 KB/s` (`suxuang-ipv6`)
- **港台电视32** — `1920x1080` / `5.74 Mbps` / `IPv4` / 起播 `2234ms` / 速度 `298 KB/s` (`suxuang-ipv4`)
- **TVBS亚洲** — `1920x1080` / `2.67 Mbps` / `IPv4` / 起播 `1099ms` / 速度 `724 KB/s` (`Guovin-iptv-api`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `631ms` / 速度 `2406 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `638ms` / 速度 `758 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.17 Mbps` / `IPv4` / 起播 `1287ms` / 速度 `722 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `477ms` / 速度 `1413 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.20 Mbps` / `IPv4` / 起播 `1996ms` / 速度 `843 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `0.84 Mbps` / `IPv4` / 起播 `1159ms` / 速度 `693 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.27 Mbps` / `IPv4` / 起播 `605ms` / 速度 `1779 KB/s` (`suxuang-ipv6`)
- **翡翠台北美版** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `2270ms` / 速度 `1343 KB/s` (`suxuang-ipv4`)

### HBO频道 (6)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `1803ms` / 速度 `356 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.11 Mbps` / `IPv4` / 起播 `3061ms` / 速度 `1053 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.64 Mbps` / `IPv4` / 起播 `2696ms` / 速度 `344 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.03 Mbps` / `IPv4` / 起播 `2071ms` / 速度 `484 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.22 Mbps` / `IPv4` / 起播 `2056ms` / 速度 `1208 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `1912ms` / 速度 `355 KB/s` (`iptv-org-index`)

### BBC频道 (5)
- **BBC Earth Czechia** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `1903ms` / 速度 `444 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.83 Mbps` / `IPv4` / 起播 `1594ms` / 速度 `428 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.19 Mbps` / `IPv4` / 起播 `1556ms` / 速度 `414 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `3.71 Mbps` / `IPv4` / 起播 `2290ms` / 速度 `715 KB/s` (`iptv-org-index`)
- **CBeebies Asia Vietnam** — `720P` / `IPv4` / 起播 `817ms` / 速度 `692 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (36)
- **ABC News (Australia)** — `1280x720` / `1.99 Mbps` / `IPv4` / 起播 `2305ms` / 速度 `2145 KB/s` (`iptv-org-index`)
- **ABC News Live** — `1920x1080` / `4.87 Mbps` / `IPv4` / 起播 `3465ms` / 速度 `2570 KB/s` (`suxuang-ipv6`)
- **ABC News Live 1** — `1920x1080` / `4.89 Mbps` / `IPv4` / 起播 `4054ms` / 速度 `607 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `5.65 Mbps` / `IPv4` / 起播 `1567ms` / 速度 `2846 KB/s` (`iptv-org-index`)
- **Bloomberg Asia** — `1280x720` / `0.96 Mbps` / `IPv4` / 起播 `3284ms` / 速度 `1743 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `3.26 Mbps` / `IPv4` / 起播 `4103ms` / 速度 `1790 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1920x1080` / `2.76 Mbps` / `IPv4` / 起播 `2738ms` / 速度 `435 KB/s` (`iptv-org-index`)
- **Bloomberg TV Bulgaria** — `720P` / `IPv4` / 起播 `1718ms` / 速度 `252 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `2.78 Mbps` / `IPv4` / 起播 `3768ms` / 速度 `615 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `5.45 Mbps` / `IPv4` / 起播 `3274ms` / 速度 `1114 KB/s` (`Free-TV-IPTV`)
- **CNA** — `1920x1080` / `4.75 Mbps` / `IPv4` / 起播 `1232ms` / 速度 `1684 KB/s` (`suxuang-ipv6`)
- **CNBC UK** — `1920x1080` / `4.50 Mbps` / `IPv4` / 起播 `3418ms` / 速度 `3465 KB/s` (`iptv-org-index`)
- **CNN** — `1920x1080` / `1.06 Mbps` / `IPv4` / 起播 `2557ms` / 速度 `555 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.37 Mbps` / `IPv4` / 起播 `2912ms` / 速度 `1630 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.33 Mbps` / `IPv4` / 起播 `2996ms` / 速度 `1917 KB/s` (`iptv-org-index`)
- **DW English** — `1920x1080` / `5.12 Mbps` / `IPv4` / 起播 `1544ms` / 速度 `3008 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (Bulgaria)** — `720P` / `IPv4` / 起播 `1273ms` / 速度 `357 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `5.05 Mbps` / `IPv4` / 起播 `2690ms` / 速度 `643 KB/s` (`iptv-org-index`)
- **Discovery Channel Southeast Asia** — `720P` / `IPv4` / 起播 `3114ms` / 速度 `234 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1920x1080` / `5.04 Mbps` / `IPv4` / 起播 `2976ms` / 速度 `400 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.51 Mbps` / `IPv4` / 起播 `3925ms` / 速度 `516 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `2.73 Mbps` / `IPv4` / 起播 `3362ms` / 速度 `445 KB/s` (`iptv-org-index`)
- **Fox (United States) WFTX-TV** — `1280x720` / `1.65 Mbps` / `IPv4` / 起播 `2600ms` / 速度 `2903 KB/s` (`iptv-org-index`)
- **Fox (United States) WXXV-TV** — `1280x720` / `3.16 Mbps` / `IPv4` / 起播 `3979ms` / 速度 `752 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `5.24 Mbps` / `IPv4` / 起播 `4097ms` / 速度 `526 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1920x1080` / `3.12 Mbps` / `IPv4` / 起播 `2069ms` / 速度 `495 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `1.03 Mbps` / `IPv4` / 起播 `3873ms` / 速度 `717 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.78 Mbps` / `IPv4` / 起播 `4056ms` / 速度 `393 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.83 Mbps` / `IPv4` / 起播 `2775ms` / 速度 `1752 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.71 Mbps` / `IPv4` / 起播 `3184ms` / 速度 `2807 KB/s` (`Free-TV-IPTV`)
- **National Geographic (United States)** — `1280x720` / `0.99 Mbps` / `IPv4` / 起播 `2069ms` / 速度 `268 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `3421ms` / 速度 `531 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `3.54 Mbps` / `IPv4` / 起播 `3485ms` / 速度 `549 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `2.58 Mbps` / `IPv4` / 起播 `3362ms` / 速度 `705 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `3.03 Mbps` / `IPv4` / 起播 `3129ms` / 速度 `629 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.49 Mbps` / `IPv4` / 起播 `3379ms` / 速度 `1863 KB/s` (`Free-TV-IPTV`)

### 日本频道 (9)
- **CNNj** — `1920x1080` / `1.40 Mbps` / `IPv4` / 起播 `678ms` / 速度 `668 KB/s` (`iptv-org-jp`)
- **Cartoon Network (Japan)** — `1920x1080` / `2.16 Mbps` / `IPv4` / 起播 `814ms` / 速度 `664 KB/s` (`iptv-org-jp`)
- **Disney Channel (Japan)** — `1920x1080` / `2.16 Mbps` / `IPv4` / 起播 `677ms` / 速度 `676 KB/s` (`iptv-org-jp`)
- **MTV (Japan)** — `1920x1080` / `1.41 Mbps` / `IPv4` / 起播 `936ms` / 速度 `594 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.53 Mbps` / `IPv4` / 起播 `1830ms` / 速度 `2403 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `3.83 Mbps` / `IPv4` / 起播 `2482ms` / 速度 `1264 KB/s` (`iptv-org-index`)
- **TV-U Yamagata** — `1440x1080` / `16.45 Mbps` / `IPv4` / 起播 `2246ms` / 速度 `1755 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.27 Mbps` / `IPv4` / 起播 `1852ms` / 速度 `1415 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `16.35 Mbps` / `IPv4` / 起播 `1956ms` / 速度 `1207 KB/s` (`iptv-org-jp`)

### 韩国频道 (13)
- **Arirang TV** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `1221ms` / 速度 `1108 KB/s` (`suxuang-ipv6`)
- **Arirang UN** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `4075ms` / 速度 `1191 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.60 Mbps` / `IPv4` / 起播 `1292ms` / 速度 `489 KB/s` (`Free-TV-IPTV`)
- **Gugak TV** — `1920x1080` / `4.38 Mbps` / `IPv4` / 起播 `2892ms` / 速度 `1765 KB/s` (`iptv-org-kr`)
- **Gugbang TV** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `1340ms` / 速度 `1189 KB/s` (`iptv-org-kr`)
- **NBS** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `3130ms` / 速度 `2077 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.10 Mbps` / `IPv4` / 起播 `2033ms` / 速度 `1807 KB/s` (`iptv-org-kr`)
- **OUN** — `1920x1080` / `2.20 Mbps` / `IPv4` / 起播 `2678ms` / 速度 `1643 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.66 Mbps` / `IPv4` / 起播 `1514ms` / 速度 `2765 KB/s` (`iptv-org-kr`)
- **TBS TV** — `1920x1080` / `4.60 Mbps` / `IPv4` / 起播 `2238ms` / 速度 `2211 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `4.12 Mbps` / `IPv4` / 起播 `3117ms` / 速度 `2740 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.47 Mbps` / `IPv4` / 起播 `3375ms` / 速度 `1172 KB/s` (`iptv-org-kr`)
- **WBC TV** — `1920x1080` / `2.75 Mbps` / `IPv4` / 起播 `3082ms` / 速度 `661 KB/s` (`iptv-org-kr`)
