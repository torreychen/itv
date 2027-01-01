# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2027-01-01 19:41:28`
- **耗时**: `137.9s`
- **真播 + 清晰度通过率**: `550 / 1823` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 27 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV4K、CCTV5、CCTV5+、CCTV6 等 (27 个) |
| 全国卫视 | 37 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (37 个) |
| 河北地方 | 1 | 河北4K |
| 港台频道 | 23 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (23 个) |
| HBO频道 | 11 | HBO Asia、HBO Family Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland) 等 (11 个) |
| BBC频道 | 20 | BBC America、BBC Drama、BBC Drama US、BBC Drama – Pluto TV、BBC Earth Czechia、BBC Earth Hungary、BBC Earth US、BBC First Turkiye 等 (20 个) |
| 欧美新闻财经 | 63 | ABC News、ABC News (Australia)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Antena 3 CNN、Bloomberg 等 (63 个) |
| 日本频道 | 5 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、Weathernews |
| 韩国频道 | 21 | ABN、Arirang TV、Arirang TV Korea、Arirang TV UN、Arirang World、EBS Cinema、EBS Musika、EbS 等 (21 个) |

## 淘汰原因统计

- `URLError`: 498 条
- `HTTP 404`: 123 条
- `TimeoutError`: 116 条
- `HTTP 403`: 97 条
- `SD N`: 91 条
- `HTML page`: 68 条
- `slow speed N`: 58 条
- `HTTP 429`: 41 条
- `HTTP 500`: 41 条
- `low bitrate N`: 31 条
- `slow startup N`: 12 条
- `VOD/loop playlist`: 9 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 47 |
| 备用源 · 移动IPv6 | 2 |
| 备用源 · 国内公网(vbskycn) | 5 |
| 备用源 · 国内公网(suxuang) | 7 |
| 备用源 · 国内公网(ChinaIPTV) | 3 |
| 备用源 · 国内公网(Guovin) | 48 |
| 备用源 · 海外官方(Free-TV) | 10 |
| 备用源 · 海外(iptv-org) | 8 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (27)
- **CCTV1** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `454ms` / 速度 `1979 KB/s` (`Guovin-iptv-api`)
- **CCTV2** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `357ms` / 速度 `1941 KB/s` (`best-fan-all`)
- **CCTV3** — `1920x1080` / `4.17 Mbps` / `IPv4` / 起播 `365ms` / 速度 `1948 KB/s` (`best-fan-all`)
- **CCTV4** — `1920x1080` / `10.18 Mbps` / `IPv4` / 起播 `935ms` / 速度 `622 KB/s` (`best-fan-all`)
- **CCTV4K** — `4K` / `23.30 Mbps` / `IPv4` / 起播 `1274ms` / 速度 `506 KB/s` (`vbskycn-ipv4`)
- **CCTV5** — `1920x1080` / `8.68 Mbps` / `IPv4` / 起播 `285ms` / 速度 `2010 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `8.57 Mbps` / `IPv4` / 起播 `787ms` / 速度 `567 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `2.88 Mbps` / `IPv4` / 起播 `372ms` / 速度 `1835 KB/s` (`Guovin-iptv-api`)
- **CCTV7** — `1920x1080` / `10.55 Mbps` / `IPv4` / 起播 `855ms` / 速度 `690 KB/s` (`best-fan-all`)
- **CCTV8** — `1920x1080` / `8.92 Mbps` / `IPv4` / 起播 `813ms` / 速度 `652 KB/s` (`best-fan-all`)
- **CCTV9** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `358ms` / 速度 `1994 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `377ms` / 速度 `2021 KB/s` (`Guovin-iptv-api`)
- **CCTV11** — `1920x1080` / `10.48 Mbps` / `IPv4` / 起播 `880ms` / 速度 `626 KB/s` (`best-fan-all`)
- **CCTV12** — `1920x1080` / `9.16 Mbps` / `IPv4` / 起播 `938ms` / 速度 `619 KB/s` (`best-fan-all`)
- **CCTV13** — `1920x1080` / `10.31 Mbps` / `IPv4` / 起播 `936ms` / 速度 `626 KB/s` (`best-fan-all`)
- **CCTV14** — `1920x1080` / `9.41 Mbps` / `IPv4` / 起播 `899ms` / 速度 `658 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `3.28 Mbps` / `IPv4` / 起播 `360ms` / 速度 `1987 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `10.32 Mbps` / `IPv4` / 起播 `907ms` / 速度 `473 KB/s` (`best-fan-all`)
- **CCTV17** — `1920x1080` / `3.29 Mbps` / `IPv4` / 起播 `360ms` / 速度 `1924 KB/s` (`best-fan-all`)
- **CCTV央视台球** — `1920x1080` / `8.81 Mbps` / `IPv4` / 起播 `908ms` / 速度 `246 KB/s` (`suxuang-ipv6`)
- **CGTN** — `1920x1080` / `5.42 Mbps` / `IPv4` / 起播 `599ms` / 速度 `26416 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.03 Mbps` / `IPv4` / 起播 `2828ms` / 速度 `2377 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.27 Mbps` / `IPv4` / 起播 `511ms` / 速度 `2294 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.00 Mbps` / `IPv4` / 起播 `646ms` / 速度 `2662 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `445ms` / 速度 `19601 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `3.86 Mbps` / `IPv4` / 起播 `847ms` / 速度 `1914 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.46 Mbps` / `IPv4` / 起播 `648ms` / 速度 `2673 KB/s` (`iptv-org-index`)

### 全国卫视 (37)
- **北京卫视** — `1920x1080` / `4.04 Mbps` / `IPv4` / 起播 `360ms` / 速度 `1917 KB/s` (`best-fan-all`)
- **湖南卫视** — `1920x1080` / `3.80 Mbps` / `IPv4` / 起播 `368ms` / 速度 `1941 KB/s` (`Guovin-iptv-api`)
- **浙江卫视** — `1920x1080` / `3.42 Mbps` / `IPv4` / 起播 `227ms` / 速度 `2383 KB/s` (`Guovin-iptv-api`)
- **江苏卫视** — `3840x2160` / `6.80 Mbps` / `IPv4` / 起播 `2234ms` / 速度 `845 KB/s` (`suxuang-ipv4`)
- **东方卫视** — `1920x1080` / `7.94 Mbps` / `IPv4` / 起播 `968ms` / 速度 `457 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `10.15 Mbps` / `IPv4` / 起播 `840ms` / 速度 `696 KB/s` (`best-fan-all`)
- **广东卫视** — `1920x1080` / `3.52 Mbps` / `IPv4` / 起播 `278ms` / 速度 `1891 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `7.97 Mbps` / `IPv4` / 起播 `809ms` / 速度 `728 KB/s` (`best-fan-all`)
- **河北卫视** — `3840x2160` / `7.53 Mbps` / `IPv4` / 起播 `1458ms` / 速度 `743 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `3.47 Mbps` / `IPv4` / 起播 `286ms` / 速度 `1968 KB/s` (`Guovin-iptv-api`)
- **安徽卫视** — `1920x1080` / `3.68 Mbps` / `IPv4` / 起播 `365ms` / 速度 `1920 KB/s` (`best-fan-all`)
- **湖北卫视** — `1920x1080` / `7.93 Mbps` / `IPv4` / 起播 `805ms` / 速度 `709 KB/s` (`best-fan-all`)
- **黑龙江卫视** — `1920x1080` / `10.73 Mbps` / `IPv4` / 起播 `917ms` / 速度 `634 KB/s` (`best-fan-all`)
- **辽宁卫视** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `284ms` / 速度 `1979 KB/s` (`Guovin-iptv-api`)
- **四川卫视** — `1920x1080` / `10.32 Mbps` / `IPv4` / 起播 `909ms` / 速度 `629 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `3.57 Mbps` / `IPv4` / 起播 `295ms` / 速度 `1891 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — `1920x1080` / `10.16 Mbps` / `IPv4` / 起播 `865ms` / 速度 `706 KB/s` (`best-fan-all`)
- **重庆卫视** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `402ms` / 速度 `2361 KB/s` (`Guovin-iptv-api`)
- **东南卫视** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `224ms` / 速度 `2378 KB/s` (`best-fan-all`)
- **云南卫视** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `296ms` / 速度 `2426 KB/s` (`Guovin-iptv-api`)
- **贵州卫视** — `1920x1080` / `8.30 Mbps` / `IPv4` / 起播 `941ms` / 速度 `397 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `3.25 Mbps` / `IPv4` / 起播 `290ms` / 速度 `1854 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `9.04 Mbps` / `IPv4` / 起播 `1283ms` / 速度 `272 KB/s` (`best-fan-all`)
- **陕西卫视** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `306ms` / 速度 `2457 KB/s` (`best-fan-all`)
- **吉林卫视** — `1920x1080` / `2.98 Mbps` / `IPv4` / 起播 `277ms` / 速度 `2021 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `4.65 Mbps` / `IPv4` / 起播 `1785ms` / 速度 `552 KB/s` (`vbskycn-ipv4`)
- **宁夏卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `300ms` / 速度 `2467 KB/s` (`best-fan-all`)
- **青海卫视** — `1920x1080` / `3.26 Mbps` / `IPv4` / 起播 `284ms` / 速度 `1890 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `809ms` / 速度 `553 KB/s` (`vbskycn-ipv4`)
- **新疆卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `229ms` / 速度 `2320 KB/s` (`best-fan-all`)
- **西藏卫视** — `1920x1080` / `2.71 Mbps` / `IPv4` / 起播 `1608ms` / 速度 `765 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `980ms` / 速度 `595 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.58 Mbps` / `IPv4` / 起播 `409ms` / 速度 `2311 KB/s` (`best-fan-all`)
- **大湾区卫视** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `291ms` / 速度 `1837 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `8.98 Mbps` / `IPv4` / 起播 `792ms` / 速度 `831 KB/s` (`best-fan-all`)
- **延边卫视** — `1920x1080` / `1.87 Mbps` / `IPv4` / 起播 `3334ms` / 速度 `2147 KB/s` (`best-fan-all`)
- **金鹰卡通** — `720P` / `3.63 Mbps` / `IPv4` / 起播 `1179ms` / 速度 `271 KB/s` (`best-fan-all`)

