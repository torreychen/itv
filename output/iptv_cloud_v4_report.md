# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-24 13:37:12`
- **耗时**: `151.9s`
- **真播 + 清晰度通过率**: `456 / 1791` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 27 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (27 个) |
| 全国卫视 | 35 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (35 个) |
| 河北地方 | 3 | 河北4K、邯郸公共频道、邢台综合 |
| 港台频道 | 23 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (23 个) |
| HBO频道 | 10 | HBO Family Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO (Czech Republic)、HBO Latin America SD 等 (10 个) |
| BBC频道 | 20 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth Middle East、BBC Earth US 等 (20 个) |
| 欧美新闻财经 | 65 | ABC News、ABC News (Australia)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg 等 (65 个) |
| 日本频道 | 8 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、Sakuranbo TV、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 13 | Arirang TV、Arirang World、EBS Cinema、EBS Musika、EbS、EbS+、KBS TV、KCTV 等 (13 个) |

## 淘汰原因统计

- `URLError`: 503 条
- `HTTP 403`: 140 条
- `TimeoutError`: 134 条
- `HTTP 404`: 118 条
- `slow startup N`: 96 条
- `slow speed N`: 64 条
- `SD N`: 62 条
- `HTML page`: 62 条
- `HTTP 500`: 41 条
- `low bitrate N`: 18 条
- `VOD/loop playlist`: 17 条
- `HTTP 502`: 8 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 38 |
| 备用源 · 移动IPv6 | 4 |
| 备用源 · 国内公网(vbskycn) | 7 |
| 备用源 · 国内公网(suxuang) | 9 |
| 备用源 · 国内公网(ChinaIPTV) | 2 |
| 备用源 · 国内公网(Guovin) | 45 |
| 备用源 · 海外官方(Free-TV) | 14 |
| 备用源 · 海外(iptv-org) | 5 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (27)
- **CCTV1** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `112ms` / 速度 `6394 KB/s` (`best-fan-all`)
- **CCTV2** — `1280x720` / `2.77 Mbps` / `IPv4` / 起播 `117ms` / 速度 `6317 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `9.31 Mbps` / `IPv4` / 起播 `1021ms` / 速度 `568 KB/s` (`best-fan-all`)
- **CCTV4** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `187ms` / 速度 `6909 KB/s` (`Guovin-iptv-api`)
- **CCTV4K** — `1920x1080` / `3.01 Mbps` / `IPv4` / 起播 `115ms` / 速度 `6213 KB/s` (`best-fan-all`)
- **CCTV5** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `187ms` / 速度 `5464 KB/s` (`Guovin-iptv-api`)
- **CCTV5+** — `1280x720` / `0.87 Mbps` / `IPv4` / 起播 `111ms` / 速度 `5782 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `2.68 Mbps` / `IPv4` / 起播 `152ms` / 速度 `6417 KB/s` (`best-fan-all`)
- **CCTV7** — `1920x1080` / `3.75 Mbps` / `IPv4` / 起播 `111ms` / 速度 `6397 KB/s` (`best-fan-all`)
- **CCTV8** — `1280x720` / `1.12 Mbps` / `IPv4` / 起播 `112ms` / 速度 `6462 KB/s` (`best-fan-all`)
- **CCTV8K** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `228ms` / 速度 `236 KB/s` (`iptv-org-index`)
- **CCTV9** — `1920x1080` / `3.76 Mbps` / `IPv4` / 起播 `124ms` / 速度 `6327 KB/s` (`best-fan-all`)
- **CCTV10** — `1920x1080` / `3.36 Mbps` / `IPv4` / 起播 `119ms` / 速度 `6620 KB/s` (`Guovin-iptv-api`)
- **CCTV11** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `132ms` / 速度 `5475 KB/s` (`Guovin-iptv-api`)
- **CCTV12** — `1920x1080` / `3.42 Mbps` / `IPv4` / 起播 `162ms` / 速度 `6542 KB/s` (`Guovin-iptv-api`)
- **CCTV13** — `1920x1080` / `3.45 Mbps` / `IPv4` / 起播 `161ms` / 速度 `5382 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `3.26 Mbps` / `IPv4` / 起播 `111ms` / 速度 `6152 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `3.39 Mbps` / `IPv4` / 起播 `130ms` / 速度 `5367 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `9.77 Mbps` / `IPv4` / 起播 `1039ms` / 速度 `550 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `10.18 Mbps` / `IPv4` / 起播 `929ms` / 速度 `639 KB/s` (`best-fan-all`)
- **CGTN** — `1920x1080` / `5.35 Mbps` / `IPv4` / 起播 `707ms` / 速度 `4020 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `734ms` / 速度 `3208 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.69 Mbps` / `IPv4` / 起播 `715ms` / 速度 `2027 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `3.96 Mbps` / `IPv4` / 起播 `1015ms` / 速度 `3336 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.47 Mbps` / `IPv4` / 起播 `627ms` / 速度 `1829 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `3.96 Mbps` / `IPv4` / 起播 `415ms` / 速度 `3433 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `3.88 Mbps` / `IPv4` / 起播 `441ms` / 速度 `3969 KB/s` (`iptv-org-index`)

