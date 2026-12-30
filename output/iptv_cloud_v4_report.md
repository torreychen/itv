# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-30 23:28:58`
- **耗时**: `145.4s`
- **真播 + 清晰度通过率**: `520 / 1821` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 27 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (27 个) |
| 全国卫视 | 38 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (38 个) |
| 河北地方 | 7 | 河北4K、河北农民、邯郸新闻、邯郸科技教育、邯郸公共频道、邢台生活、邢台综合 |
| 港台频道 | 23 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (23 个) |
| HBO频道 | 9 | HBO Family Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO (Czech Republic) 等 (9 个) |
| BBC频道 | 20 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth US、BBC First Turkiye 等 (20 个) |
| 欧美新闻财经 | 66 | ABC News、ABC News (Australia)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg 等 (66 个) |
| 日本频道 | 7 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 17 | ABN、Arirang TV、Arirang TV Korea、Arirang TV UN、Arirang World、EBS Cinema、EBS Musika、EbS 等 (17 个) |

## 淘汰原因统计

- `URLError`: 492 条
- `HTTP 404`: 121 条
- `HTTP 403`: 103 条
- `slow speed N`: 99 条
- `SD N`: 94 条
- `TimeoutError`: 73 条
- `HTML page`: 62 条
- `low bitrate N`: 52 条
- `HTTP 429`: 44 条
- `HTTP 500`: 41 条
- `slow startup N`: 27 条
- `VOD/loop playlist`: 9 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 48 |
| 备用源 · 移动IPv6 | 2 |
| 备用源 · 国内公网(vbskycn) | 4 |
| 备用源 · 国内公网(suxuang) | 9 |
| 备用源 · 国内公网(ChinaIPTV) | 3 |
| 备用源 · 国内公网(Guovin) | 48 |
| 备用源 · 海外官方(Free-TV) | 10 |
| 备用源 · 海外(iptv-org) | 8 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (27)
- **CCTV1** — `1920x1080` / `3.35 Mbps` / `IPv4` / 起播 `243ms` / 速度 `2783 KB/s` (`best-fan-all`)
- **CCTV2** — `1920x1080` / `7.60 Mbps` / `IPv4` / 起播 `1218ms` / 速度 `483 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `9.72 Mbps` / `IPv4` / 起播 `1240ms` / 速度 `484 KB/s` (`best-fan-all`)
- **CCTV4** — `1920x1080` / `8.78 Mbps` / `IPv4` / 起播 `1569ms` / 速度 `272 KB/s` (`best-fan-all`)
- **CCTV4K** — `4K` / `38.01 Mbps` / `IPv4` / 起播 `1959ms` / 速度 `477 KB/s` (`suxuang-ipv4`)
- **CCTV5** — `1920x1080` / `8.63 Mbps` / `IPv4` / 起播 `287ms` / 速度 `2789 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `8.00 Mbps` / `IPv4` / 起播 `1412ms` / 速度 `401 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `9.11 Mbps` / `IPv4` / 起播 `1377ms` / 速度 `429 KB/s` (`best-fan-all`)
- **CCTV7** — `1920x1080` / `10.28 Mbps` / `IPv4` / 起播 `1396ms` / 速度 `412 KB/s` (`best-fan-all`)
- **CCTV8** — `1920x1080` / `8.15 Mbps` / `IPv4` / 起播 `1268ms` / 速度 `471 KB/s` (`best-fan-all`)
- **CCTV8K** — `1920x1080` / `4.22 Mbps` / `IPv4` / 起播 `236ms` / 速度 `3011 KB/s` (`iptv-org-index`)
- **CCTV9** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `235ms` / 速度 `2992 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `241ms` / 速度 `3236 KB/s` (`Guovin-iptv-api`)
- **CCTV11** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `231ms` / 速度 `3005 KB/s` (`best-fan-all`)
- **CCTV12** — `1920x1080` / `9.00 Mbps` / `IPv4` / 起播 `1298ms` / 速度 `448 KB/s` (`best-fan-all`)
- **CCTV13** — `1920x1080` / `7.99 Mbps` / `IPv4` / 起播 `1266ms` / 速度 `293 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `8.69 Mbps` / `IPv4` / 起播 `1430ms` / 速度 `250 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `10.97 Mbps` / `IPv4` / 起播 `1084ms` / 速度 `537 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `8.64 Mbps` / `IPv4` / 起播 `235ms` / 速度 `3000 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `9.20 Mbps` / `IPv4` / 起播 `1411ms` / 速度 `414 KB/s` (`best-fan-all`)
- **CGTN** — `1920x1080` / `5.30 Mbps` / `IPv4` / 起播 `590ms` / 速度 `16191 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `491ms` / 速度 `3796 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.28 Mbps` / `IPv4` / 起播 `400ms` / 速度 `17895 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.20 Mbps` / `IPv4` / 起播 `1553ms` / 速度 `373 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.45 Mbps` / `IPv4` / 起播 `314ms` / 速度 `3263 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.46 Mbps` / `IPv4` / 起播 `509ms` / 速度 `2147 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `452ms` / 速度 `6847 KB/s` (`iptv-org-index`)

