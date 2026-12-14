# IPTV 像素级分辨率测速报告 (v3)

- **更新时间**: `2026-12-14 12:28:21`
- **耗时**: `100.0s`
- **真播 + 清晰度通过率**: `337 / 1530` 条（已剔除死切片、DRM、慢台及 `<720P` 低清流）
- **主订阅去重**: `output/iptv.m3u` 全局严格 **0 重复**（每频道仅保留最高分辨率最快 1 条）

## 主订阅分辨率分组 (`output/iptv.m3u`)

| 分组 | 频道数 | 代表频道 |
| :--- | :---: | :--- |
| 4K 超清 | 7 | CCTV4K、江苏卫视4K、苏州4K、湖南卫视、河北卫视、西藏卫视、TVB翡翠台 |
| 1080P · 央视频道 | 31 | CCTV8K、CCTV3、CCTV4、CCTV5、CCTV5+、CCTV7、CCTV8、CCTV9 等 (31 个) |
| 1080P · 全国卫视 | 32 | 东方卫视4K、北京卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (32 个) |
| 1080P · 港台频道 | 20 | TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯、凤凰香港 等 (20 个) |
| 1080P · BBC与HBO | 7 | BBC Drama、BBC News North America、HBO 2 (Poland)、HBO 2 Central Europe HD、HBO 3 (Poland)、HBO 3 Central Europe HD、HBO Central Europe HD |
| 1080P · 欧美新闻财经 | 26 | ABC News Live、Al Jazeera、Bloomberg Originals、Bloomberg TV、Bloomberg TV+、CNA、CNA Originals、CNBC UK 等 (26 个) |
| 1080P · 日韩频道 | 14 | CNNj、Cartoon Network (Japan)、Disney Channel (Japan)、MTV (Japan)、NHK General TV、NHK World-Japan、TV-U Yamagata、Arirang TV 等 (14 个) |
| 720P · 国内与港台 | 7 | CCTV1、CCTV2、CCTV6、TVBS新闻台、三立戏剧、纬来精采、人间卫视 |
| 720P · 海外频道 | 24 | BBC News、CBeebies Asia Vietnam、HBO Asia、ABC News、ABC News (Australia)、Bloomberg、Euronews、FOX Live Now 等 (24 个) |
| 北京地方 · IPv6(家里/移动5G) | 8 | BRTV体育休闲、BRTV新闻、BRTV文艺、BRTV纪实科教、BRTV影视、BRTV财经、BRTV生活、BRTV国际 |

## 淘汰原因统计

- `timeout`: 299 条
- `URLError`: 187 条
- `HTTP 404`: 113 条
- `HTTP 403`: 105 条
- `RemoteDisconnected`: 102 条
- `slow startup N`: 76 条
- `HTML page`: 67 条
- `HTTP 429`: 49 条
- `slow speed N`: 42 条
- `HTTP 500`: 41 条
- `HTTP 503`: 39 条
- `SD N`: 18 条

## 独立备用订阅分组 (`output/iptv_backups.m3u`)

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 移动IPv6 | 4 |
| 备用源 · 国内公网(vbskycn) | 6 |
| 备用源 · 国内公网(suxuang) | 13 |
| 备用源 · 国内公网(Guovin) | 52 |
| 备用源 · 海外官方(Free-TV) | 11 |
| 备用源 · 海外(iptv-org) | 6 |

## 详细频道与实测分辨率/速度

### 4K 超清 (7)
- **CCTV4K** — `4K` / `IPv4` / 起播 `378ms` / 速度 `1024 KB/s` (`vbskycn-ipv4`)
- **江苏卫视4K** — `3840x2160` / `IPv4` / 起播 `1767ms` / 速度 `326 KB/s` (`suxuang-ipv4`)
- **苏州4K** — `3840x2160` / `IPv4` / 起播 `1196ms` / 速度 `797 KB/s` (`vbskycn-ipv4`)
- **湖南卫视** — `3840x2160` / `IPv4` / 起播 `171ms` / 速度 `2681 KB/s` (`vbskycn-ipv4`)
- **河北卫视** — `3840x2160` / `IPv4` / 起播 `528ms` / 速度 `450 KB/s` (`Guovin-iptv-api`)
- **西藏卫视** — `5170x936` / `IPv4` / 起播 `305ms` / 速度 `1178 KB/s` (`Guovin-iptv-api`)
- **TVB翡翠台** — `3840x2160` / `IPv4` / 起播 `1257ms` / 速度 `1637 KB/s` (`suxuang-ipv4`)