### 河北地方 (1)
- **河北4K** — `3840x2160` / `7.44 Mbps` / `IPv4` / 起播 `1066ms` / 速度 `849 KB/s` (`suxuang-ipv4`)

### 港台频道 (23)
- **TVB翡翠台** — `3840x2160` / `15.83 Mbps` / `IPv4` / 起播 `345ms` / 速度 `2908 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — `1920x1080` / `2.44 Mbps` / `IPv4` / 起播 `270ms` / 速度 `2971 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `3.11 Mbps` / `IPv4` / 起播 `163ms` / 速度 `7702 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `4.46 Mbps` / `IPv4` / 起播 `177ms` / 速度 `10487 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `4.73 Mbps` / `IPv4` / 起播 `154ms` / 速度 `9163 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `3.89 Mbps` / `IPv4` / 起播 `163ms` / 速度 `9477 KB/s` (`suxuang-ipv4`)
- **凤凰中文** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `215ms` / 速度 `7644 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `219ms` / 速度 `11400 KB/s` (`suxuang-ipv4`)
- **凤凰香港** — `720P` / `IPv4` / 起播 `404ms` / 速度 `250 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `5.27 Mbps` / `IPv4` / 起播 `389ms` / 速度 `2345 KB/s` (`suxuang-ipv6`)
- **港台电视32** — `1920x1080` / `4.79 Mbps` / `IPv4` / 起播 `360ms` / 速度 `4559 KB/s` (`suxuang-ipv6`)
- **TVBS亚洲** — `1920x1080` / `2.69 Mbps` / `IPv4` / 起播 `80ms` / 速度 `5790 KB/s` (`ChinaIPTV`)
- **TVBS新闻台** — `1280x720` / `1.74 Mbps` / `IPv4` / 起播 `718ms` / 速度 `406 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `1.26 Mbps` / `IPv4` / 起播 `724ms` / 速度 `324 KB/s` (`suxuang-ipv4`)
- **东森超视** — `1920x1080` / `1.20 Mbps` / `IPv4` / 起播 `60ms` / 速度 `5243 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — `1280x720` / `1.80 Mbps` / `IPv4` / 起播 `717ms` / 速度 `406 KB/s` (`suxuang-ipv6`)
- **台视新闻** — `1920x1080` / `1.20 Mbps` / `IPv4` / 起播 `54ms` / 速度 `5187 KB/s` (`suxuang-ipv4`)
- **民视新闻台** — `1920x1080` / `1.20 Mbps` / `IPv4` / 起播 `56ms` / 速度 `5467 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.32 Mbps` / `IPv4` / 起播 `1237ms` / 速度 `424 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — `1920x1080` / `3.44 Mbps` / `IPv4` / 起播 `226ms` / 速度 `10159 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `3.87 Mbps` / `IPv4` / 起播 `414ms` / 速度 `2059 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `3.56 Mbps` / `IPv4` / 起播 `254ms` / 速度 `1545 KB/s` (`Guovin-iptv-api`)
- **翡翠台北美版** — `1920x1080` / `4.23 Mbps` / `IPv4` / 起播 `239ms` / 速度 `8740 KB/s` (`suxuang-ipv4`)

