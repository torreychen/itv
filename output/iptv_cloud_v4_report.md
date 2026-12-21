# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-21 04:56:58`
- **耗时**: `134.4s`
- **真播 + 清晰度通过率**: `556 / 1817` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 25 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV5、CCTV5+、CCTV6、CCTV7 等 (25 个) |
| 全国卫视 | 37 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (37 个) |
| 河北地方 | 6 | 河北4K、河北农民、邯郸新闻、邯郸公共频道、邢台生活、邢台综合 |
| 港台频道 | 23 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (23 个) |
| HBO频道 | 14 | HBO Asia、HBO Family Latin America、HBO Family Latin America HD、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland) 等 (14 个) |
| BBC频道 | 17 | BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth US、BBC First Turkiye、BBC Food 等 (17 个) |
| 欧美新闻财经 | 60 | ABC News (Australia)、ABC News (India)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg 等 (60 个) |
| 日本频道 | 7 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、Sakuranbo TV、Weathernews、YTS Yamagata TV |
| 韩国频道 | 18 | Arirang TV、Arirang UN、Arirang World、EBS Cinema、EBS Musika、EbS、EbS+、Gugbang TV 等 (18 个) |

## 淘汰原因统计

- `URLError`: 487 条
- `HTTP 404`: 130 条
- `HTTP 403`: 113 条
- `SD N`: 110 条
- `TimeoutError`: 73 条
- `slow speed N`: 72 条
- `HTML page`: 63 条
- `HTTP 429`: 42 条
- `HTTP 500`: 41 条
- `low bitrate N`: 29 条
- `slow startup N`: 15 条
- `VOD/loop playlist`: 9 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 49 |
| 备用源 · 移动IPv6 | 4 |
| 备用源 · 国内公网(vbskycn) | 14 |
| 备用源 · 国内公网(suxuang) | 8 |
| 备用源 · 国内公网(ChinaIPTV) | 2 |
| 备用源 · 国内公网(Guovin) | 49 |
| 备用源 · 海外官方(Free-TV) | 10 |
| 备用源 · 海外(iptv-org) | 10 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (25)
- **CCTV1** — `1920x1080` / `8.46 Mbps` / `IPv4` / 起播 `1018ms` / 速度 `582 KB/s` (`best-fan-all`)
- **CCTV2** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `2020ms` / 速度 `560 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `3.20 Mbps` / `IPv4` / 起播 `371ms` / 速度 `1851 KB/s` (`Guovin-iptv-api`)
- **CCTV4** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `371ms` / 速度 `2021 KB/s` (`Guovin-iptv-api`)
- **CCTV5** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `282ms` / 速度 `1980 KB/s` (`Guovin-iptv-api`)
- **CCTV5+** — `1920x1080` / `13.32 Mbps` / `IPv4` / 起播 `727ms` / 速度 `803 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `8.60 Mbps` / `IPv4` / 起播 `985ms` / 速度 `455 KB/s` (`best-fan-all`)
- **CCTV7** — `1920x1080` / `10.75 Mbps` / `IPv4` / 起播 `1142ms` / 速度 `512 KB/s` (`best-fan-all`)
- **CCTV8** — `1920x1080` / `9.25 Mbps` / `IPv4` / 起播 `1122ms` / 速度 `519 KB/s` (`best-fan-all`)
- **CCTV9** — `1920x1080` / `8.72 Mbps` / `IPv4` / 起播 `1017ms` / 速度 `575 KB/s` (`best-fan-all`)
- **CCTV10** — `1920x1080` / `8.86 Mbps` / `IPv4` / 起播 `1013ms` / 速度 `537 KB/s` (`best-fan-all`)
- **CCTV11** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `286ms` / 速度 `1944 KB/s` (`Guovin-iptv-api`)
- **CCTV12** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `280ms` / 速度 `1971 KB/s` (`Guovin-iptv-api`)
- **CCTV13** — `1920x1080` / `9.05 Mbps` / `IPv4` / 起播 `1004ms` / 速度 `601 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `8.63 Mbps` / `IPv4` / 起播 `1011ms` / 速度 `589 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `1333ms` / 速度 `540 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `372ms` / 速度 `1902 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `2.96 Mbps` / `IPv4` / 起播 `363ms` / 速度 `1923 KB/s` (`best-fan-all`)
- **CGTN** — `1920x1080` / `5.28 Mbps` / `IPv4` / 起播 `253ms` / 速度 `18332 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `647ms` / 速度 `2484 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.14 Mbps` / `IPv4` / 起播 `1165ms` / 速度 `915 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `595ms` / 速度 `2608 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.38 Mbps` / `IPv4` / 起播 `459ms` / 速度 `18257 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.13 Mbps` / `IPv4` / 起播 `739ms` / 速度 `1892 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `661ms` / 速度 `2594 KB/s` (`iptv-org-index`)

### 全国卫视 (37)
- **北京卫视** — `1920x1080` / `3.22 Mbps` / `IPv4` / 起播 `382ms` / 速度 `1877 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `3.43 Mbps` / `IPv4` / 起播 `367ms` / 速度 `1892 KB/s` (`best-fan-all`)
- **浙江卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `293ms` / 速度 `1877 KB/s` (`Guovin-iptv-api`)
- **江苏卫视** — `3840x2160` / `6.73 Mbps` / `IPv4` / 起播 `2573ms` / 速度 `575 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `289ms` / 速度 `1882 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `8.78 Mbps` / `IPv4` / 起播 `1017ms` / 速度 `574 KB/s` (`best-fan-all`)
- **广东卫视** — `1920x1080` / `3.26 Mbps` / `IPv4` / 起播 `282ms` / 速度 `1958 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `3.07 Mbps` / `IPv4` / 起播 `292ms` / 速度 `1903 KB/s` (`Guovin-iptv-api`)
- **河北卫视** — `3840x2160` / `7.43 Mbps` / `IPv4` / 起播 `2244ms` / 速度 `648 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `10.39 Mbps` / `IPv4` / 起播 `1112ms` / 速度 `538 KB/s` (`best-fan-all`)
- **安徽卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `369ms` / 速度 `1868 KB/s` (`best-fan-all`)
- **湖北卫视** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `368ms` / 速度 `1943 KB/s` (`Guovin-iptv-api`)
- **黑龙江卫视** — `1920x1080` / `9.03 Mbps` / `IPv4` / 起播 `1165ms` / 速度 `267 KB/s` (`best-fan-all`)
- **辽宁卫视** — `1920x1080` / `8.84 Mbps` / `IPv4` / 起播 `1020ms` / 速度 `408 KB/s` (`best-fan-all`)
- **四川卫视** — `1920x1080` / `3.79 Mbps` / `IPv4` / 起播 `370ms` / 速度 `1904 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `292ms` / 速度 `1910 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `362ms` / 速度 `1932 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `365ms` / 速度 `1968 KB/s` (`best-fan-all`)
- **东南卫视** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `423ms` / 速度 `1355 KB/s` (`Guovin-iptv-api`)
- **云南卫视** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `304ms` / 速度 `2411 KB/s` (`Guovin-iptv-api`)
- **贵州卫视** — `1920x1080` / `7.97 Mbps` / `IPv4` / 起播 `1045ms` / 速度 `337 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `3.37 Mbps` / `IPv4` / 起播 `365ms` / 速度 `1950 KB/s` (`best-fan-all`)
- **山西卫视** — `1920x1080` / `3.06 Mbps` / `IPv4` / 起播 `302ms` / 速度 `2329 KB/s` (`best-fan-all`)
- **陕西卫视** — `1920x1080` / `3.06 Mbps` / `IPv4` / 起播 `301ms` / 速度 `2376 KB/s` (`Guovin-iptv-api`)
- **吉林卫视** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `288ms` / 速度 `1904 KB/s` (`Guovin-iptv-api`)
- **内蒙古卫视** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `280ms` / 速度 `1966 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `3.06 Mbps` / `IPv4` / 起播 `302ms` / 速度 `2468 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `3.35 Mbps` / `IPv4` / 起播 `289ms` / 速度 `1875 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.39 Mbps` / `IPv4` / 起播 `291ms` / 速度 `1842 KB/s` (`Guovin-iptv-api`)
- **新疆卫视** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `285ms` / 速度 `1932 KB/s` (`best-fan-all`)
- **西藏卫视** — `1920x1080` / `3.26 Mbps` / `IPv4` / 起播 `414ms` / 速度 `2348 KB/s` (`Guovin-iptv-api`)
- **海南卫视** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `1186ms` / 速度 `533 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `368ms` / 速度 `1849 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `3.97 Mbps` / `IPv4` / 起播 `299ms` / 速度 `1853 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.19 Mbps` / `IPv4` / 起播 `379ms` / 速度 `1961 KB/s` (`best-fan-all`)
- **延边卫视** — `1920x1080` / `1.88 Mbps` / `IPv4` / 起播 `3294ms` / 速度 `2157 KB/s` (`best-fan-all`)
- **金鹰卡通** — `720P` / `3.48 Mbps` / `IPv4` / 起播 `1253ms` / 速度 `450 KB/s` (`best-fan-all`)