### 1080P · 央视频道 (31)
- **CCTV8K** — `1920x1080` / `IPv4` / 起播 `1954ms` / 速度 `533 KB/s` (`iptv-org-index`)
- **CCTV3** — `1920x1080` / `IPv4` / 起播 `1819ms` / 速度 `531 KB/s` (`Guovin-iptv-api`)
- **CCTV4** — `1920x1080` / `IPv4` / 起播 `1815ms` / 速度 `478 KB/s` (`Guovin-iptv-api`)
- **CCTV5** — `1920x1080` / `IPv4` / 起播 `1886ms` / 速度 `541 KB/s` (`Guovin-iptv-api`)
- **CCTV5+** — `1920x1080` / `IPv4` / 起播 `2054ms` / 速度 `2179 KB/s` (`iptv-org-index`)
- **CCTV7** — `1920x1080` / `IPv4` / 起播 `1709ms` / 速度 `519 KB/s` (`Guovin-iptv-api`)
- **CCTV8** — `1920x1080` / `IPv4` / 起播 `2241ms` / 速度 `527 KB/s` (`Guovin-iptv-api`)
- **CCTV9** — `1920x1080` / `IPv4` / 起播 `1698ms` / 速度 `477 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — `1920x1080` / `IPv4` / 起播 `1687ms` / 速度 `523 KB/s` (`Guovin-iptv-api`)
- **CCTV11** — `1920x1080` / `IPv4` / 起播 `1734ms` / 速度 `535 KB/s` (`Guovin-iptv-api`)
- **CCTV12** — `1920x1080` / `IPv4` / 起播 `1742ms` / 速度 `492 KB/s` (`Guovin-iptv-api`)
- **CCTV13** — `1920x1080` / `IPv4` / 起播 `76ms` / 速度 `4210 KB/s` (`vbskycn-ipv4`)
- **CCTV14** — `1920x1080` / `IPv4` / 起播 `1703ms` / 速度 `453 KB/s` (`Free-TV-IPTV`)
- **CCTV15** — `1920x1080` / `IPv4` / 起播 `1716ms` / 速度 `402 KB/s` (`Free-TV-IPTV`)
- **CCTV16** — `1920x1080` / `IPv4` / 起播 `1696ms` / 速度 `513 KB/s` (`Guovin-iptv-api`)
- **CCTV17** — `1920x1080` / `IPv4` / 起播 `1732ms` / 速度 `460 KB/s` (`Free-TV-IPTV`)
- **CCTV世界地理** — `1920x1080` / `IPv4` / 起播 `480ms` / 速度 `303 KB/s` (`suxuang-ipv6`)
- **CCTV央视台球** — `1920x1080` / `IPv4` / 起播 `217ms` / 速度 `931 KB/s` (`suxuang-ipv6`)
- **CCTV央视高网** — `1920x1080` / `IPv4` / 起播 `230ms` / 速度 `374 KB/s` (`suxuang-ipv6`)
- **CCTV怀旧剧场** — `1920x1080` / `IPv4` / 起播 `330ms` / 速度 `388 KB/s` (`suxuang-ipv6`)
- **CCTV第一剧场** — `1920x1080` / `IPv4` / 起播 `321ms` / 速度 `324 KB/s` (`suxuang-ipv6`)
- **CCTV风云剧场** — `1920x1080` / `IPv4` / 起播 `451ms` / 速度 `631 KB/s` (`suxuang-ipv6`)
- **CCTV风云足球** — `1920x1080` / `IPv4` / 起播 `341ms` / 速度 `353 KB/s` (`suxuang-ipv6`)
- **CCTV风云音乐** — `1920x1080` / `IPv4` / 起播 `195ms` / 速度 `887 KB/s` (`suxuang-ipv6`)
- **CGTN** — `1920x1080` / `IPv4` / 起播 `2646ms` / 速度 `2074 KB/s` (`iptv-org-index`)
- **CGTN Arabic** — `1920x1080` / `IPv4` / 起播 `246ms` / 速度 `1114 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — `1920x1080` / `IPv4` / 起播 `1997ms` / 速度 `1936 KB/s` (`iptv-org-index`)
- **CGTN French** — `1920x1080` / `IPv4` / 起播 `484ms` / 速度 `932 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — `1920x1080` / `IPv4` / 起播 `1621ms` / 速度 `1971 KB/s` (`iptv-org-index`)
- **CGTN Russian** — `1920x1080` / `IPv4` / 起播 `1154ms` / 速度 `1051 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — `1920x1080` / `IPv4` / 起播 `401ms` / 速度 `719 KB/s` (`iptv-org-index`)

