# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-28 16:01:52`
- **耗时**: `121.0s`
- **真播 + 清晰度通过率**: `493 / 1335` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 央视频道 | 25 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV5、CCTV5+、CCTV6、CCTV7 等 (25 个) |
| 全国卫视 | 36 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (36 个) |
| 河北地方 | 4 | 河北4K、河北农民、邯郸新闻、邯郸公共频道 |
| 港台频道 | 12 | TVB翡翠台、TVB明珠台、TVB无线新闻、ViuTV、凤凰资讯、港台电视31、港台电视32、TVBS亚洲 等 (12 个) |
| HBO频道 | 11 | HBO Asia、HBO Family Latin America、HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO (Czech Republic) 等 (11 个) |
| BBC频道 | 18 | BBC America、BBC Drama、BBC Drama US、BBC Earth Czechia、BBC Earth Hungary、BBC Earth US、BBC First Turkiye、BBC Food 等 (18 个) |
| 欧美新闻财经 | 57 | ABC News (Australia)、ABC News Live、ABC News Live 1、Al Jazeera、Al Jazeera 2、Al Jazeera English、Antena 3 CNN、Bloomberg Asia 等 (57 个) |
| 日本频道 | 7 | Animax Asia India、NHK General TV、NHK World Premium、NHK World-Japan、TV-U Yamagata、Weathernews、YTS Yamagata TV |
| 韩国频道 | 17 | ABN、Arirang TV、Arirang TV Korea、Arirang TV UN、EBS Cinema、EBS Musika、EbS、EbS+ 等 (17 个) |

## 淘汰原因统计

- `URLError`: 317 条
- `HTTP 404`: 99 条
- `HTTP 403`: 68 条
- `TimeoutError`: 66 条
- `SD N`: 62 条
- `slow speed N`: 55 条
- `slow startup N`: 55 条
- `low bitrate N`: 26 条
- `HTML page`: 22 条
- `VOD/loop playlist`: 9 条
- `stale stream (2026-12-28)`: 8 条
- `invalid m3u8`: 8 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 国内高清(best-fan) | 49 |
| 备用源 · 移动IPv6 | 1 |
| 备用源 · 国内公网(vbskycn) | 6 |
| 备用源 · 国内公网(Guovin) | 50 |
| 备用源 · 海外(iptv-org) | 7 |

## 详细频道与实测分辨率/码率/速度