### 河北地方 (6)
- **河北4K** — `3840x2160` / `7.66 Mbps` / `IPv4` / 起播 `1523ms` / 速度 `656 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.35 Mbps` / `IPv4` / 起播 `2382ms` / 速度 `653 KB/s` (`vbskycn-ipv4`)
- **邯郸新闻** — `1920x1080` / `3.74 Mbps` / `IPv4` / 起播 `2466ms` / 速度 `558 KB/s` (`vbskycn-ipv4`)
- **邯郸公共频道** — `1920x1080` / `2.16 Mbps` / `IPv4` / 起播 `2367ms` / 速度 `616 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `1.05 Mbps` / `IPv4` / 起播 `2521ms` / 速度 `582 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `720P` / `1.98 Mbps` / `IPv4` / 起播 `1106ms` / 速度 `444 KB/s` (`suxuang-ipv4`)

### 港台频道 (23)
- **TVB翡翠台** — `1920x1080` / `8.57 Mbps` / `IPv4` / 起播 `456ms` / 速度 `14095 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `4.09 Mbps` / `IPv4` / 起播 `316ms` / 速度 `3491 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `4.92 Mbps` / `IPv4` / 起播 `485ms` / 速度 `6664 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `2.95 Mbps` / `IPv4` / 起播 `137ms` / 速度 `14196 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.84 Mbps` / `IPv4` / 起播 `225ms` / 速度 `6306 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `2.58 Mbps` / `IPv4` / 起播 `257ms` / 速度 `8877 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.77 Mbps` / `IPv4` / 起播 `537ms` / 速度 `4330 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.57 Mbps` / `IPv4` / 起播 `239ms` / 速度 `10841 KB/s` (`suxuang-ipv4`)
- **凤凰香港** — `720P` / `IPv4` / 起播 `404ms` / 速度 `500 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `6.17 Mbps` / `IPv4` / 起播 `371ms` / 速度 `1133 KB/s` (`suxuang-ipv4`)
- **港台电视32** — `1920x1080` / `5.36 Mbps` / `IPv4` / 起播 `354ms` / 速度 `6054 KB/s` (`suxuang-ipv6`)
- **TVBS亚洲** — `1920x1080` / `2.81 Mbps` / `IPv4` / 起播 `79ms` / 速度 `5164 KB/s` (`ChinaIPTV`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `715ms` / 速度 `353 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `718ms` / 速度 `323 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.18 Mbps` / `IPv4` / 起播 `58ms` / 速度 `4818 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `720ms` / 速度 `355 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.13 Mbps` / `IPv4` / 起播 `63ms` / 速度 `3602 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.28 Mbps` / `IPv4` / 起播 `57ms` / 速度 `5132 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.71 Mbps` / `IPv4` / 起播 `1224ms` / 速度 `431 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.77 Mbps` / `IPv4` / 起播 `237ms` / 速度 `5641 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.86 Mbps` / `IPv4` / 起播 `458ms` / 速度 `6108 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `511ms` / 速度 `6863 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.33 Mbps` / `IPv4` / 起播 `242ms` / 速度 `11980 KB/s` (`suxuang-ipv4`)