### 1080P · 全国卫视 (32)
- **东方卫视4K** — `1920x1080` / `IPv4` / 起播 `358ms` / 速度 `802 KB/s` (`suxuang-ipv4`)
- **北京卫视** — `1920x1080` / `IPv4` / 起播 `1710ms` / 速度 `581 KB/s` (`Guovin-iptv-api`)
- **浙江卫视** — `1920x1080` / `IPv4` / 起播 `97ms` / 速度 `4894 KB/s` (`suxuang-ipv6`)
- **江苏卫视** — `1920x1080` / `IPv4` / 起播 `1938ms` / 速度 `490 KB/s` (`Guovin-iptv-api`)
- **东方卫视** — `1920x1080` / `IPv4` / 起播 `182ms` / 速度 `1201 KB/s` (`vbskycn-ipv4`)
- **深圳卫视** — `1920x1080` / `IPv4` / 起播 `1778ms` / 速度 `476 KB/s` (`Guovin-iptv-api`)
- **广东卫视** — `1920x1080` / `IPv4` / 起播 `1896ms` / 速度 `523 KB/s` (`Guovin-iptv-api`)
- **山东卫视** — `1920x1080` / `IPv4` / 起播 `1733ms` / 速度 `549 KB/s` (`Guovin-iptv-api`)
- **安徽卫视** — `1920x1080` / `IPv4` / 起播 `1846ms` / 速度 `467 KB/s` (`Guovin-iptv-api`)
- **湖北卫视** — `1920x1080` / `IPv4` / 起播 `1882ms` / 速度 `523 KB/s` (`Guovin-iptv-api`)
- **黑龙江卫视** — `1920x1080` / `IPv4` / 起播 `1630ms` / 速度 `575 KB/s` (`Guovin-iptv-api`)
- **辽宁卫视** — `1920x1080` / `IPv4` / 起播 `1938ms` / 速度 `508 KB/s` (`Guovin-iptv-api`)
- **四川卫视** — `1920x1080` / `IPv4` / 起播 `1716ms` / 速度 `480 KB/s` (`Guovin-iptv-api`)
- **河南卫视** — `1920x1080` / `IPv4` / 起播 `1739ms` / 速度 `627 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — `1920x1080` / `IPv4` / 起播 `536ms` / 速度 `670 KB/s` (`Guovin-iptv-api`)
- **重庆卫视** — `1920x1080` / `IPv4` / 起播 `1750ms` / 速度 `499 KB/s` (`Guovin-iptv-api`)
- **东南卫视** — `1920x1080` / `IPv4` / 起播 `770ms` / 速度 `667 KB/s` (`vbskycn-ipv4`)
- **云南卫视** — `1920x1080` / `IPv4` / 起播 `1498ms` / 速度 `571 KB/s` (`Guovin-iptv-api`)
- **贵州卫视** — `1920x1080` / `IPv4` / 起播 `1858ms` / 速度 `524 KB/s` (`Guovin-iptv-api`)
- **广西卫视** — `1920x1080` / `IPv4` / 起播 `1734ms` / 速度 `819 KB/s` (`Guovin-iptv-api`)
- **山西卫视** — `1920x1080` / `IPv4` / 起播 `1640ms` / 速度 `558 KB/s` (`Guovin-iptv-api`)
- **陕西卫视** — `1920x1080` / `IPv4` / 起播 `1603ms` / 速度 `573 KB/s` (`Guovin-iptv-api`)
- **吉林卫视** — `1920x1080` / `IPv4` / 起播 `461ms` / 速度 `653 KB/s` (`vbskycn-ipv4`)
- **内蒙古卫视** — `1920x1080` / `IPv4` / 起播 `383ms` / 速度 `1408 KB/s` (`vbskycn-ipv4`)
- **宁夏卫视** — `1920x1080` / `IPv4` / 起播 `1614ms` / 速度 `560 KB/s` (`Guovin-iptv-api`)
- **青海卫视** — `1920x1080` / `IPv4` / 起播 `1811ms` / 速度 `524 KB/s` (`Guovin-iptv-api`)
- **甘肃卫视** — `1920x1080` / `IPv4` / 起播 `1817ms` / 速度 `515 KB/s` (`Guovin-iptv-api`)
- **新疆卫视** — `1920x1080` / `IPv4` / 起播 `1757ms` / 速度 `529 KB/s` (`Guovin-iptv-api`)
- **海峡卫视** — `1920x1080` / `IPv4` / 起播 `791ms` / 速度 `984 KB/s` (`suxuang-ipv4`)
- **大湾区卫视** — `1920x1080` / `IPv4` / 起播 `1716ms` / 速度 `524 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — `1920x1080` / `IPv4` / 起播 `1717ms` / 速度 `536 KB/s` (`Guovin-iptv-api`)
- **延边卫视** — `1920x1080` / `IPv4` / 起播 `381ms` / 速度 `1762 KB/s` (`vbskycn-ipv4`)