### 央视频道 (25)
- **CCTV1** — `1920x1080` / `3.63 Mbps` / `IPv4` / 起播 `225ms` / 速度 `2345 KB/s` (`best-fan-all`)
- **CCTV2** — `1920x1080` / `3.12 Mbps` / `IPv4` / 起播 `369ms` / 速度 `1874 KB/s` (`Guovin-iptv-api`)
- **CCTV3** — `1920x1080` / `9.08 Mbps` / `IPv4` / 起播 `1163ms` / 速度 `494 KB/s` (`best-fan-all`)
- **CCTV4** — `1920x1080` / `3.68 Mbps` / `IPv4` / 起播 `379ms` / 速度 `1941 KB/s` (`Guovin-iptv-api`)
- **CCTV5** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `283ms` / 速度 `2013 KB/s` (`best-fan-all`)
- **CCTV5+** — `1920x1080` / `3.38 Mbps` / `IPv4` / 起播 `373ms` / 速度 `1835 KB/s` (`best-fan-all`)
- **CCTV6** — `1920x1080` / `3.13 Mbps` / `IPv4` / 起播 `375ms` / 速度 `1852 KB/s` (`Guovin-iptv-api`)
- **CCTV7** — `1920x1080` / `10.12 Mbps` / `IPv4` / 起播 `1148ms` / 速度 `512 KB/s` (`best-fan-all`)
- **CCTV8** — `1920x1080` / `8.84 Mbps` / `IPv4` / 起播 `1170ms` / 速度 `500 KB/s` (`best-fan-all`)
- **CCTV9** — `1920x1080` / `3.51 Mbps` / `IPv4` / 起播 `474ms` / 速度 `1870 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `376ms` / 速度 `2103 KB/s` (`Guovin-iptv-api`)
- **CCTV11** — `1920x1080` / `7.96 Mbps` / `IPv4` / 起播 `1201ms` / 速度 `502 KB/s` (`best-fan-all`)
- **CCTV12** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `292ms` / 速度 `1918 KB/s` (`Guovin-iptv-api`)
- **CCTV13** — `1920x1080` / `3.12 Mbps` / `IPv4` / 起播 `484ms` / 速度 `1834 KB/s` (`Guovin-iptv-api`)
- **CCTV14** — `1920x1080` / `3.18 Mbps` / `IPv4` / 起播 `366ms` / 速度 `1912 KB/s` (`best-fan-all`)
- **CCTV15** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `372ms` / 速度 `1855 KB/s` (`best-fan-all`)
- **CCTV16** — `1920x1080` / `3.27 Mbps` / `IPv4` / 起播 `297ms` / 速度 `1842 KB/s` (`Guovin-iptv-api`)
- **CCTV17** — `1920x1080` / `3.30 Mbps` / `IPv4` / 起播 `285ms` / 速度 `1887 KB/s` (`best-fan-all`)
- **CGTN** — `1920x1080` / `5.37 Mbps` / `IPv4` / 起播 `938ms` / 速度 `23541 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `4.27 Mbps` / `IPv4` / 起播 `501ms` / 速度 `2439 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `5.76 Mbps` / `IPv4` / 起播 `742ms` / 速度 `6920 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `4.23 Mbps` / `IPv4` / 起播 `645ms` / 速度 `3470 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `4.45 Mbps` / `IPv4` / 起播 `551ms` / 速度 `5457 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `4.21 Mbps` / `IPv4` / 起播 `552ms` / 速度 `2406 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `4.30 Mbps` / `IPv4` / 起播 `1503ms` / 速度 `3384 KB/s` (`iptv-org-index`)

### 全国卫视 (36)
- **北京卫视** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `222ms` / 速度 `2446 KB/s` (`Guovin-iptv-api`)
- **湖南卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1095ms` / 速度 `522 KB/s` (`best-fan-all`)
- **浙江卫视** — `1920x1080` / `3.68 Mbps` / `IPv4` / 起播 `290ms` / 速度 `1854 KB/s` (`Guovin-iptv-api`)
- **江苏卫视** — `1920x1080` / `3.34 Mbps` / `IPv4` / 起播 `228ms` / 速度 `2385 KB/s` (`best-fan-all`)
- **东方卫视** — `1920x1080` / `8.60 Mbps` / `IPv4` / 起播 `1159ms` / 速度 `488 KB/s` (`best-fan-all`)
- **深圳卫视** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `296ms` / 速度 `1912 KB/s` (`best-fan-all`)
- **广东卫视** — `1920x1080` / `8.80 Mbps` / `IPv4` / 起播 `1074ms` / 速度 `548 KB/s` (`best-fan-all`)
- **山东卫视** — `1920x1080` / `8.59 Mbps` / `IPv4` / 起播 `1122ms` / 速度 `539 KB/s` (`best-fan-all`)
- **河北卫视** — `3840x2160` / `7.43 Mbps` / `IPv4` / 起播 `2311ms` / 速度 `563 KB/s` (`Guovin-iptv-api`)
- **天津卫视** — `1920x1080` / `10.40 Mbps` / `IPv4` / 起播 `1173ms` / 速度 `495 KB/s` (`best-fan-all`)
- **安徽卫视** — `1920x1080` / `3.97 Mbps` / `IPv4` / 起播 `375ms` / 速度 `1869 KB/s` (`Guovin-iptv-api`)
- **湖北卫视** — `1920x1080` / `3.72 Mbps` / `IPv4` / 起播 `378ms` / 速度 `1842 KB/s` (`Guovin-iptv-api`)
- **黑龙江卫视** — `1920x1080` / `3.49 Mbps` / `IPv4` / 起播 `292ms` / 速度 `1894 KB/s` (`Guovin-iptv-api`)
- **辽宁卫视** — `1920x1080` / `3.72 Mbps` / `IPv4` / 起播 `295ms` / 速度 `1865 KB/s` (`Guovin-iptv-api`)
- **四川卫视** — `1920x1080` / `8.72 Mbps` / `IPv4` / 起播 `1023ms` / 速度 `560 KB/s` (`best-fan-all`)
- **河南卫视** — `1920x1080` / `3.55 Mbps` / `IPv4` / 起播 `311ms` / 速度 `2335 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — `1920x1080` / `3.67 Mbps` / `IPv4` / 起播 `292ms` / 速度 `1873 KB/s` (`Guovin-iptv-api`)
- **重庆卫视** — `1920x1080` / `3.48 Mbps` / `IPv4` / 起播 `362ms` / 速度 `1954 KB/s` (`best-fan-all`)
- **东南卫视** — `1920x1080` / `3.86 Mbps` / `IPv4` / 起播 `286ms` / 速度 `1979 KB/s` (`Guovin-iptv-api`)
- **云南卫视** — `1920x1080` / `3.26 Mbps` / `IPv4` / 起播 `303ms` / 速度 `2456 KB/s` (`best-fan-all`)
- **贵州卫视** — `1920x1080` / `10.25 Mbps` / `IPv4` / 起播 `1211ms` / 速度 `370 KB/s` (`best-fan-all`)
- **广西卫视** — `1920x1080` / `3.59 Mbps` / `IPv4` / 起播 `317ms` / 速度 `2351 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `2.93 Mbps` / `IPv4` / 起播 `306ms` / 速度 `2316 KB/s` (`best-fan-all`)
- **陕西卫视** — `1920x1080` / `3.69 Mbps` / `IPv4` / 起播 `294ms` / 速度 `1848 KB/s` (`best-fan-all`)
- **吉林卫视** — `1920x1080` / `3.40 Mbps` / `IPv4` / 起播 `308ms` / 速度 `2381 KB/s` (`best-fan-all`)
- **内蒙古卫视** — `1920x1080` / `3.76 Mbps` / `IPv4` / 起播 `376ms` / 速度 `1977 KB/s` (`best-fan-all`)
- **宁夏卫视** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `312ms` / 速度 `2352 KB/s` (`Guovin-iptv-api`)
- **青海卫视** — `1920x1080` / `3.47 Mbps` / `IPv4` / 起播 `290ms` / 速度 `1904 KB/s` (`best-fan-all`)
- **甘肃卫视** — `1920x1080` / `3.32 Mbps` / `IPv4` / 起播 `293ms` / 速度 `1865 KB/s` (`best-fan-all`)
- **新疆卫视** — `1920x1080` / `3.66 Mbps` / `IPv4` / 起播 `294ms` / 速度 `1857 KB/s` (`Guovin-iptv-api`)
- **西藏卫视** — `1920x1080` / `2.86 Mbps` / `IPv4` / 起播 `307ms` / 速度 `2392 KB/s` (`best-fan-all`)
- **海南卫视** — `1920x1080` / `4.36 Mbps` / `IPv4` / 起播 `3561ms` / 速度 `451 KB/s` (`best-fan-all`)
- **兵团卫视** — `1920x1080` / `3.57 Mbps` / `IPv4` / 起播 `296ms` / 速度 `1821 KB/s` (`best-fan-all`)
- **海峡卫视** — `1920x1080` / `4.69 Mbps` / `IPv4` / 起播 `1379ms` / 速度 `2442 KB/s` (`Guovin-iptv-api`)
- **大湾区卫视** — `1920x1080` / `4.06 Mbps` / `IPv4` / 起播 `297ms` / 速度 `1878 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `381ms` / 速度 `1832 KB/s` (`best-fan-all`)

### 河北地方 (4)
- **河北4K** — `3840x2160` / `7.61 Mbps` / `IPv4` / 起播 `1987ms` / 速度 `639 KB/s` (`Kimentanm-aptv`)
- **河北农民** — `1280x720` / `2.35 Mbps` / `IPv4` / 起播 `2123ms` / 速度 `618 KB/s` (`vbskycn-ipv4`)
- **邯郸新闻** — `1920x1080` / `1.54 Mbps` / `IPv4` / 起播 `1728ms` / 速度 `604 KB/s` (`vbskycn-ipv4`)
- **邯郸公共频道** — `1920x1080` / `0.97 Mbps` / `IPv4` / 起播 `2065ms` / 速度 `562 KB/s` (`vbskycn-ipv4`)

### 港台频道 (12)
- **TVB翡翠台** — `3840x2160` / `15.56 Mbps` / `IPv4` / 起播 `296ms` / 速度 `4415 KB/s` (`Guovin-iptv-api`)
- **TVB明珠台** — `1920x1080` / `4.83 Mbps` / `IPv4` / 起播 `1226ms` / 速度 `5718 KB/s` (`suxuang-ipv6`)
- **TVB无线新闻** — `1920x1080` / `3.60 Mbps` / `IPv4` / 起播 `203ms` / 速度 `4329 KB/s` (`Guovin-iptv-api`)
- **ViuTV** — `1920x1080` / `4.47 Mbps` / `IPv4` / 起播 `1474ms` / 速度 `3709 KB/s` (`Guovin-iptv-api`)
- **凤凰资讯** — `1920x1080` / `3.70 Mbps` / `IPv4` / 起播 `264ms` / 速度 `5457 KB/s` (`Guovin-iptv-api`)
- **港台电视31** — `1920x1080` / `5.35 Mbps` / `IPv4` / 起播 `367ms` / 速度 `5206 KB/s` (`suxuang-ipv6`)
- **港台电视32** — `1920x1080` / `4.97 Mbps` / `IPv4` / 起播 `372ms` / 速度 `4905 KB/s` (`suxuang-ipv6`)
- **TVBS亚洲** — `1920x1080` / `2.77 Mbps` / `IPv4` / 起播 `63ms` / 速度 `4910 KB/s` (`Guovin-iptv-api`)
- **东森超视** — `1920x1080` / `1.17 Mbps` / `IPv4` / 起播 `219ms` / 速度 `2080 KB/s` (`Guovin-iptv-api`)
- **民视新闻台** — `1920x1080` / `1.16 Mbps` / `IPv4` / 起播 `57ms` / 速度 `5422 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `2.39 Mbps` / `IPv4` / 起播 `1272ms` / 速度 `420 KB/s` (`suxuang-ipv6`)
- **无线星河** — `1920x1080` / `3.94 Mbps` / `IPv4` / 起播 `205ms` / 速度 `4562 KB/s` (`Guovin-iptv-api`)