### 全国卫视 (38)
- **北京卫视** — `1920x1080` / `3.92 Mbps` / `IPv4` / 起播 `323ms` / 速度 `3012 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `3.77 Mbps` / `IPv4` / 起播 `232ms` / 速度 `3042 KB/s` (`Guovin-iptv-api`)
- **浙江卫视** — `1920x1080` / `3.21 Mbps` / `IPv4` / 起播 `233ms` / 速度 `3041 KB/s` (`Guovin-iptv-api`)
- **江苏卫视** — `3840x2160` / `7.08 Mbps` / `IPv4` / 起播 `3324ms` / 速度 `433 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `8.00 Mbps` / `IPv4` / 起播 `1320ms` / 速度 `336 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `6.20 Mbps` / `IPv4` / 起播 `300ms` / 速度 `1009 KB/s` (`best-fan-all`)
- **广东卫视** — `1920x1080` / `7.41 Mbps` / `IPv4` / 起播 `1229ms` / 速度 `473 KB/s` (`best-fan-all`)
- **山东卫视** — `1920x1080` / `8.00 Mbps` / `IPv4` / 起播 `1262ms` / 速度 `230 KB/s` (`best-fan-all`)
- **河北卫视** — `3840x2160` / `7.66 Mbps` / `IPv4` / 起播 `2285ms` / 速度 `460 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `4.03 Mbps` / `IPv4` / 起播 `241ms` / 速度 `2881 KB/s` (`Guovin-iptv-api`)
- **安徽卫视** — `1920x1080` / `4.02 Mbps` / `IPv4` / 起播 `234ms` / 速度 `2976 KB/s` (`Guovin-iptv-api`)
- **湖北卫视** — `1920x1080` / `8.58 Mbps` / `IPv4` / 起播 `1326ms` / 速度 `446 KB/s` (`best-fan-all`)
- **黑龙江卫视** — `1920x1080` / `8.88 Mbps` / `IPv4` / 起播 `1232ms` / 速度 `362 KB/s` (`best-fan-all`)
- **辽宁卫视** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `236ms` / 速度 `2975 KB/s` (`Guovin-iptv-api`)
- **四川卫视** — `1920x1080` / `10.34 Mbps` / `IPv4` / 起播 `1382ms` / 速度 `423 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `3.39 Mbps` / `IPv4` / 起播 `203ms` / 速度 `3807 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — `1920x1080` / `2.88 Mbps` / `IPv4` / 起播 `232ms` / 速度 `2996 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `4.16 Mbps` / `IPv4` / 起播 `233ms` / 速度 `3003 KB/s` (`Guovin-iptv-api`)
- **东南卫视** — `1920x1080` / `8.89 Mbps` / `IPv4` / 起播 `1335ms` / 速度 `488 KB/s` (`best-fan-all`)
- **云南卫视** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `193ms` / 速度 `3684 KB/s` (`Guovin-iptv-api`)
- **贵州卫视** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `193ms` / 速度 `3820 KB/s` (`Guovin-iptv-api`)
- **广西卫视** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `197ms` / 速度 `3892 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `257ms` / 速度 `3840 KB/s` (`best-fan-all`)
- **陕西卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `192ms` / 速度 `3824 KB/s` (`best-fan-all`)
- **吉林卫视** — `1920x1080` / `3.00 Mbps` / `IPv4` / 起播 `233ms` / 速度 `3019 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `1953ms` / 速度 `366 KB/s` (`vbskycn-ipv4`)
- **宁夏卫视** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `193ms` / 速度 `3879 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `193ms` / 速度 `3798 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `285ms` / 速度 `3028 KB/s` (`Guovin-iptv-api`)
- **新疆卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `235ms` / 速度 `2978 KB/s` (`Guovin-iptv-api`)
- **西藏卫视** — `1920x1080` / `2.60 Mbps` / `IPv4` / 起播 `3049ms` / 速度 `388 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `2350ms` / 速度 `465 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.57 Mbps` / `IPv4` / 起播 `191ms` / 速度 `3790 KB/s` (`best-fan-all`)
- **海峡卫视** — `1920x1080` / `4.55 Mbps` / `IPv4` / 起播 `1819ms` / 速度 `737 KB/s` (`suxuang-ipv4`)
- **大湾区卫视** — `1920x1080` / `3.75 Mbps` / `IPv4` / 起播 `233ms` / 速度 `2987 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `8.96 Mbps` / `IPv4` / 起播 `1280ms` / 速度 `457 KB/s` (`best-fan-all`)
- **延边卫视** — `1920x1080` / `1.90 Mbps` / `IPv4` / 起播 `3456ms` / 速度 `4325 KB/s` (`best-fan-all`)
- **金鹰卡通** — `720P` / `3.80 Mbps` / `IPv4` / 起播 `1429ms` / 速度 `404 KB/s` (`best-fan-all`)

### 河北地方 (7)
- **河北4K** — `3840x2160` / `7.38 Mbps` / `IPv4` / 起播 `1702ms` / 速度 `516 KB/s` (`suxuang-ipv4`)
- **河北农民** — `1280x720` / `2.44 Mbps` / `IPv4` / 起播 `3578ms` / 速度 `483 KB/s` (`vbskycn-ipv4`)
- **邯郸新闻** — `1920x1080` / `1.31 Mbps` / `IPv4` / 起播 `3332ms` / 速度 `471 KB/s` (`vbskycn-ipv4`)
- **邯郸科技教育** — `1920x1080` / `5.04 Mbps` / `IPv4` / 起播 `3271ms` / 速度 `450 KB/s` (`vbskycn-ipv4`)
- **邯郸公共频道** — `1920x1080` / `1.35 Mbps` / `IPv4` / 起播 `3164ms` / 速度 `530 KB/s` (`vbskycn-ipv4`)
- **邢台生活** — `1280x720` / `1.05 Mbps` / `IPv4` / 起播 `3621ms` / 速度 `558 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.18 Mbps` / `IPv4` / 起播 `1179ms` / 速度 `490 KB/s` (`suxuang-ipv4`)

### 港台频道 (23)
- **TVB翡翠台** — `3840x2160` / `15.66 Mbps` / `IPv4` / 起播 `270ms` / 速度 `3670 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `3.69 Mbps` / `IPv4` / 起播 `206ms` / 速度 `8310 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `243ms` / 速度 `2852 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `2.38 Mbps` / `IPv4` / 起播 `233ms` / 速度 `2771 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.59 Mbps` / `IPv4` / 起播 `176ms` / 速度 `7702 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `3.83 Mbps` / `IPv4` / 起播 `339ms` / 速度 `2641 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.73 Mbps` / `IPv4` / 起播 `285ms` / 速度 `3043 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `255ms` / 速度 `11872 KB/s` (`suxuang-ipv4`)
- **凤凰香港** — `720P` / `IPv4` / 起播 `500ms` / 速度 `401 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.36 Mbps` / `IPv4` / 起播 `331ms` / 速度 `3385 KB/s` (`suxuang-ipv6`)
- **港台电视32** — `1920x1080` / `5.43 Mbps` / `IPv4` / 起播 `296ms` / 速度 `4890 KB/s` (`suxuang-ipv6`)
- **TVBS亚洲** — `1920x1080` / `2.73 Mbps` / `IPv4` / 起播 `308ms` / 速度 `1890 KB/s` (`Guovin-iptv-api`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `968ms` / 速度 `301 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `970ms` / 速度 `238 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.17 Mbps` / `IPv4` / 起播 `311ms` / 速度 `1915 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `971ms` / 速度 `259 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.12 Mbps` / `IPv4` / 起播 `313ms` / 速度 `1222 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.02 Mbps` / `IPv4` / 起播 `309ms` / 速度 `1936 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.37 Mbps` / `IPv4` / 起播 `1681ms` / 速度 `314 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.73 Mbps` / `IPv4` / 起播 `246ms` / 速度 `7473 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.90 Mbps` / `IPv4` / 起播 `402ms` / 速度 `2564 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.72 Mbps` / `IPv4` / 起播 `251ms` / 速度 `2799 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `269ms` / 速度 `3339 KB/s` (`suxuang-ipv4`)

### HBO频道 (9)
- **HBO Family Latin America** — `1920x1080` / `2.53 Mbps` / `IPv4` / 起播 `488ms` / 速度 `645 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.19 Mbps` / `IPv4` / 起播 `550ms` / 速度 `1029 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.04 Mbps` / `IPv4` / 起播 `658ms` / 速度 `1237 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America** — `1280x720` / `3.13 Mbps` / `IPv4` / 起播 `3032ms` / 速度 `3050 KB/s` (`iptv-org-index`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.63 Mbps` / `IPv4` / 起播 `402ms` / 速度 `1361 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.33 Mbps` / `IPv4` / 起播 `559ms` / 速度 `791 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.11 Mbps` / `IPv4` / 起播 `614ms` / 速度 `1031 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `547ms` / 速度 `1032 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.73 Mbps` / `IPv4` / 起播 `2718ms` / 速度 `3034 KB/s` (`iptv-org-index`)

### BBC频道 (20)
- **BBC America** — `1920x1080` / `3.68 Mbps` / `IPv4` / 起播 `306ms` / 速度 `2759 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `348ms` / 速度 `2873 KB/s` (`Free-TV-IPTV`)
- **BBC Drama US** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `192ms` / 速度 `16659 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.50 Mbps` / `IPv4` / 起播 `88ms` / 速度 `11727 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `515ms` / 速度 `1136 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.92 Mbps` / `IPv4` / 起播 `520ms` / 速度 `1115 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `198ms` / 速度 `7259 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.15 Mbps` / `IPv4` / 起播 `513ms` / 速度 `1134 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.46 Mbps` / `IPv4` / 起播 `393ms` / 速度 `6002 KB/s` (`iptv-org-index`)
- **BBC Four** — `1280x720` / `2.77 Mbps` / `IPv4` / 起播 `622ms` / 速度 `1364 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.50 Mbps` / `IPv4` / 起播 `254ms` / 速度 `4196 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `374ms` / 速度 `15296 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `6.41 Mbps` / `IPv4` / 起播 `86ms` / 速度 `7505 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.27 Mbps` / `IPv4` / 起播 `751ms` / 速度 `1096 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `3.35 Mbps` / `IPv4` / 起播 `308ms` / 速度 `2846 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.82 Mbps` / `IPv4` / 起播 `1081ms` / 速度 `1228 KB/s` (`iptv-org-index`)
- **BBC Three** — `1920x1080` / `4.86 Mbps` / `IPv4` / 起播 `636ms` / 速度 `1350 KB/s` (`iptv-org-index`)
- **BBC Travel** — `1280x720` / `2.04 Mbps` / `IPv4` / 起播 `390ms` / 速度 `2503 KB/s` (`iptv-org-index`)
- **BBC Two** — `1920x1080` / `3.77 Mbps` / `IPv4` / 起播 `628ms` / 速度 `1357 KB/s` (`iptv-org-index`)
- **CBBC** — `720P` / `IPv4` / 起播 `265ms` / 速度 `577 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (66)
- **ABC News** — `1280x720` / `4.24 Mbps` / `IPv4` / 起播 `2317ms` / 速度 `498 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `1.59 Mbps` / `IPv4` / 起播 `613ms` / 速度 `6210 KB/s` (`iptv-org-index`)
- **ABC News Live** — `720P` / `2.56 Mbps` / `IPv4` / 起播 `1108ms` / 速度 `2512 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `5.04 Mbps` / `IPv4` / 起播 `786ms` / 速度 `1425 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.35 Mbps` / `IPv4` / 起播 `161ms` / 速度 `10838 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.33 Mbps` / `IPv4` / 起播 `347ms` / 速度 `4975 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.87 Mbps` / `IPv4` / 起播 `1805ms` / 速度 `665 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.99 Mbps` / `IPv4` / 起播 `126ms` / 速度 `18368 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.40 Mbps` / `IPv4` / 起播 `320ms` / 速度 `5826 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `0.82 Mbps` / `IPv4` / 起播 `2220ms` / 速度 `1390 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `1.15 Mbps` / `IPv4` / 起播 `140ms` / 速度 `15445 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `0.94 Mbps` / `IPv4` / 起播 `184ms` / 速度 `10542 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1280x720` / `1.64 Mbps` / `IPv4` / 起播 `372ms` / 速度 `3208 KB/s` (`Free-TV-IPTV`)
- **Bloomberg TV +** — `3840x2160` / `10.05 Mbps` / `IPv4` / 起播 `229ms` / 速度 `10189 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.41 Mbps` / `IPv4` / 起播 `468ms` / 速度 `6126 KB/s` (`iptv-org-index`)
- **Bloomberg TV Bulgaria** — `720P` / `IPv4` / 起播 `964ms` / 速度 `256 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `2.10 Mbps` / `IPv4` / 起播 `102ms` / 速度 `16609 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `4.83 Mbps` / `IPv4` / 起播 `753ms` / 速度 `2914 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.43 Mbps` / `IPv4` / 起播 `249ms` / 速度 `7983 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `4.67 Mbps` / `IPv4` / 起播 `123ms` / 速度 `23261 KB/s` (`suxuang-ipv6`)
- **CNA International** — `1280x720` / `2.08 Mbps` / `IPv4` / 起播 `2766ms` / 速度 `953 KB/s` (`iptv-org-index`)
- **CNBC Europe** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `315ms` / 速度 `3691 KB/s` (`Free-TV-IPTV`)
- **CNBC-e** — `1920x1080` / `2.55 Mbps` / `IPv4` / 起播 `2448ms` / 速度 `950 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `367ms` / 速度 `3251 KB/s` (`iptv-org-index`)
- **CNN Headlines International** — `720P` / `2.48 Mbps` / `IPv4` / 起播 `1005ms` / 速度 `5685 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.46 Mbps` / `IPv4` / 起播 `747ms` / 速度 `2447 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.01 Mbps` / `IPv4` / 起播 `597ms` / 速度 `6224 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.49 Mbps` / `IPv4` / 起播 `244ms` / 速度 `8844 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `7.89 Mbps` / `IPv4` / 起播 `1119ms` / 速度 `1589 KB/s` (`iptv-org-index`)
- **DW English** — `1920x1080` / `5.18 Mbps` / `IPv4` / 起播 `89ms` / 速度 `10373 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `6.44 Mbps` / `IPv4` / 起播 `468ms` / 速度 `2871 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (Bulgaria)** — `720P` / `IPv4` / 起播 `591ms` / 速度 `385 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.89 Mbps` / `IPv4` / 起播 `634ms` / 速度 `1352 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `323ms` / 速度 `756 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `8.64 Mbps` / `IPv4` / 起播 `313ms` / 速度 `2756 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `2.50 Mbps` / `IPv4` / 起播 `1409ms` / 速度 `571 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.49 Mbps` / `IPv4` / 起播 `1201ms` / 速度 `1328 KB/s` (`Free-TV-IPTV`)
- **Euronews Bulgaria** — `720P` / `IPv4` / 起播 `971ms` / 速度 `380 KB/s` (`iptv-org-index`)
- **Euronews English** — `1920x1080` / `4.11 Mbps` / `IPv4` / 起播 `845ms` / 速度 `1126 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.50 Mbps` / `IPv4` / 起播 `116ms` / 速度 `7185 KB/s` (`Free-TV-IPTV`)
- **Fox News International** — `1920x1080` / `5.30 Mbps` / `IPv4` / 起播 `1400ms` / 速度 `1448 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `4.91 Mbps` / `IPv4` / 起播 `161ms` / 速度 `21482 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `2.91 Mbps` / `IPv4` / 起播 `808ms` / 速度 `1079 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `2.66 Mbps` / `IPv4` / 起播 `345ms` / 速度 `655 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `4.76 Mbps` / `IPv4` / 起播 `355ms` / 速度 `5089 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.22 Mbps` / `IPv4` / 起播 `465ms` / 速度 `1718 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `5.26 Mbps` / `IPv4` / 起播 `217ms` / 速度 `8080 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.05 Mbps` / `IPv4` / 起播 `589ms` / 速度 `1474 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.70 Mbps` / `IPv4` / 起播 `168ms` / 速度 `10153 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `379ms` / 速度 `4734 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `288ms` / 速度 `6643 KB/s` (`Free-TV-IPTV`)
- **National Geographic (Bulgaria)** — `720P` / `IPv4` / 起播 `863ms` / 速度 `257 KB/s` (`iptv-org-index`)
- **National Geographic (United States)** — `1280x720` / `4.09 Mbps` / `IPv4` / 起播 `325ms` / 速度 `2790 KB/s` (`iptv-org-index`)
- **National Geographic Wild (Bulgaria)** — `720P` / `IPv4` / 起播 `921ms` / 速度 `257 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `2.29 Mbps` / `IPv4` / 起播 `307ms` / 速度 `2805 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `341ms` / 速度 `14867 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.50 Mbps` / `IPv4` / 起播 `128ms` / 速度 `20922 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `1.70 Mbps` / `IPv4` / 起播 `161ms` / 速度 `19338 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `1.66 Mbps` / `IPv4` / 起播 `67ms` / 速度 `16460 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `2.63 Mbps` / `IPv4` / 起播 `68ms` / 速度 `18350 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.54 Mbps` / `IPv4` / 起播 `332ms` / 速度 `4109 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `218ms` / 速度 `19564 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `149ms` / 速度 `16086 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.62 Mbps` / `IPv4` / 起播 `860ms` / 速度 `1970 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.78 Mbps` / `IPv4` / 起播 `394ms` / 速度 `4134 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `4.06 Mbps` / `IPv4` / 起播 `753ms` / 速度 `1034 KB/s` (`Free-TV-IPTV`)

### 日本频道 (7)
- **Animax Asia India** — `1920x1080` / `4.67 Mbps` / `IPv4` / 起播 `574ms` / 速度 `1437 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.40 Mbps` / `IPv4` / 起播 `1659ms` / 速度 `1605 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.55 Mbps` / `IPv4` / 起播 `1278ms` / 速度 `1211 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `4.22 Mbps` / `IPv4` / 起播 `3133ms` / 速度 `540 KB/s` (`iptv-org-index`)
- **TV-U Yamagata** — `1440x1080` / `15.60 Mbps` / `IPv4` / 起播 `1013ms` / 速度 `1527 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.21 Mbps` / `IPv4` / 起播 `1051ms` / 速度 `593 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `16.20 Mbps` / `IPv4` / 起播 `661ms` / 速度 `3396 KB/s` (`iptv-org-jp`)

### 韩国频道 (17)
- **ABN** — `1280x720` / `1.22 Mbps` / `IPv4` / 起播 `2571ms` / 速度 `954 KB/s` (`iptv-org-kr`)
- **Arirang TV** — `1920x1080` / `3.65 Mbps` / `IPv4` / 起播 `1688ms` / 速度 `445 KB/s` (`suxuang-ipv6`)
- **Arirang TV Korea** — `1920x1080` / `3.96 Mbps` / `IPv4` / 起播 `2202ms` / 速度 `476 KB/s` (`iptv-org-kr`)
- **Arirang TV UN** — `1920x1080` / `3.69 Mbps` / `IPv4` / 起播 `2192ms` / 速度 `491 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `2.67 Mbps` / `IPv4` / 起播 `1872ms` / 速度 `486 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.38 Mbps` / `IPv4` / 起播 `754ms` / 速度 `979 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.61 Mbps` / `IPv4` / 起播 `2031ms` / 速度 `3919 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `9.97 Mbps` / `IPv4` / 起播 `1150ms` / 速度 `2005 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `9.94 Mbps` / `IPv4` / 起播 `563ms` / 速度 `16063 KB/s` (`iptv-org-index`)
- **Gugbang TV** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `2329ms` / 速度 `317 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.33 Mbps` / `IPv4` / 起播 `1095ms` / 速度 `1217 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `4.08 Mbps` / `IPv4` / 起播 `1672ms` / 速度 `314 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.22 Mbps` / `IPv4` / 起播 `1906ms` / 速度 `493 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.70 Mbps` / `IPv4` / 起播 `639ms` / 速度 `1927 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `4.09 Mbps` / `IPv4` / 起播 `2935ms` / 速度 `521 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.02 Mbps` / `IPv4` / 起播 `2985ms` / 速度 `509 KB/s` (`iptv-org-kr`)
- **WBC TV** — `1920x1080` / `2.75 Mbps` / `IPv4` / 起播 `3863ms` / 速度 `653 KB/s` (`iptv-org-kr`)