### 全国卫视 (35)
- **北京卫视** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `118ms` / 速度 `6316 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `8.60 Mbps` / `IPv4` / 起播 `1296ms` / 速度 `265 KB/s` (`best-fan-all`)
- **浙江卫视** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `122ms` / 速度 `6461 KB/s` (`best-fan-all`)
- **江苏卫视** — `3840x2160` / `7.07 Mbps` / `IPv4` / 起播 `2713ms` / 速度 `536 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `121ms` / 速度 `6369 KB/s` (`Guovin-iptv-api`)
- **深圳卫视** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `113ms` / 速度 `6476 KB/s` (`best-fan-all`)
- **广东卫视** — `1920x1080` / `3.27 Mbps` / `IPv4` / 起播 `129ms` / 速度 `4408 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `10.46 Mbps` / `IPv4` / 起播 `1299ms` / 速度 `449 KB/s` (`best-fan-all`)
- **河北卫视** — `1920x1080` / `3.77 Mbps` / `IPv4` / 起播 `95ms` / 速度 `5266 KB/s` (`best-fan-all`)
- **天津卫视** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `133ms` / 速度 `6855 KB/s` (`Guovin-iptv-api`)
- **安徽卫视** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `131ms` / 速度 `5379 KB/s` (`best-fan-all`)
- **湖北卫视** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `117ms` / 速度 `6521 KB/s` (`best-fan-all`)
- **黑龙江卫视** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `131ms` / 速度 `5171 KB/s` (`best-fan-all`)
- **辽宁卫视** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `118ms` / 速度 `6652 KB/s` (`best-fan-all`)
- **四川卫视** — `1920x1080` / `3.79 Mbps` / `IPv4` / 起播 `112ms` / 速度 `3953 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `10.49 Mbps` / `IPv4` / 起播 `1300ms` / 速度 `449 KB/s` (`best-fan-all`)
- **江西卫视** — `1920x1080` / `8.22 Mbps` / `IPv4` / 起播 `1252ms` / 速度 `236 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `3.54 Mbps` / `IPv4` / 起播 `120ms` / 速度 `5291 KB/s` (`Guovin-iptv-api`)
- **东南卫视** — `1920x1080` / `2.70 Mbps` / `IPv4` / 起播 `137ms` / 速度 `6993 KB/s` (`Guovin-iptv-api`)
- **云南卫视** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `103ms` / 速度 `4929 KB/s` (`Guovin-iptv-api`)
- **贵州卫视** — `1920x1080` / `3.77 Mbps` / `IPv4` / 起播 `161ms` / 速度 `6413 KB/s` (`Guovin-iptv-api`)
- **广西卫视** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `121ms` / 速度 `6065 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `119ms` / 速度 `3104 KB/s` (`best-fan-all`)
- **陕西卫视** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `111ms` / 速度 `6535 KB/s` (`best-fan-all`)
- **吉林卫视** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `171ms` / 速度 `6829 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `3.03 Mbps` / `IPv4` / 起播 `128ms` / 速度 `5482 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `3.01 Mbps` / `IPv4` / 起播 `103ms` / 速度 `5057 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `3.37 Mbps` / `IPv4` / 起播 `120ms` / 速度 `6473 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.72 Mbps` / `IPv4` / 起播 `145ms` / 速度 `6567 KB/s` (`best-fan-all`)
- **新疆卫视** — `1920x1080` / `3.74 Mbps` / `IPv4` / 起播 `124ms` / 速度 `5553 KB/s` (`Guovin-iptv-api`)
- **西藏卫视** — `1920x1080` / `3.03 Mbps` / `IPv4` / 起播 `100ms` / 速度 `5165 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `115ms` / 速度 `6539 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `3.85 Mbps` / `IPv4` / 起播 `117ms` / 速度 `6357 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `124ms` / 速度 `6465 KB/s` (`Guovin-iptv-api`)
- **延边卫视** — `1920x1080` / `1.88 Mbps` / `IPv4` / 起播 `2342ms` / 速度 `4290 KB/s` (`best-fan-all`)