### HBO频道 (11)
- **HBO Asia** — `720P` / `IPv4` / 起播 `677ms` / 速度 `249 KB/s` (`iptv-org-index`)
- **HBO Family Latin America** — `1920x1080` / `2.75 Mbps` / `IPv4` / 起播 `528ms` / 速度 `1172 KB/s` (`iptv-org-index`)
- **HBO 2 (Czech Republic)** — `1920x1080` / `3.15 Mbps` / `IPv4` / 起播 `745ms` / 速度 `596 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `5.15 Mbps` / `IPv4` / 起播 `945ms` / 速度 `784 KB/s` (`iptv-org-index`)
- **HBO 2 Latin America HD** — `1920x1080` / `2.59 Mbps` / `IPv4` / 起播 `549ms` / 速度 `871 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — `1920x1080` / `3.22 Mbps` / `IPv4` / 起播 `747ms` / 速度 `593 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `5.12 Mbps` / `IPv4` / 起播 `944ms` / 速度 `820 KB/s` (`iptv-org-index`)
- **HBO (Czech Republic)** — `1920x1080` / `3.31 Mbps` / `IPv4` / 起播 `749ms` / 速度 `782 KB/s` (`iptv-org-index`)
- **HBO Latin America SD** — `1280x720` / `3.73 Mbps` / `IPv4` / 起播 `2275ms` / 速度 `2337 KB/s` (`iptv-org-index`)
- **HBO Pop Latin America** — `1920x1080` / `1.84 Mbps` / `IPv4` / 起播 `448ms` / 速度 `1810 KB/s` (`iptv-org-index`)
- **HBO+ Latin America** — `1920x1080` / `2.09 Mbps` / `IPv4` / 起播 `447ms` / 速度 `1836 KB/s` (`iptv-org-index`)

### BBC频道 (18)
- **BBC America** — `1920x1080` / `3.61 Mbps` / `IPv4` / 起播 `451ms` / 速度 `1730 KB/s` (`iptv-org-index`)
- **BBC Drama** — `1920x1080` / `4.32 Mbps` / `IPv4` / 起播 `599ms` / 速度 `1985 KB/s` (`iptv-org-index`)
- **BBC Drama US** — `1920x1080` / `4.48 Mbps` / `IPv4` / 起播 `219ms` / 速度 `21771 KB/s` (`iptv-org-index`)
- **BBC Earth Czechia** — `1920x1080` / `3.27 Mbps` / `IPv4` / 起播 `723ms` / 速度 `801 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — `1920x1080` / `3.75 Mbps` / `IPv4` / 起播 `725ms` / 速度 `787 KB/s` (`iptv-org-index`)
- **BBC Earth US** — `1920x1080` / `4.28 Mbps` / `IPv4` / 起播 `384ms` / 速度 `2293 KB/s` (`iptv-org-index`)
- **BBC First Turkiye** — `1920x1080` / `3.19 Mbps` / `IPv4` / 起播 `729ms` / 速度 `734 KB/s` (`iptv-org-index`)
- **BBC Food** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `302ms` / 速度 `6359 KB/s` (`iptv-org-index`)
- **BBC Four** — `1920x1080` / `1.92 Mbps` / `IPv4` / 起播 `950ms` / 速度 `887 KB/s` (`iptv-org-index`)
- **BBC Home & Garden** — `1920x1080` / `4.31 Mbps` / `IPv4` / 起播 `206ms` / 速度 `10235 KB/s` (`iptv-org-index`)
- **BBC News Europe** — `1920x1080` / `3.23 Mbps` / `IPv4` / 起播 `1278ms` / 速度 `799 KB/s` (`iptv-org-index`)
- **BBC News North America** — `1280x720` / `5.19 Mbps` / `IPv4` / 起播 `457ms` / 速度 `1851 KB/s` (`iptv-org-index`)
- **BBC News UK** — `1280x720` / `5.43 Mbps` / `IPv4` / 起播 `1889ms` / 速度 `791 KB/s` (`iptv-org-index`)
- **BBC One** — `1280x720` / `5.10 Mbps` / `IPv4` / 起播 `2206ms` / 速度 `787 KB/s` (`iptv-org-index`)
- **BBC Three** — `1920x1080` / `3.86 Mbps` / `IPv4` / 起播 `964ms` / 速度 `877 KB/s` (`iptv-org-index`)
- **BBC Travel** — `720P` / `2.15 Mbps` / `IPv4` / 起播 `426ms` / 速度 `2891 KB/s` (`iptv-org-index`)
- **BBC Two** — `1920x1080` / `3.82 Mbps` / `IPv4` / 起播 `961ms` / 速度 `888 KB/s` (`iptv-org-index`)
- **CBBC** — `720P` / `IPv4` / 起播 `430ms` / 速度 `347 KB/s` (`iptv-org-index`)