### 1080P · 港台频道 (20)
- **TVB明珠台** — `1920x1080` / `IPv4` / 起播 `1530ms` / 速度 `826 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — `1920x1080` / `IPv4` / 起播 `1532ms` / 速度 `1111 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — `1920x1080` / `IPv4` / 起播 `1501ms` / 速度 `1143 KB/s` (`suxuang-ipv4`)
- **ViuTV** — `1920x1080` / `IPv4` / 起播 `1583ms` / 速度 `3541 KB/s` (`suxuang-ipv4`)
- **HOY TV** — `1920x1080` / `IPv4` / 起播 `1180ms` / 速度 `1834 KB/s` (`Free-TV-IPTV`)
- **凤凰中文** — `1920x1080` / `IPv4` / 起播 `1325ms` / 速度 `1378 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — `1920x1080` / `IPv4` / 起播 `1529ms` / 速度 `3069 KB/s` (`suxuang-ipv4`)
- **凤凰香港** — `1920x1080` / `IPv4` / 起播 `1788ms` / 速度 `2833 KB/s` (`suxuang-ipv4`)
- **港台电视31** — `1920x1080` / `IPv4` / 起播 `1081ms` / 速度 `1988 KB/s` (`Free-TV-IPTV`)
- **港台电视32** — `1920x1080` / `IPv4` / 起播 `1254ms` / 速度 `1384 KB/s` (`Free-TV-IPTV`)
- **TVBS亚洲** — `1920x1080` / `IPv4` / 起播 `1437ms` / 速度 `739 KB/s` (`Guovin-iptv-api`)
- **东森超视** — `1920x1080` / `IPv4` / 起播 `999ms` / 速度 `724 KB/s` (`Guovin-iptv-api`)
- **凤凰卫视台** — `1920x1080` / `IPv4` / 起播 `1685ms` / 速度 `2277 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — `1920x1080` / `IPv4` / 起播 `1871ms` / 速度 `3649 KB/s` (`suxuang-ipv4`)
- **台视新闻** — `1920x1080` / `IPv4` / 起播 `1076ms` / 速度 `746 KB/s` (`suxuang-ipv4`)
- **无线星河** — `1920x1080` / `IPv4` / 起播 `1404ms` / 速度 `2950 KB/s` (`Guovin-iptv-api`)
- **民视新闻台** — `1920x1080` / `IPv4` / 起播 `976ms` / 速度 `682 KB/s` (`suxuang-ipv6`)
- **澳视卫星** — `1920x1080` / `IPv4` / 起播 `1870ms` / 速度 `3279 KB/s` (`suxuang-ipv4`)
- **澳视澳门** — `1920x1080` / `IPv4` / 起播 `1536ms` / 速度 `4307 KB/s` (`suxuang-ipv4`)
- **翡翠台北美版** — `1920x1080` / `IPv4` / 起播 `1882ms` / 速度 `2580 KB/s` (`suxuang-ipv4`)