### HBO频道 (14)
- **HBO Asia** — `720P` / `IPv4` / 起播 `632ms` / 速度 `290 KB/s` (`iptv-org-index`)
- **HBO Family Latin America** — `1920x1080` / `2.67 Mbps` / `IPv4` / 起播 `636ms` / 速度 `988 KB/s` (`iptv-org-index`)
- **HBO Family Latin America HD** — `1920x1080` / `3.57 Mbps` / `IPv4` / 起播 `1795ms` / 速度 `1100 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `821ms` / 速度 `720 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.13 Mbps` / `IPv4` / 起播 `1014ms` / 速度 `823 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.62 Mbps` / `IPv4` / 起播 `630ms` / 速度 `998 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `824ms` / 速度 `705 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.13 Mbps` / `IPv4` / 起播 `1019ms` / 速度 `752 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `819ms` / 速度 `717 KB/s` (`iptv-org-index`)
- **HBO Comedy** — `1920x1080` / `3.69 Mbps` / `IPv4` / 起播 `1084ms` / 速度 `655 KB/s` (`iptv-org-index`)
- **HBO Latin America** — `1920x1080` / `3.06 Mbps` / `IPv4` / 起播 `1944ms` / 速度 `606 KB/s` (`iptv-org-index`)
- **HBO Pop Latin America** — `1920x1080` / `3.43 Mbps` / `IPv4` / 起播 `1745ms` / 速度 `526 KB/s` (`iptv-org-index`)
- **HBO Xtreme Latin America** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `1762ms` / 速度 `624 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `3.10 Mbps` / `IPv4` / 起播 `1838ms` / 速度 `933 KB/s` (`iptv-org-index`)