### 欧美新闻财经 (57)
- **ABC News (Australia)** — `1280x720` / `2.41 Mbps` / `IPv4` / 起播 `611ms` / 速度 `5269 KB/s` (`iptv-org-index`)
- **ABC News Live** — `720P` / `2.41 Mbps` / `IPv4` / 起播 `572ms` / 速度 `1277 KB/s` (`iptv-org-index`)
- **ABC News Live 1** — `1920x1080` / `5.08 Mbps` / `IPv4` / 起播 `410ms` / 速度 `5110 KB/s` (`iptv-org-index`)
- **Al Jazeera** — `1920x1080` / `6.19 Mbps` / `IPv4` / 起播 `155ms` / 速度 `5249 KB/s` (`iptv-org-index`)
- **Al Jazeera 2** — `1920x1080` / `6.33 Mbps` / `IPv4` / 起播 `524ms` / 速度 `4048 KB/s` (`iptv-org-index`)
- **Al Jazeera English** — `1920x1080` / `4.79 Mbps` / `IPv4` / 起播 `465ms` / 速度 `4114 KB/s` (`iptv-org-index`)
- **Antena 3 CNN** — `1920x1080` / `4.41 Mbps` / `IPv4` / 起播 `1375ms` / 速度 `436 KB/s` (`iptv-org-index`)
- **Bloomberg Asia** — `1280x720` / `1.37 Mbps` / `IPv4` / 起播 `468ms` / 速度 `5590 KB/s` (`iptv-org-index`)
- **Bloomberg HT** — `1280x720` / `0.85 Mbps` / `IPv4` / 起播 `2845ms` / 速度 `840 KB/s` (`iptv-org-index`)
- **Bloomberg Originals** — `1920x1080` / `3.53 Mbps` / `IPv4` / 起播 `523ms` / 速度 `4994 KB/s` (`iptv-org-index`)
- **Bloomberg Originals SD** — `1920x1080` / `5.45 Mbps` / `IPv4` / 起播 `945ms` / 速度 `1960 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1920x1080` / `5.08 Mbps` / `IPv4` / 起播 `478ms` / 速度 `1876 KB/s` (`iptv-org-index`)
- **Bloomberg TV +** — `3840x2160` / `10.20 Mbps` / `IPv4` / 起播 `825ms` / 速度 `1903 KB/s` (`iptv-org-index`)
- **Bloomberg TV Australia (270p)** — `1280x720` / `0.84 Mbps` / `IPv4` / 起播 `1370ms` / 速度 `764 KB/s` (`iptv-org-index`)
- **Bloomberg TV Europe** — `1280x720` / `1.76 Mbps` / `IPv4` / 起播 `540ms` / 速度 `5510 KB/s` (`iptv-org-index`)
- **CBS News 24/7** — `720P` / `2.44 Mbps` / `IPv4` / 起播 `313ms` / 速度 `26290 KB/s` (`iptv-org-index`)
- **CNA** — `1920x1080` / `4.71 Mbps` / `IPv4` / 起播 `41ms` / 速度 `25389 KB/s` (`suxuang-ipv6`)
- **CNA (Albania)** — `1920x1080` / `2.78 Mbps` / `IPv4` / 起播 `1537ms` / 速度 `1088 KB/s` (`iptv-org-index`)
- **CNBC Europe** — `1280x720` / `4.62 Mbps` / `IPv4` / 起播 `2126ms` / 速度 `831 KB/s` (`iptv-org-index`)
- **CNBC UK** — `1920x1080` / `4.60 Mbps` / `IPv4` / 起播 `266ms` / 速度 `27624 KB/s` (`iptv-org-index`)
- **CNBC-e** — `1920x1080` / `1.79 Mbps` / `IPv4` / 起播 `3212ms` / 速度 `702 KB/s` (`iptv-org-index`)
- **CNN** — `1920x1080` / `0.81 Mbps` / `IPv4` / 起播 `1126ms` / 速度 `439 KB/s` (`iptv-org-index`)
- **CNN Headlines** — `1920x1080` / `4.23 Mbps` / `IPv4` / 起播 `423ms` / 速度 `3706 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `5.74 Mbps` / `IPv4` / 起播 `969ms` / 速度 `6128 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `4.35 Mbps` / `IPv4` / 起播 `1244ms` / 速度 `1747 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `4.06 Mbps` / `IPv4` / 起播 `330ms` / 速度 `5119 KB/s` (`iptv-org-index`)
- **Class CNBC** — `1920x1080` / `8.13 Mbps` / `IPv4` / 起播 `1660ms` / 速度 `6946 KB/s` (`iptv-org-index`)
- **DW English** — `1920x1080` / `4.63 Mbps` / `IPv4` / 起播 `592ms` / 速度 `2093 KB/s` (`iptv-org-index`)
- **Discovery Channel (United Kingdom)** — `1280x720` / `2.81 Mbps` / `IPv4` / 起播 `946ms` / 速度 `890 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `1.19 Mbps` / `IPv4` / 起播 `448ms` / 速度 `1878 KB/s` (`iptv-org-index`)
- **Discovery Science (United States)** — `1920x1080` / `7.23 Mbps` / `IPv4` / 起播 `451ms` / 速度 `1791 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1280x720` / `2.00 Mbps` / `IPv4` / 起播 `1693ms` / 速度 `483 KB/s` (`iptv-org-index`)
- **Euronews** — `1280x720` / `3.46 Mbps` / `IPv4` / 起播 `1971ms` / 速度 `742 KB/s` (`iptv-org-index`)
- **Euronews English** — `1920x1080` / `4.11 Mbps` / `IPv4` / 起播 `1453ms` / 速度 `809 KB/s` (`iptv-org-index`)
- **Fox News International** — `1920x1080` / `3.74 Mbps` / `IPv4` / 起播 `563ms` / 速度 `1274 KB/s` (`iptv-org-index`)
- **Fox Soul** — `1920x1080` / `4.05 Mbps` / `IPv4` / 起播 `568ms` / 速度 `3060 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `1.77 Mbps` / `IPv4` / 起播 `988ms` / 速度 `704 KB/s` (`iptv-org-index`)
- **Fox Sports 2** — `1920x1080` / `4.50 Mbps` / `IPv4` / 起播 `438ms` / 速度 `1932 KB/s` (`iptv-org-index`)
- **Fox Weather** — `1920x1080` / `5.08 Mbps` / `IPv4` / 起播 `528ms` / 速度 `3348 KB/s` (`iptv-org-index`)
- **Fox Weather KTVU** — `1920x1080` / `5.26 Mbps` / `IPv4` / 起播 `310ms` / 速度 `2043 KB/s` (`iptv-org-index`)
- **Fox Weather WFLD** — `1920x1080` / `5.23 Mbps` / `IPv4` / 起播 `486ms` / 速度 `6632 KB/s` (`iptv-org-index`)
- **Fox Weather WOFL** — `1920x1080` / `5.04 Mbps` / `IPv4` / 起播 `316ms` / 速度 `2235 KB/s` (`iptv-org-index`)
- **Investigation Discovery (India)** — `1920x1080` / `1.18 Mbps` / `IPv4` / 起播 `2464ms` / 速度 `321 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `4.68 Mbps` / `IPv4` / 起播 `418ms` / 速度 `5496 KB/s` (`iptv-org-index`)
- **NBC News NOW** — `1920x1080` / `4.63 Mbps` / `IPv4` / 起播 `421ms` / 速度 `4399 KB/s` (`iptv-org-index`)
- **National Geographic (United States)** — `1280x720` / `0.99 Mbps` / `IPv4` / 起播 `1126ms` / 速度 `451 KB/s` (`iptv-org-index`)
- **National Geographic Wild (United States)** — `1280x720` / `3.36 Mbps` / `IPv4` / 起播 `446ms` / 速度 `1004 KB/s` (`iptv-org-index`)
- **PBS** — `1920x1080` / `1.51 Mbps` / `IPv4` / 起播 `283ms` / 速度 `28025 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — `1920x1080` / `4.48 Mbps` / `IPv4` / 起播 `353ms` / 速度 `9184 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `3.53 Mbps` / `IPv4` / 起播 `254ms` / 速度 `6754 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — `1280x720` / `0.92 Mbps` / `IPv4` / 起播 `393ms` / 速度 `6934 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — `1280x720` / `3.87 Mbps` / `IPv4` / 起播 `229ms` / 速度 `7154 KB/s` (`iptv-org-index`)
- **PBS Nature** — `1920x1080` / `4.29 Mbps` / `IPv4` / 起播 `381ms` / 速度 `2531 KB/s` (`iptv-org-index`)
- **PBS Retro** — `1920x1080` / `4.42 Mbps` / `IPv4` / 起播 `368ms` / 速度 `19010 KB/s` (`iptv-org-index`)
- **PBS Travel** — `1920x1080` / `4.46 Mbps` / `IPv4` / 起播 `445ms` / 速度 `3202 KB/s` (`iptv-org-index`)
- **PBS WJXT** — `1280x720` / `4.79 Mbps` / `IPv4` / 起播 `1305ms` / 速度 `2454 KB/s` (`iptv-org-index`)
- **Reuters TV** — `1920x1080` / `4.24 Mbps` / `IPv4` / 起播 `235ms` / 速度 `2966 KB/s` (`iptv-org-index`)