### 1080P · BBC与HBO (7)
- **BBC Drama** — `1920x1080` / `IPv4` / 起播 `2337ms` / 速度 `1619 KB/s` (`Free-TV-IPTV`)
- **BBC News North America** — `1920x1080` / `IPv4` / 起播 `1853ms` / 速度 `583 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — `1920x1080` / `IPv4` / 起播 `1561ms` / 速度 `808 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Central Europe HD** — `1920x1080` / `IPv4` / 起播 `1543ms` / 速度 `418 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — `1920x1080` / `IPv4` / 起播 `1573ms` / 速度 `753 KB/s` (`Free-TV-IPTV`)
- **HBO 3 Central Europe HD** — `1920x1080` / `IPv4` / 起播 `2515ms` / 速度 `640 KB/s` (`iptv-org-index`)
- **HBO Central Europe HD** — `1920x1080` / `IPv4` / 起播 `1494ms` / 速度 `422 KB/s` (`iptv-org-index`)

### 1080P · 欧美新闻财经 (26)
- **ABC News Live** — `1920x1080` / `IPv4` / 起播 `2729ms` / 速度 `2467 KB/s` (`suxuang-ipv6`)
- **Al Jazeera** — `1920x1080` / `IPv4` / 起播 `1522ms` / 速度 `3461 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Originals** — `1920x1080` / `IPv4` / 起播 `2707ms` / 速度 `4270 KB/s` (`iptv-org-index`)
- **Bloomberg TV** — `1920x1080` / `IPv4` / 起播 `1934ms` / 速度 `446 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — `1920x1080` / `IPv4` / 起播 `2540ms` / 速度 `3130 KB/s` (`Free-TV-IPTV`)
- **CNA** — `1920x1080` / `IPv4` / 起播 `825ms` / 速度 `3523 KB/s` (`suxuang-ipv6`)
- **CNA Originals** — `1920x1080` / `IPv4` / 起播 `2782ms` / 速度 `3544 KB/s` (`iptv-org-index`)
- **CNBC UK** — `1920x1080` / `IPv4` / 起播 `2326ms` / 速度 `2058 KB/s` (`iptv-org-index`)
- **CNN** — `1920x1080` / `IPv4` / 起播 `2830ms` / 速度 `577 KB/s` (`iptv-org-index`)
- **CNN International** — `1920x1080` / `IPv4` / 起播 `1525ms` / 速度 `2999 KB/s` (`iptv-org-index`)
- **CNN International North America** — `1920x1080` / `IPv4` / 起播 `2416ms` / 速度 `1813 KB/s` (`iptv-org-index`)
- **CNN Originals** — `1920x1080` / `IPv4` / 起播 `2270ms` / 速度 `1174 KB/s` (`iptv-org-index`)
- **DW English** — `1920x1080` / `IPv4` / 起播 `1164ms` / 速度 `3815 KB/s` (`Free-TV-IPTV`)
- **DW Russian** — `1920x1080` / `IPv4` / 起播 `1740ms` / 速度 `3597 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — `1920x1080` / `IPv4` / 起播 `1975ms` / 速度 `645 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — `1920x1080` / `IPv4` / 起播 `2493ms` / 速度 `427 KB/s` (`iptv-org-index`)
- **FOX** — `1920x1080` / `IPv4` / 起播 `2484ms` / 速度 `403 KB/s` (`iptv-org-index`)
- **FOX Central ElSalvador** — `1920x1080` / `IPv4` / 起播 `2388ms` / 速度 `313 KB/s` (`iptv-org-index`)
- **FOX Central Guatemala** — `1920x1080` / `IPv4` / 起播 `2387ms` / 速度 `315 KB/s` (`iptv-org-index`)
- **FOX Central Nicaragua** — `1920x1080` / `IPv4` / 起播 `2378ms` / 速度 `314 KB/s` (`iptv-org-index`)
- **FOX Central Pamana** — `1920x1080` / `IPv4` / 起播 `2420ms` / 速度 `397 KB/s` (`iptv-org-index`)
- **Fox Sports News** — `1920x1080` / `IPv4` / 起播 `1566ms` / 速度 `912 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — `1920x1080` / `IPv4` / 起播 `2993ms` / 速度 `572 KB/s` (`iptv-org-index`)
- **NBC News** — `1920x1080` / `IPv4` / 起播 `2399ms` / 速度 `3120 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — `1920x1080` / `IPv4` / 起播 `2503ms` / 速度 `2884 KB/s` (`Free-TV-IPTV`)
- **PBS Antiques Roadshow** — `1920x1080` / `IPv4` / 起播 `2965ms` / 速度 `625 KB/s` (`iptv-org-index`)

### 1080P · 日韩频道 (14)
- **CNNj** — `1920x1080` / `IPv4` / 起播 `505ms` / 速度 `1840 KB/s` (`iptv-org-jp`)
- **Cartoon Network (Japan)** — `1920x1080` / `IPv4` / 起播 `447ms` / 速度 `2428 KB/s` (`iptv-org-jp`)
- **Disney Channel (Japan)** — `1920x1080` / `IPv4` / 起播 `518ms` / 速度 `3115 KB/s` (`iptv-org-jp`)
- **MTV (Japan)** — `1920x1080` / `IPv4` / 起播 `475ms` / 速度 `2359 KB/s` (`iptv-org-jp`)
- **NHK General TV** — `1440x1080` / `IPv4` / 起播 `1943ms` / 速度 `2370 KB/s` (`iptv-org-jp`)
- **NHK World-Japan** — `1920x1080` / `IPv4` / 起播 `2928ms` / 速度 `1723 KB/s` (`iptv-org-index`)
- **TV-U Yamagata** — `1440x1080` / `IPv4` / 起播 `1265ms` / 速度 `2311 KB/s` (`iptv-org-jp`)
- **Arirang TV** — `1920x1080` / `IPv4` / 起播 `1002ms` / 速度 `2298 KB/s` (`suxuang-ipv6`)
- **Arirang UN** — `1920x1080` / `IPv4` / 起播 `2088ms` / 速度 `1108 KB/s` (`iptv-org-index`)
- **Gugak TV** — `1920x1080` / `IPv4` / 起播 `1999ms` / 速度 `1482 KB/s` (`iptv-org-kr`)
- **Gugbang TV** — `1920x1080` / `IPv4` / 起播 `1033ms` / 速度 `1140 KB/s` (`iptv-org-kr`)
- **KTV (South Korea)** — `1920x1080` / `IPv4` / 起播 `2111ms` / 速度 `1754 KB/s` (`iptv-org-kr`)
- **OUN** — `1920x1080` / `IPv4` / 起播 `1742ms` / 速度 `3688 KB/s` (`iptv-org-kr`)
- **TBS TV** — `1920x1080` / `IPv4` / 起播 `1574ms` / 速度 `1621 KB/s` (`iptv-org-kr`)

### 720P · 国内与港台 (7)
- **CCTV1** — `1280x720` / `IPv4` / 起播 `1639ms` / 速度 `489 KB/s` (`Guovin-iptv-api`)
- **CCTV2** — `1280x720` / `IPv4` / 起播 `1814ms` / 速度 `539 KB/s` (`Guovin-iptv-api`)
- **CCTV6** — `1280x720` / `IPv4` / 起播 `1727ms` / 速度 `526 KB/s` (`Free-TV-IPTV`)
- **TVBS新闻台** — `1280x720` / `IPv4` / 起播 `410ms` / 速度 `1730 KB/s` (`suxuang-ipv6`)
- **三立戏剧** — `720P` / `IPv4` / 起播 `387ms` / 速度 `1068 KB/s` (`suxuang-ipv4`)
- **纬来精采** — `1280x720` / `IPv4` / 起播 `452ms` / 速度 `1876 KB/s` (`suxuang-ipv6`)
- **人间卫视** — `1280x720` / `IPv4` / 起播 `501ms` / 速度 `3193 KB/s` (`suxuang-ipv6`)

### 720P · 海外频道 (24)
- **BBC News** — `1280x720` / `IPv4` / 起播 `1010ms` / 速度 `1939 KB/s` (`Free-TV-IPTV`)
- **CBeebies Asia Vietnam** — `720P` / `IPv4` / 起播 `526ms` / 速度 `533 KB/s` (`iptv-org-index`)
- **HBO Asia** — `720P` / `IPv4` / 起播 `398ms` / 速度 `252 KB/s` (`iptv-org-index`)
- **ABC News** — `1280x720` / `IPv4` / 起播 `2313ms` / 速度 `2527 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — `1280x720` / `IPv4` / 起播 `1692ms` / 速度 `3020 KB/s` (`iptv-org-index`)
- **Bloomberg** — `1280x720` / `IPv4` / 起播 `2467ms` / 速度 `3286 KB/s` (`Free-TV-IPTV`)
- **Euronews** — `1280x720` / `IPv4` / 起播 `2895ms` / 速度 `512 KB/s` (`Free-TV-IPTV`)
- **FOX Live Now** — `1280x720` / `IPv4` / 起播 `2410ms` / 速度 `3489 KB/s` (`Free-TV-IPTV`)
- **Fox (United States) KBSI** — `1280x720` / `IPv4` / 起播 `2090ms` / 速度 `2885 KB/s` (`iptv-org-index`)
- **Fox (United States) WFTX-TV** — `1280x720` / `IPv4` / 起播 `2220ms` / 速度 `3750 KB/s` (`iptv-org-index`)
- **Fox (United States) WXXV-TV** — `1280x720` / `IPv4` / 起播 `2993ms` / 速度 `4279 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — `1280x720` / `IPv4` / 起播 `1780ms` / 速度 `505 KB/s` (`iptv-org-index`)
- **Investigation Discovery (United States)** — `1280x720` / `IPv4` / 起播 `1668ms` / 速度 `379 KB/s` (`iptv-org-index`)
- **National Geographic (Romania)** — `720P` / `IPv4` / 起播 `1916ms` / 速度 `399 KB/s` (`iptv-org-index`)
- **PBS Kids** — `1280x720` / `IPv4` / 起播 `2947ms` / 速度 `725 KB/s` (`iptv-org-index`)
- **NHK World Premium** — `1280x720` / `IPv4` / 起播 `1380ms` / 速度 `2840 KB/s` (`iptv-org-index`)
- **Weathernews** — `1280x720` / `IPv4` / 起播 `1218ms` / 速度 `2905 KB/s` (`iptv-org-jp`)
- **ABN** — `1280x720` / `IPv4` / 起播 `2143ms` / 速度 `1453 KB/s` (`iptv-org-kr`)
- **KCTV** — `1280x720` / `IPv4` / 起播 `1062ms` / 速度 `1406 KB/s` (`iptv-org-kr`)
- **NBS** — `1280x720` / `IPv4` / 起播 `2145ms` / 速度 `634 KB/s` (`iptv-org-kr`)
- **NHTV** — `1280x720` / `IPv4` / 起播 `947ms` / 速度 `1873 KB/s` (`iptv-org-kr`)
- **RUTC TV** — `1280x720` / `IPv4` / 起播 `1042ms` / 速度 `2320 KB/s` (`iptv-org-kr`)
- **TV Chosun** — `1280x720` / `IPv4` / 起播 `1114ms` / 速度 `1480 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — `1280x720` / `IPv4` / 起播 `1534ms` / 速度 `1772 KB/s` (`iptv-org-kr`)

### 北京地方 · IPv6(家里/移动5G) (8)
- **BRTV体育休闲** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV新闻** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV文艺** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV纪实科教** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV影视** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV财经** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV生活** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
- **BRTV国际** — `1920x1080` / `IPv6` (家庭IPv6缓存) (`beijing-mobile-ipv6`)