### BBC频道 (17)
- **BBC Drama** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `689ms` / 速度 `2153 KB/s` (`Free-TV-IPTV`)
- **BBC Drama US** — `1920x1080` / `4.40 Mbps` / `IPv4` / 起播 `91ms` / 速度 `26716 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.38 Mbps` / `IPv4` / 起播 `435ms` / 速度 `20984 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `795ms` / 速度 `732 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.81 Mbps` / `IPv4` / 起播 `797ms` / 速度 `736 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.38 Mbps` / `IPv4` / 起播 `893ms` / 速度 `1271 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.15 Mbps` / `IPv4` / 起播 `805ms` / 速度 `722 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.52 Mbps` / `IPv4` / 起播 `195ms` / 速度 `17199 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.38 Mbps` / `IPv4` / 起播 `529ms` / 速度 `5294 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.53 Mbps` / `IPv4` / 起播 `238ms` / 速度 `14843 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `4.62 Mbps` / `IPv4` / 起播 `141ms` / 速度 `7223 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `1130ms` / 速度 `738 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `442ms` / 速度 `1949 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.44 Mbps` / `IPv4` / 起播 `1816ms` / 速度 `764 KB/s` (`iptv-org-index`)
- **BBC One** — `1280x720` / `5.48 Mbps` / `IPv4` / 起播 `2496ms` / 速度 `757 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.59 Mbps` / `IPv4` / 起播 `1105ms` / 速度 `4067 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.33 Mbps` / `IPv4` / 起播 `1652ms` / 速度 `766 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (60)
- **ABC News (Australia)** — `1280x720` / `4.09 Mbps` / `IPv4` / 起播 `781ms` / 速度 `17971 KB/s` (`iptv-org-index`)
- **ABC News (India)** — `1280x720` / `1.32 Mbps` / `IPv4` / 起播 `2874ms` / 速度 `1766 KB/s` (`iptv-org-index`)
- **ABC News Live** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `1262ms` / 速度 `3135 KB/s` (`suxuang-ipv6`)
- **ABC News Live 1** — `1920x1080` / `5.00 Mbps` / `IPv4` / 起播 `1033ms` / 速度 `2177 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `5.67 Mbps` / `IPv4` / 起播 `116ms` / 速度 `7612 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.37 Mbps` / `IPv4` / 起播 `817ms` / 速度 `3888 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.82 Mbps` / `IPv4` / 起播 `1940ms` / 速度 `1043 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.38 Mbps` / `IPv4` / 起播 `338ms` / 速度 `13363 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.33 Mbps` / `IPv4` / 起播 `320ms` / 速度 `23470 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `0.82 Mbps` / `IPv4` / 起播 `2420ms` / 速度 `862 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `3.35 Mbps` / `IPv4` / 起播 `414ms` / 速度 `4109 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `4.84 Mbps` / `IPv4` / 起播 `911ms` / 速度 `1917 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1920x1080` / `3.04 Mbps` / `IPv4` / 起播 `439ms` / 速度 `1922 KB/s` (`iptv-org-index`)
- **Bloomberg TV +** — `3840x2160` / `10.34 Mbps` / `IPv4` / 起播 `866ms` / 速度 `2056 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.29 Mbps` / `IPv4` / 起播 `417ms` / 速度 `3954 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `348ms` / 速度 `13608 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `5.16 Mbps` / `IPv4` / 起播 `956ms` / 速度 `4318 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.41 Mbps` / `IPv4` / 起播 `768ms` / 速度 `24436 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `5.09 Mbps` / `IPv4` / 起播 `204ms` / 速度 `27717 KB/s` (`iptv-org-index`)
- **CNA International** — `1920x1080` / `5.52 Mbps` / `IPv4` / 起播 `4180ms` / 速度 `680 KB/s` (`iptv-org-index`)
- **CNBC Asia** — `1920x1080` / `5.37 Mbps` / `IPv4` / 起播 `3875ms` / 速度 `646 KB/s` (`iptv-org-index`)
- **CNBC Europe** — `1920x1080` / `4.24 Mbps` / `IPv4` / 起播 `143ms` / 速度 `7553 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `4.05 Mbps` / `IPv4` / 起播 `388ms` / 速度 `22920 KB/s` (`iptv-org-index`)
- **CNBC-e** — `1920x1080` / `1.68 Mbps` / `IPv4` / 起播 `3547ms` / 速度 `639 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `471ms` / 速度 `3194 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.49 Mbps` / `IPv4` / 起播 `1011ms` / 速度 `10262 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.94 Mbps` / `IPv4` / 起播 `1205ms` / 速度 `2083 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.05 Mbps` / `IPv4` / 起播 `159ms` / 速度 `8710 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `4.59 Mbps` / `IPv4` / 起播 `357ms` / 速度 `3683 KB/s` (`Free-TV-IPTV`)
- **DW English** — `1920x1080` / `5.27 Mbps` / `IPv4` / 起播 `317ms` / 速度 `6903 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `6.54 Mbps` / `IPv4` / 起播 `919ms` / 速度 `1635 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.88 Mbps` / `IPv4` / 起播 `1024ms` / 速度 `614 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `5.56 Mbps` / `IPv4` / 起播 `438ms` / 速度 `1940 KB/s` (`iptv-org-index`)
- **Discovery Channel Southeast Asia** — `720P` / `IPv4` / 起播 `625ms` / 速度 `283 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `2.10 Mbps` / `IPv4` / 起播 `1786ms` / 速度 `441 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.46 Mbps` / `IPv4` / 起播 `1490ms` / 速度 `714 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `2.29 Mbps` / `IPv4` / 起播 `1293ms` / 速度 `737 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.38 Mbps` / `IPv4` / 起播 `180ms` / 速度 `25995 KB/s` (`Free-TV-IPTV`)
- **Fox Soul** — `1920x1080` / `5.21 Mbps` / `IPv4` / 起播 `299ms` / 速度 `3952 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `1.83 Mbps` / `IPv4` / 起播 `1066ms` / 速度 `635 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `7.75 Mbps` / `IPv4` / 起播 `445ms` / 速度 `1460 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `5.06 Mbps` / `IPv4` / 起播 `1070ms` / 速度 `1020 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.07 Mbps` / `IPv4` / 起播 `189ms` / 速度 `5645 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `5.19 Mbps` / `IPv4` / 起播 `382ms` / 速度 `2183 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.15 Mbps` / `IPv4` / 起播 `419ms` / 速度 `1957 KB/s` (`iptv-org-index`)
- **France 24 English** — `1920x1080` / `4.93 Mbps` / `IPv4` / 起播 `3907ms` / 速度 `687 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `943ms` / 速度 `1717 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.76 Mbps` / `IPv4` / 起播 `301ms` / 速度 `5169 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.76 Mbps` / `IPv4` / 起播 `301ms` / 速度 `3937 KB/s` (`Free-TV-IPTV`)
- **National Geographic (Sweden)** — `1920x1080` / `4.85 Mbps` / `IPv4` / 起播 `1098ms` / 速度 `653 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `332ms` / 速度 `4099 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.04 Mbps` / `IPv4` / 起播 `70ms` / 速度 `22111 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `1.29 Mbps` / `IPv4` / 起播 `132ms` / 速度 `17529 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `2.29 Mbps` / `IPv4` / 起播 `168ms` / 速度 `24122 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `4.29 Mbps` / `IPv4` / 起播 `255ms` / 速度 `4573 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.47 Mbps` / `IPv4` / 起播 `320ms` / 速度 `4070 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `469ms` / 速度 `20486 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.45 Mbps` / `IPv4` / 起播 `276ms` / 速度 `4296 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.73 Mbps` / `IPv4` / 起播 `1147ms` / 速度 `1933 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `3.85 Mbps` / `IPv4` / 起播 `158ms` / 速度 `7737 KB/s` (`Free-TV-IPTV`)