### 日本频道 (7)
- **Animax Asia India** — `1920x1080` / `4.07 Mbps` / `IPv4` / 起播 `368ms` / 速度 `1901 KB/s` (`iptv-org-index`)
- **NHK General TV** — `1440x1080` / `16.12 Mbps` / `IPv4` / 起播 `919ms` / 速度 `2119 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — `1280x720` / `1.28 Mbps` / `IPv4` / 起播 `832ms` / 速度 `5133 KB/s` (`iptv-org-index`)
- **NHK World-Japan** — `1920x1080` / `3.46 Mbps` / `IPv4` / 起播 `2441ms` / 速度 `461 KB/s` (`iptv-org-index`)
- **TV-U Yamagata** — `1440x1080` / `16.20 Mbps` / `IPv4` / 起播 `1020ms` / 速度 `5155 KB/s` (`iptv-org-jp`)
- **Weathernews** — `1280x720` / `1.58 Mbps` / `IPv4` / 起播 `619ms` / 速度 `4740 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — `1440x1080` / `16.33 Mbps` / `IPv4` / 起播 `541ms` / 速度 `1872 KB/s` (`iptv-org-jp`)

### 韩国频道 (17)
- **ABN** — `1280x720` / `1.21 Mbps` / `IPv4` / 起播 `2200ms` / 速度 `858 KB/s` (`iptv-org-kr`)
- **Arirang TV** — `1920x1080` / `4.16 Mbps` / `IPv4` / 起播 `469ms` / 速度 `2693 KB/s` (`suxuang-ipv6`)
- **Arirang TV Korea** — `1920x1080` / `4.15 Mbps` / `IPv4` / 起播 `2067ms` / 速度 `669 KB/s` (`iptv-org-kr`)
- **Arirang TV UN** — `1920x1080` / `3.11 Mbps` / `IPv4` / 起播 `2015ms` / 速度 `820 KB/s` (`iptv-org-index`)
- **EBS Cinema** — `1280x720` / `1.42 Mbps` / `IPv4` / 起播 `671ms` / 速度 `2918 KB/s` (`iptv-org-index`)
- **EBS Musika** — `1920x1080` / `2.97 Mbps` / `IPv4` / 起播 `700ms` / 速度 `2918 KB/s` (`iptv-org-index`)
- **EbS** — `1920x1080` / `9.34 Mbps` / `IPv4` / 起播 `1707ms` / 速度 `1367 KB/s` (`iptv-org-index`)
- **EbS+** — `1920x1080` / `10.00 Mbps` / `IPv4` / 起播 `1684ms` / 速度 `2371 KB/s` (`iptv-org-index`)
- **KBS TV** — `1280x720` / `2.97 Mbps` / `IPv4` / 起播 `1608ms` / 速度 `1290 KB/s` (`iptv-org-index`)
- **KCTV** — `1280x720` / `4.23 Mbps` / `IPv4` / 起播 `1270ms` / 速度 `497 KB/s` (`iptv-org-kr`)
- **KTV (South Korea)** — `1920x1080` / `4.33 Mbps` / `IPv4` / 起播 `3764ms` / 速度 `816 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `2.10 Mbps` / `IPv4` / 起播 `1457ms` / 速度 `656 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `2.67 Mbps` / `IPv4` / 起播 `508ms` / 速度 `2051 KB/s` (`iptv-org-kr`)
- **TBS TV** — `1920x1080` / `6.21 Mbps` / `IPv4` / 起播 `3511ms` / 速度 `861 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `4.46 Mbps` / `IPv4` / 起播 `2545ms` / 速度 `680 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `2.81 Mbps` / `IPv4` / 起播 `2258ms` / 速度 `717 KB/s` (`iptv-org-kr`)
- **WBC TV** — `1920x1080` / `2.75 Mbps` / `IPv4` / 起播 `3418ms` / 速度 `815 KB/s` (`iptv-org-kr`)