### 河北地方 (3)
- **河北4K** — `3840x2160` / `7.42 Mbps` / `IPv4` / 起播 `2408ms` / 速度 `528 KB/s` (`suxuang-ipv4`)
- **邯郸公共频道** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `4012ms` / 速度 `766 KB/s` (`vbskycn-ipv4`)
- **邢台综合** — `1280x720` / `1.96 Mbps` / `IPv4` / 起播 `1690ms` / 速度 `397 KB/s` (`suxuang-ipv4`)

### 港台频道 (23)
- **TVB翡翠台** — `3840x2160` / `13.81 Mbps` / `IPv4` / 起播 `353ms` / 速度 `6878 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `3.27 Mbps` / `IPv4` / 起播 `304ms` / 速度 `2599 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `5.02 Mbps` / `IPv4` / 起播 `367ms` / 速度 `4494 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `4.67 Mbps` / `IPv4` / 起播 `241ms` / 速度 `5163 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.70 Mbps` / `IPv4` / 起播 `204ms` / 速度 `5441 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `229ms` / 速度 `5244 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `526ms` / 速度 `3053 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `294ms` / 速度 `4355 KB/s` (`suxuang-ipv4`)
- **凤凰香港** — `720P` / `IPv4` / 起播 `459ms` / 速度 `436 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.93 Mbps` / `IPv4` / 起播 `522ms` / 速度 `4427 KB/s` (`suxuang-ipv6`)
- **港台电视32** — `1920x1080` / `5.87 Mbps` / `IPv4` / 起播 `231ms` / 速度 `3671 KB/s` (`suxuang-ipv4`)
- **TVBS亚洲** — `1920x1080` / `2.73 Mbps` / `IPv4` / 起播 `293ms` / 速度 `2814 KB/s` (`ChinaIPTV`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `858ms` / 速度 `296 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `861ms` / 速度 `273 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.20 Mbps` / `IPv4` / 起播 `210ms` / 速度 `2786 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `855ms` / 速度 `294 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.16 Mbps` / `IPv4` / 起播 `208ms` / 速度 `2876 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.18 Mbps` / `IPv4` / 起播 `212ms` / 速度 `593 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.38 Mbps` / `IPv4` / 起播 `1480ms` / 速度 `357 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.62 Mbps` / `IPv4` / 起播 `288ms` / 速度 `3536 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.96 Mbps` / `IPv4` / 起播 `323ms` / 速度 `4253 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `322ms` / 速度 `2616 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `252ms` / 速度 `5397 KB/s` (`suxuang-ipv4`)

### HBO频道 (10)
- **HBO Family Latin America** — `1920x1080` / `2.56 Mbps` / `IPv4` / 起播 `491ms` / 速度 `934 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `2.97 Mbps` / `IPv4` / 起播 `683ms` / 速度 `637 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.11 Mbps` / `IPv4` / 起播 `857ms` / 速度 `927 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.56 Mbps` / `IPv4` / 起播 `493ms` / 速度 `1050 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.13 Mbps` / `IPv4` / 起播 `680ms` / 速度 `844 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.11 Mbps` / `IPv4` / 起播 `809ms` / 速度 `978 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.02 Mbps` / `IPv4` / 起播 `663ms` / 速度 `880 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.75 Mbps` / `IPv4` / 起播 `914ms` / 速度 `2486 KB/s` (`iptv-org-index`)
- **HBO Pop Latin America** — `1920x1080` / `1.81 Mbps` / `IPv4` / 起播 `243ms` / 速度 `3335 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `2.53 Mbps` / `IPv4` / 起播 `232ms` / 速度 `3295 KB/s` (`iptv-org-index`)

### BBC频道 (20)
- **BBC America** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `317ms` / 速度 `2651 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.26 Mbps` / `IPv4` / 起播 `339ms` / 速度 `5035 KB/s` (`iptv-org-index`)
- **BBC Drama US** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `353ms` / 速度 `5904 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.43 Mbps` / `IPv4` / 起播 `227ms` / 速度 `6436 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `651ms` / 速度 `891 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.84 Mbps` / `IPv4` / 起播 `672ms` / 速度 `668 KB/s` (`iptv-org-index`)
- **BBC Earth Middle East** — `1280x720` / `0.83 Mbps` / `IPv4` / 起播 `846ms` / 速度 `824 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `3.92 Mbps` / `IPv4` / 起播 `404ms` / 速度 `2011 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `665ms` / 速度 `868 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.74 Mbps` / `IPv4` / 起播 `413ms` / 速度 `2609 KB/s` (`iptv-org-index`)
- **BBC Four** — `1280x720` / `5.21 Mbps` / `IPv4` / 起播 `1981ms` / 速度 `1009 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.43 Mbps` / `IPv4` / 起播 `443ms` / 速度 `2648 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.52 Mbps` / `IPv4` / 起播 `312ms` / 速度 `2269 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.56 Mbps` / `IPv4` / 起播 `276ms` / 速度 `4796 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `932ms` / 速度 `845 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `3.07 Mbps` / `IPv4` / 起播 `311ms` / 速度 `2645 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.81 Mbps` / `IPv4` / 起播 `1533ms` / 速度 `945 KB/s` (`iptv-org-index`)
- **BBC One** — `1280x720` / `5.25 Mbps` / `IPv4` / 起播 `1755ms` / 速度 `1007 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `0.78 Mbps` / `IPv4` / 起播 `350ms` / 速度 `5377 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.52 Mbps` / `IPv4` / 起播 `1205ms` / 速度 `1008 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (65)
- **ABC News** — `1280x720` / `2.17 Mbps` / `IPv4` / 起播 `957ms` / 速度 `5103 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `1.45 Mbps` / `IPv4` / 起播 `444ms` / 速度 `5500 KB/s` (`iptv-org-index`)
- **ABC News Live** — `720P` / `2.46 Mbps` / `IPv4` / 起播 `376ms` / 速度 `5086 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `5.16 Mbps` / `IPv4` / 起播 `412ms` / 速度 `5442 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.56 Mbps` / `IPv4` / 起播 `207ms` / 速度 `3688 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.35 Mbps` / `IPv4` / 起播 `418ms` / 速度 `2697 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.82 Mbps` / `IPv4` / 起播 `1197ms` / 速度 `1147 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.42 Mbps` / `IPv4` / 起播 `375ms` / 速度 `3893 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.18 Mbps` / `IPv4` / 起播 `386ms` / 速度 `4459 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `0.78 Mbps` / `IPv4` / 起播 `2244ms` / 速度 `1082 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `3.93 Mbps` / `IPv4` / 起播 `472ms` / 速度 `3417 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `4.87 Mbps` / `IPv4` / 起播 `729ms` / 速度 `1334 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `312ms` / 速度 `2087 KB/s` (`iptv-org-index`)
- **Bloomberg TV +** — `3840x2160` / `10.72 Mbps` / `IPv4` / 起播 `476ms` / 速度 `2689 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.11 Mbps` / `IPv4` / 起播 `720ms` / 速度 `4217 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `4.02 Mbps` / `IPv4` / 起播 `416ms` / 速度 `3149 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `3.14 Mbps` / `IPv4` / 起播 `725ms` / 速度 `1461 KB/s` (`Free-TV-IPTV`)
- **CBS News 24/7** — `720P` / `2.46 Mbps` / `IPv4` / 起播 `882ms` / 速度 `6471 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `5.17 Mbps` / `IPv4` / 起播 `169ms` / 速度 `3825 KB/s` (`iptv-org-index`)
- **CNBC Europe** — `1920x1080` / `4.34 Mbps` / `IPv4` / 起播 `510ms` / 速度 `1879 KB/s` (`Free-TV-IPTV`)
- **CNBC UK** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `321ms` / 速度 `4568 KB/s` (`iptv-org-index`)
- **CNN** — `1920x1080` / `1.09 Mbps` / `IPv4` / 起播 `985ms` / 速度 `835 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.22 Mbps` / `IPv4` / 起播 `558ms` / 速度 `1487 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.08 Mbps` / `IPv4` / 起播 `820ms` / 速度 `2246 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.37 Mbps` / `IPv4` / 起播 `1814ms` / 速度 `3318 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `436ms` / 速度 `2200 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `7.78 Mbps` / `IPv4` / 起播 `1066ms` / 速度 `1465 KB/s` (`iptv-org-index`)
- **DW English** — `1920x1080` / `5.13 Mbps` / `IPv4` / 起播 `408ms` / 速度 `4090 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `5.16 Mbps` / `IPv4` / 起播 `685ms` / 速度 `3315 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (France)** — `1280x720` / `3.61 Mbps` / `IPv4` / 起播 `870ms` / 速度 `886 KB/s` (`iptv-org-index`)
- **Discovery Channel (India)** — `1920x1080` / `1.50 Mbps` / `IPv4` / 起播 `1705ms` / 速度 `514 KB/s` (`iptv-org-index`)
- **Discovery Channel (Norway)** — `1280x720` / `3.38 Mbps` / `IPv4` / 起播 `852ms` / 速度 `844 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.90 Mbps` / `IPv4` / 起播 `794ms` / 速度 `1067 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `4.79 Mbps` / `IPv4` / 起播 `305ms` / 速度 `2737 KB/s` (`iptv-org-index`)
- **Discovery Channel Southeast Asia** — `720P` / `IPv4` / 起播 `963ms` / 速度 `248 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `4.76 Mbps` / `IPv4` / 起播 `306ms` / 速度 `2740 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `2.82 Mbps` / `IPv4` / 起播 `1587ms` / 速度 `519 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.49 Mbps` / `IPv4` / 起播 `1211ms` / 速度 `919 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `2.57 Mbps` / `IPv4` / 起播 `1281ms` / 速度 `824 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.43 Mbps` / `IPv4` / 起播 `219ms` / 速度 `5720 KB/s` (`Free-TV-IPTV`)
- **Fox News International** — `1920x1080` / `4.04 Mbps` / `IPv4` / 起播 `495ms` / 速度 `1365 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `5.06 Mbps` / `IPv4` / 起播 `320ms` / 速度 `4954 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `2.54 Mbps` / `IPv4` / 起播 `829ms` / 速度 `848 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `8.07 Mbps` / `IPv4` / 起播 `320ms` / 速度 `2086 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `4.53 Mbps` / `IPv4` / 起播 `460ms` / 速度 `3708 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.25 Mbps` / `IPv4` / 起播 `587ms` / 速度 `1689 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `4.89 Mbps` / `IPv4` / 起播 `414ms` / 速度 `4766 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.16 Mbps` / `IPv4` / 起播 `581ms` / 速度 `1514 KB/s` (`iptv-org-index`)
- **Investigation Discovery Europe** — `1280x720` / `3.31 Mbps` / `IPv4` / 起播 `850ms` / 速度 `886 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.74 Mbps` / `IPv4` / 起播 `580ms` / 速度 `3963 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.64 Mbps` / `IPv4` / 起播 `392ms` / 速度 `2195 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.64 Mbps` / `IPv4` / 起播 `377ms` / 速度 `3622 KB/s` (`Free-TV-IPTV`)
- **National Geographic (Sweden)** — `1920x1080` / `3.39 Mbps` / `IPv4` / 起播 `856ms` / 速度 `870 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `1.27 Mbps` / `IPv4` / 起播 `313ms` / 速度 `2693 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `318ms` / 速度 `4531 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.34 Mbps` / `IPv4` / 起播 `342ms` / 速度 `3848 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `3.73 Mbps` / `IPv4` / 起播 `334ms` / 速度 `6853 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `3.73 Mbps` / `IPv4` / 起播 `248ms` / 速度 `3926 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `1.76 Mbps` / `IPv4` / 起播 `207ms` / 速度 `5895 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.52 Mbps` / `IPv4` / 起播 `314ms` / 速度 `3460 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.64 Mbps` / `IPv4` / 起播 `272ms` / 速度 `6163 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.45 Mbps` / `IPv4` / 起播 `442ms` / 速度 `1994 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.84 Mbps` / `IPv4` / 起播 `734ms` / 速度 `1285 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `4.35 Mbps` / `IPv4` / 起播 `502ms` / 速度 `2273 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `5.07 Mbps` / `IPv4` / 起播 `972ms` / 速度 `618 KB/s` (`Free-TV-IPTV`)

### 日本频道 (8)
- **Animax Asia India** — `1920x1080` / `4.58 Mbps` / `IPv4` / 起播 `944ms` / 速度 `545 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.48 Mbps` / `IPv4` / 起播 `1972ms` / 速度 `6620 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.52 Mbps` / `IPv4` / 起播 `1111ms` / 速度 `1173 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `4.13 Mbps` / `IPv4` / 起播 `3025ms` / 速度 `464 KB/s` (`iptv-org-index`)
- **Sakuranbo TV** — `1440x1080` / `17.58 Mbps` / `IPv4` / 起播 `1450ms` / 速度 `4108 KB/s` (`iptv-org-jp`)
- **TV-U Yamagata** — `1440x1080` / `15.55 Mbps` / `IPv4` / 起播 `1373ms` / 速度 `1429 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.60 Mbps` / `IPv4` / 起播 `1541ms` / 速度 `786 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `15.75 Mbps` / `IPv4` / 起播 `1040ms` / 速度 `1213 KB/s` (`iptv-org-jp`)

### 韩国频道 (13)
- **Arirang TV** — `1920x1080` / `3.93 Mbps` / `IPv4` / 起播 `498ms` / 速度 `5728 KB/s` (`suxuang-ipv6`)
- **Arirang World** — `1280x720` / `2.18 Mbps` / `IPv4` / 起播 `1742ms` / 速度 `517 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.38 Mbps` / `IPv4` / 起播 `658ms` / 速度 `3494 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.96 Mbps` / `IPv4` / 起播 `671ms` / 速度 `3051 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `10.50 Mbps` / `IPv4` / 起播 `707ms` / 速度 `8409 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `9.91 Mbps` / `IPv4` / 起播 `1468ms` / 速度 `1393 KB/s` (`iptv-org-index`)
- **KBS TV** — `1280x720` / `3.14 Mbps` / `IPv4` / 起播 `1506ms` / 速度 `995 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `3.88 Mbps` / `IPv4` / 起播 `1482ms` / 速度 `344 KB/s` (`iptv-org-kr`)
- **KTV (South Korea)** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `4147ms` / 速度 `672 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.10 Mbps` / `IPv4` / 起播 `1728ms` / 速度 `540 KB/s` (`iptv-org-kr`)
- **OUN** — `1920x1080` / `2.30 Mbps` / `IPv4` / 起播 `3720ms` / 速度 `1127 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.67 Mbps` / `IPv4` / 起播 `742ms` / 速度 `1467 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `4.11 Mbps` / `IPv4` / 起播 `2594ms` / 速度 `596 KB/s` (`iptv-org-kr`)