### 日本频道 (7)
- **Animax Asia India** — `1920x1080` / `3.95 Mbps` / `IPv4` / 起播 `226ms` / 速度 `4991 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.36 Mbps` / `IPv4` / 起播 `660ms` / 速度 `2191 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.54 Mbps` / `IPv4` / 起播 `702ms` / 速度 `1889 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `2279ms` / 速度 `494 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `17.24 Mbps` / `IPv4` / 起播 `659ms` / 速度 `1813 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.68 Mbps` / `IPv4` / 起播 `1190ms` / 速度 `926 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `15.91 Mbps` / `IPv4` / 起播 `856ms` / 速度 `1195 KB/s` (`iptv-org-jp`)

### 韩国频道 (18)
- **Arirang TV** — `1920x1080` / `3.07 Mbps` / `IPv4` / 起播 `1374ms` / 速度 `745 KB/s` (`suxuang-ipv6`)
- **Arirang UN** — `1920x1080` / `3.91 Mbps` / `IPv4` / 起播 `1637ms` / 速度 `786 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.44 Mbps` / `IPv4` / 起播 `1279ms` / 速度 `702 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.49 Mbps` / `IPv4` / 起播 `1141ms` / 速度 `2139 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.97 Mbps` / `IPv4` / 起播 `1077ms` / 速度 `2140 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `10.17 Mbps` / `IPv4` / 起播 `2440ms` / 速度 `1061 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `9.98 Mbps` / `IPv4` / 起播 `2263ms` / 速度 `1062 KB/s` (`iptv-org-index`)
- **Gugbang TV** — `1920x1080` / `4.35 Mbps` / `IPv4` / 起播 `1696ms` / 速度 `419 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.26 Mbps` / `IPv4` / 起播 `1741ms` / 速度 `779 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `4.08 Mbps` / `IPv4` / 起播 `1216ms` / 速度 `433 KB/s` (`iptv-org-kr`)
- **KTV (South Korea)** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `3001ms` / 速度 `793 KB/s` (`iptv-org-kr`)
- **NBS** — `1280x720` / `2.25 Mbps` / `IPv4` / 起播 `2923ms` / 速度 `541 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.20 Mbps` / `IPv4` / 起播 `1314ms` / 速度 `673 KB/s` (`iptv-org-kr`)
- **OUN** — `1920x1080` / `2.22 Mbps` / `IPv4` / 起播 `4193ms` / 速度 `913 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.68 Mbps` / `IPv4` / 起播 `442ms` / 速度 `2228 KB/s` (`iptv-org-kr`)
- **TBS TV** — `1920x1080` / `7.30 Mbps` / `IPv4` / 起播 `2274ms` / 速度 `1370 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `4.50 Mbps` / `IPv4` / 起播 `1766ms` / 速度 `717 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.27 Mbps` / `IPv4` / 起播 `1780ms` / 速度 `737 KB/s` (`iptv-org-kr`)