### HBO频道 (11)
- **HBO Asia** — `720P` / `IPv4` / 起播 `815ms` / 速度 `284 KB/s` (`iptv-org-index`)
- **HBO Family Latin America** — `1920x1080` / `2.94 Mbps` / `IPv4` / 起播 `651ms` / 速度 `951 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `826ms` / 速度 `692 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.12 Mbps` / `IPv4` / 起播 `1032ms` / 速度 `674 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America** — `1280x720` / `3.77 Mbps` / `IPv4` / 起播 `1469ms` / 速度 `1963 KB/s` (`iptv-org-index`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.54 Mbps` / `IPv4` / 起播 `660ms` / 速度 `941 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.25 Mbps` / `IPv4` / 起播 `825ms` / 速度 `684 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.15 Mbps` / `IPv4` / 起播 `1043ms` / 速度 `688 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `831ms` / 速度 `693 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.71 Mbps` / `IPv4` / 起播 `1317ms` / 速度 `1930 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `2.67 Mbps` / `IPv4` / 起播 `504ms` / 速度 `1619 KB/s` (`iptv-org-index`)

### BBC频道 (20)
- **BBC America** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `464ms` / 速度 `1106 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `379ms` / 速度 `2002 KB/s` (`Free-TV-IPTV`)
- **BBC Drama US** — `1920x1080` / `4.48 Mbps` / `IPv4` / 起播 `213ms` / 速度 `24494 KB/s` (`iptv-org-index`)
- **BBC Drama – Pluto TV** — `720P` / `2.40 Mbps` / `IPv4` / 起播 `300ms` / 速度 `21140 KB/s` (`Free-TV-IPTV`)
- **BBC Earth Czechia** — `1920x1080` / `3.33 Mbps` / `IPv4` / 起播 `800ms` / 速度 `713 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.82 Mbps` / `IPv4` / 起播 `804ms` / 速度 `701 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `832ms` / 速度 `1554 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.15 Mbps` / `IPv4` / 起播 `797ms` / 速度 `716 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.81 Mbps` / `IPv4` / 起播 `109ms` / 速度 `11288 KB/s` (`iptv-org-index`)
- **BBC Four** — `1920x1080` / `7.50 Mbps` / `IPv4` / 起播 `1322ms` / 速度 `441 KB/s` (`iptv-org-index`)
- **BBC Home** — `720P` / `2.40 Mbps` / `IPv4` / 起播 `441ms` / 速度 `2771 KB/s` (`Free-TV-IPTV`)
- **BBC Home & Garden** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `171ms` / 速度 `9731 KB/s` (`iptv-org-index`)
- **BBC News** — `1280x720` / `5.13 Mbps` / `IPv4` / 起播 `142ms` / 速度 `9095 KB/s` (`Free-TV-IPTV`)
- **BBC News Europe** — `1920x1080` / `3.22 Mbps` / `IPv4` / 起播 `1208ms` / 速度 `492 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1920x1080` / `5.41 Mbps` / `IPv4` / 起播 `485ms` / 速度 `724 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.28 Mbps` / `IPv4` / 起播 `1868ms` / 速度 `740 KB/s` (`iptv-org-index`)
- **BBC Three** — `1920x1080` / `4.12 Mbps` / `IPv4` / 起播 `1243ms` / 速度 `586 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.58 Mbps` / `IPv4` / 起播 `980ms` / 速度 `4065 KB/s` (`iptv-org-index`)
- **BBC Two** — `1280x720` / `5.42 Mbps` / `IPv4` / 起播 `1220ms` / 速度 `736 KB/s` (`iptv-org-index`)
- **CBBC** — `720P` / `IPv4` / 起播 `425ms` / 速度 `356 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (63)
- **ABC News** — `1280x720` / `2.86 Mbps` / `IPv4` / 起播 `1698ms` / 速度 `722 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `2.57 Mbps` / `IPv4` / 起播 `243ms` / 速度 `25716 KB/s` (`iptv-org-index`)
- **ABC News Live** — `720P` / `2.49 Mbps` / `IPv4` / 起播 `1069ms` / 速度 `1088 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `5.05 Mbps` / `IPv4` / 起播 `361ms` / 速度 `8749 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.25 Mbps` / `IPv4` / 起播 `585ms` / 速度 `10216 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.34 Mbps` / `IPv4` / 起播 `661ms` / 速度 `5084 KB/s` (`Free-TV-IPTV`)
- **Antena 3 CNN** — `1920x1080` / `4.82 Mbps` / `IPv4` / 起播 `920ms` / 速度 `480 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `1.51 Mbps` / `IPv4` / 起播 `335ms` / 速度 `4151 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — `1280x720` / `1.46 Mbps` / `IPv4` / 起播 `529ms` / 速度 `4961 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `1.49 Mbps` / `IPv4` / 起播 `2881ms` / 速度 `850 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `3.19 Mbps` / `IPv4` / 起播 `424ms` / 速度 `4388 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `4.16 Mbps` / `IPv4` / 起播 `851ms` / 速度 `2023 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1920x1080` / `1.82 Mbps` / `IPv4` / 起播 `439ms` / 速度 `1790 KB/s` (`iptv-org-index`)
- **Bloomberg TV +** — `3840x2160` / `10.50 Mbps` / `IPv4` / 起播 `523ms` / 速度 `14901 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `1.41 Mbps` / `IPv4` / 起播 `480ms` / 速度 `5428 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `3.88 Mbps` / `IPv4` / 起播 `368ms` / 速度 `18114 KB/s` (`Free-TV-IPTV`)
- **CBS News** — `1920x1080` / `5.14 Mbps` / `IPv4` / 起播 `1126ms` / 速度 `3200 KB/s` (`Free-TV-IPTV`)
- **CNA** — `1920x1080` / `5.08 Mbps` / `IPv4` / 起播 `41ms` / 速度 `37508 KB/s` (`suxuang-ipv6`)
- **CNA International** — `1280x720` / `1.98 Mbps` / `IPv4` / 起播 `3273ms` / 速度 `781 KB/s` (`iptv-org-index`)
- **CNBC Europe** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `132ms` / 速度 `8867 KB/s` (`Free-TV-IPTV`)
- **CNBC-e** — `1920x1080` / `2.26 Mbps` / `IPv4` / 起播 `3828ms` / 速度 `631 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.00 Mbps` / `IPv4` / 起播 `460ms` / 速度 `2368 KB/s` (`iptv-org-index`)
- **CNN Headlines International** — `720P` / `2.70 Mbps` / `IPv4` / 起播 `822ms` / 速度 `4691 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.72 Mbps` / `IPv4` / 起播 `1763ms` / 速度 `6224 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.18 Mbps` / `IPv4` / 起播 `1161ms` / 速度 `2266 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.39 Mbps` / `IPv4` / 起播 `171ms` / 速度 `7865 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `4.72 Mbps` / `IPv4` / 起播 `334ms` / 速度 `4047 KB/s` (`Free-TV-IPTV`)
- **DW English** — `1920x1080` / `5.31 Mbps` / `IPv4` / 起播 `226ms` / 速度 `12987 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel** — `1920x1080` / `6.54 Mbps` / `IPv4` / 起播 `862ms` / 速度 `2034 KB/s` (`Free-TV-IPTV`)
- **Discovery Channel (India)** — `1920x1080` / `1.25 Mbps` / `IPv4` / 起播 `1604ms` / 速度 `520 KB/s` (`iptv-org-index`)
- **Discovery Channel (Russia)** — `1920x1080` / `4.99 Mbps` / `IPv4` / 起播 `1484ms` / 速度 `388 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.86 Mbps` / `IPv4` / 起播 `1345ms` / 速度 `586 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `5.42 Mbps` / `IPv4` / 起播 `438ms` / 速度 `1909 KB/s` (`iptv-org-index`)
- **Discovery Channel Southeast Asia** — `720P` / `IPv4` / 起播 `899ms` / 速度 `289 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `7.68 Mbps` / `IPv4` / 起播 `449ms` / 速度 `1680 KB/s` (`iptv-org-index`)
- **Discovery Science Europe UK** — `1280x720` / `8.16 Mbps` / `IPv4` / 起播 `1249ms` / 速度 `720 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `5.00 Mbps` / `IPv4` / 起播 `1856ms` / 速度 `433 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.53 Mbps` / `IPv4` / 起播 `1738ms` / 速度 `748 KB/s` (`Free-TV-IPTV`)
- **Euronews English** — `1920x1080` / `3.24 Mbps` / `IPv4` / 起播 `1292ms` / 速度 `709 KB/s` (`iptv-org-index`)
- **Euronews in diretta** — `720P` / `2.40 Mbps` / `IPv4` / 起播 `329ms` / 速度 `15675 KB/s` (`Free-TV-IPTV`)
- **Fox News International** — `1920x1080` / `4.93 Mbps` / `IPv4` / 起播 `736ms` / 速度 `911 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `5.34 Mbps` / `IPv4` / 起播 `300ms` / 速度 `4154 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `2.82 Mbps` / `IPv4` / 起播 `1222ms` / 速度 `577 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `5.68 Mbps` / `IPv4` / 起播 `450ms` / 速度 `1913 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `5.02 Mbps` / `IPv4` / 起播 `278ms` / 速度 `7054 KB/s` (`iptv-org-index`)
- **France 24** — `1920x1080` / `5.21 Mbps` / `IPv4` / 起播 `547ms` / 速度 `5109 KB/s` (`iptv-org-index`)
- **Investigation Discovery (India)** — `1920x1080` / `1.35 Mbps` / `IPv4` / 起播 `1622ms` / 速度 `442 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.59 Mbps` / `IPv4` / 起播 `433ms` / 速度 `7182 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `4.77 Mbps` / `IPv4` / 起播 `244ms` / 速度 `4781 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `4.64 Mbps` / `IPv4` / 起播 `299ms` / 速度 `3642 KB/s` (`Free-TV-IPTV`)
- **National Geographic (United States)** — `1280x720` / `4.10 Mbps` / `IPv4` / 起播 `469ms` / 速度 `1404 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `2.97 Mbps` / `IPv4` / 起播 `474ms` / 速度 `1487 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `4.25 Mbps` / `IPv4` / 起播 `254ms` / 速度 `21953 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.45 Mbps` / `IPv4` / 起播 `66ms` / 速度 `29074 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `3.34 Mbps` / `IPv4` / 起播 `177ms` / 速度 `37548 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `4.00 Mbps` / `IPv4` / 起播 `263ms` / 速度 `5123 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `2.37 Mbps` / `IPv4` / 起播 `190ms` / 速度 `17989 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.24 Mbps` / `IPv4` / 起播 `327ms` / 速度 `4005 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.34 Mbps` / `IPv4` / 起播 `278ms` / 速度 `26247 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.46 Mbps` / `IPv4` / 起播 `289ms` / 速度 `4618 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.68 Mbps` / `IPv4` / 起播 `1178ms` / 速度 `2151 KB/s` (`iptv-org-index`)
- **Reuters** — `1920x1080` / `3.98 Mbps` / `IPv4` / 起播 `141ms` / 速度 `8717 KB/s` (`Free-TV-IPTV`)
- **Sky News Weather** — `1280x720` / `2.94 Mbps` / `IPv4` / 起播 `1187ms` / 速度 `517 KB/s` (`Free-TV-IPTV`)

### 日本频道 (5)
- **Animax Asia India** — `1920x1080` / `4.80 Mbps` / `IPv4` / 起播 `217ms` / 速度 `4239 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.75 Mbps` / `IPv4` / 起播 `897ms` / 速度 `6823 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.42 Mbps` / `IPv4` / 起播 `551ms` / 速度 `1746 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `3.82 Mbps` / `IPv4` / 起播 `2249ms` / 速度 `494 KB/s` (`iptv-org-index`)
- **Weathernews** — `1280x720` / `1.75 Mbps` / `IPv4` / 起播 `1196ms` / 速度 `973 KB/s` (`iptv-org-jp`)

### 韩国频道 (21)
- **ABN** — `1280x720` / `1.22 Mbps` / `IPv4` / 起播 `2063ms` / 速度 `1349 KB/s` (`iptv-org-kr`)
- **Arirang TV** — `1920x1080` / `3.74 Mbps` / `IPv4` / 起播 `1270ms` / 速度 `755 KB/s` (`suxuang-ipv6`)
- **Arirang TV Korea** — `1920x1080` / `3.15 Mbps` / `IPv4` / 起播 `1190ms` / 速度 `686 KB/s` (`iptv-org-kr`)
- **Arirang TV UN** — `1920x1080` / `2.84 Mbps` / `IPv4` / 起播 `1393ms` / 速度 `823 KB/s` (`iptv-org-index`)
- **Arirang World** — `1280x720` / `1.89 Mbps` / `IPv4` / 起播 `1233ms` / 速度 `691 KB/s` (`Free-TV-IPTV`)
- **EBS Cinema** — `1280x720` / `1.49 Mbps` / `IPv4` / 起播 `1041ms` / 速度 `2132 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.74 Mbps` / `IPv4` / 起播 `924ms` / 速度 `2175 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `9.52 Mbps` / `IPv4` / 起播 `2006ms` / 速度 `943 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `10.00 Mbps` / `IPv4` / 起播 `1964ms` / 速度 `1051 KB/s` (`iptv-org-index`)
- **Gugbang TV** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `1747ms` / 速度 `435 KB/s` (`iptv-org-kr`)
- **KBS TV** — `1280x720` / `3.84 Mbps` / `IPv4` / 起播 `1731ms` / 速度 `777 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `4.07 Mbps` / `IPv4` / 起播 `1190ms` / 速度 `381 KB/s` (`iptv-org-kr`)
- **KTV (South Korea)** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `3177ms` / 速度 `859 KB/s` (`iptv-org-kr`)
- **NBS** — `1280x720` / `2.25 Mbps` / `IPv4` / 起播 `2719ms` / 速度 `344 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.10 Mbps` / `IPv4` / 起播 `1299ms` / 速度 `694 KB/s` (`iptv-org-kr`)
- **OUN** — `1920x1080` / `2.21 Mbps` / `IPv4` / 起播 `3227ms` / 速度 `941 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.61 Mbps` / `IPv4` / 起播 `498ms` / 速度 `998 KB/s` (`iptv-org-kr`)
- **TBS TV** — `1920x1080` / `5.24 Mbps` / `IPv4` / 起播 `3232ms` / 速度 `1382 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `4.11 Mbps` / `IPv4` / 起播 `1909ms` / 速度 `714 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `1.82 Mbps` / `IPv4` / 起播 `1896ms` / 速度 `741 KB/s` (`iptv-org-kr`)
- **WBC TV** — `1920x1080` / `2.75 Mbps` / `IPv4` / 起播 `3228ms` / 速度 `797 KB/s` (`iptv-org-kr`)
