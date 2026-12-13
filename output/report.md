# IPTV 深度真播测速构建报告 (v2)

- **更新时间**: `2026-12-13 23:42:19`
- **耗时**: `88.2s`
- **切片级真播通过率**: `385 / 1531` 条候选流（已自动剔除死切片、DRM、慢台）

## 精选主分组（每频道严格唯一，绝不重复）

| 主分组 | 可用频道数 | 代表频道 |
| :--- | :---: | :--- |
| 国内4K | 6 | CCTV4K、CCTV8K、东方卫视4K、南国都市4K、河北4K、苏州4K |
| 北京地方 | 8 | BRTV体育休闲、BRTV新闻、BRTV文艺、BRTV纪实科教、BRTV影视、BRTV财经、BRTV生活、BRTV国际 |
| 央视频道 | 31 | CCTV1、CCTV2、CCTV3、CCTV4、CCTV5、CCTV5+、CCTV6、CCTV7 等 (31 个) |
| 全国卫视 | 37 | 北京卫视、湖南卫视、浙江卫视、江苏卫视、东方卫视、深圳卫视、广东卫视、山东卫视 等 (37 个) |
| 港台频道 | 25 | TVB翡翠台、TVB明珠台、TVB Plus、TVB无线新闻、ViuTV、HOY TV、凤凰中文、凤凰资讯 等 (25 个) |
| BBC频道 | 5 | BBC Earth Czechia、BBC Earth Hungary、BBC Drama、BBC Asian Network、CBeebies Asia Vietnam |
| HBO频道 | 6 | HBO 2 (Czech Republic)、HBO 2 (Poland)、HBO 2 Latin America HD、HBO 3 (Czech Republic)、HBO 3 (Poland)、HBO (Czech Republic) |
| 欧美新闻与财经 | 37 | CNN、CNN International、CNN International North America、LiveNOW from FOX、Bloomberg、Bloomberg Asia、Bloomberg TV+、CNBC Asia 等 (37 个) |
| 日本频道 | 12 | NHK World-Japan、NHK World-Japan HD、NHK General TV、NHK World Premium、CNNj、Weathernews、Cartoon Network (Japan) HD、Disney Channel (Japan) 等 (12 个) |
| 韩国频道 | 16 | Arirang TV、EBS 1、EBS 2、EBS Kids、EBS Plus 1、EBS Plus 2、TV Chosun、TV Chosun 2 等 (16 个) |

## 按数据源分组的备用线路（位于 `iptv.m3u` 后半段）

| 备用源分组 | 可用备用频道数 |
| :--- | :---: |
| 备用源 · 移动IPv6 | 10 |
| 备用源 · 国内公网(vbskycn) | 7 |
| 备用源 · 国内公网(suxuang) | 14 |
| 备用源 · 国内公网(Guovin) | 55 |
| 备用源 · 海外官方(Free-TV) | 11 |
| 备用源 · 海外(iptv-org) | 5 |

## 淘汰原因统计

- `timeout`: 291 条
- `RemoteDisconnected`: 128 条
- `HTTP 404`: 115 条
- `HTTP 403`: 107 条
- `URLError`: 107 条
- `slow startup N`: 82 条
- `HTML page`: 69 条
- `HTTP 429`: 49 条
- `slow speed N`: 41 条
- `HTTP 500`: 41 条
- `HTTP 503`: 38 条
- `HTTP 400`: 27 条

## 上游源拉取情况

| 上游源 | 解析总条目 | 匹配目标分类 |
| :--- | :---: | :---: |
| fanmingming-ipv6 | 82 | 51 |
| suxuang-ipv6 | 853 | 283 |
| vbskycn-ipv6 | 1 | 0 |
| vbskycn-ipv4 | 336 | 35 |
| suxuang-ipv4 | 1212 | 446 |
| Free-TV-IPTV | 2181 | 127 |
| Guovin-iptv-api | 1616 | 408 |
| Kimentanm-aptv | 119 | 64 |
| iptv-org-jp | 18 | 14 |
| iptv-org-kr | 73 | 30 |
| iptv-org-index | 11414 | 312 |

## 详细频道与实测速度（主分组最快线路）

### 国内4K (6)
- **CCTV4K** — 起播 `696ms` / 速度 `1163 KB/s` (`suxuang-ipv4`)
- **CCTV8K** — 起播 `1998ms` / 速度 `496 KB/s` (`iptv-org-index`)
- **东方卫视4K** — 起播 `536ms` / 速度 `1089 KB/s` (`vbskycn-ipv4`)
- **南国都市4K** — 起播 `2446ms` / 速度 `2966 KB/s` (`suxuang-ipv4`)
- **河北4K** — 起播 `486ms` / 速度 `3759 KB/s` (`suxuang-ipv4`)
- **苏州4K** — 起播 `321ms` / 速度 `1958 KB/s` (`Guovin-iptv-api`)

### 北京地方 (8)
- **BRTV体育休闲** — 起播 `154ms` / 速度 `1238 KB/s` (`suxuang-ipv6`)
- **BRTV新闻** — 起播 `140ms` / 速度 `2038 KB/s` (`suxuang-ipv6`)
- **BRTV文艺** — 起播 `135ms` / 速度 `2311 KB/s` (`suxuang-ipv6`)
- **BRTV纪实科教** — 起播 `97ms` / 速度 `1307 KB/s` (`suxuang-ipv6`)
- **BRTV影视** — 起播 `82ms` / 速度 `1556 KB/s` (`suxuang-ipv6`)
- **BRTV财经** — 起播 `124ms` / 速度 `1299 KB/s` (`suxuang-ipv6`)
- **BRTV生活** — 起播 `135ms` / 速度 `1356 KB/s` (`suxuang-ipv6`)
- **BRTV国际** — 起播 `137ms` / 速度 `2361 KB/s` (`suxuang-ipv6`)

### 央视频道 (31)
- **CCTV1** — 起播 `1966ms` / 速度 `332 KB/s` (`Free-TV-IPTV`)
- **CCTV2** — 起播 `1826ms` / 速度 `399 KB/s` (`Guovin-iptv-api`)
- **CCTV3** — 起播 `2173ms` / 速度 `344 KB/s` (`Free-TV-IPTV`)
- **CCTV4** — 起播 `1928ms` / 速度 `314 KB/s` (`Guovin-iptv-api`)
- **CCTV5** — 起播 `1889ms` / 速度 `338 KB/s` (`Guovin-iptv-api`)
- **CCTV5+** — 起播 `2020ms` / 速度 `446 KB/s` (`Guovin-iptv-api`)
- **CCTV6** — 起播 `1903ms` / 速度 `406 KB/s` (`Guovin-iptv-api`)
- **CCTV7** — 起播 `1887ms` / 速度 `425 KB/s` (`Guovin-iptv-api`)
- **CCTV8** — 起播 `2141ms` / 速度 `379 KB/s` (`Free-TV-IPTV`)
- **CCTV9** — 起播 `1982ms` / 速度 `377 KB/s` (`Guovin-iptv-api`)
- **CCTV10** — 起播 `1765ms` / 速度 `360 KB/s` (`Free-TV-IPTV`)
- **CCTV11** — 起播 `1882ms` / 速度 `365 KB/s` (`Free-TV-IPTV`)
- **CCTV12** — 起播 `2021ms` / 速度 `382 KB/s` (`Free-TV-IPTV`)
- **CCTV13** — 起播 `204ms` / 速度 `2614 KB/s` (`vbskycn-ipv4`)
- **CCTV14** — 起播 `1781ms` / 速度 `438 KB/s` (`Guovin-iptv-api`)
- **CCTV15** — 起播 `1821ms` / 速度 `438 KB/s` (`Guovin-iptv-api`)
- **CCTV16** — 起播 `1847ms` / 速度 `390 KB/s` (`Guovin-iptv-api`)
- **CCTV17** — 起播 `2064ms` / 速度 `410 KB/s` (`Free-TV-IPTV`)
- **CCTV世界地理** — 起播 `1734ms` / 速度 `312 KB/s` (`suxuang-ipv6`)
- **CCTV央视台球** — 起播 `727ms` / 速度 `373 KB/s` (`suxuang-ipv6`)
- **CCTV央视高网** — 起播 `726ms` / 速度 `331 KB/s` (`suxuang-ipv6`)
- **CCTV怀旧剧场** — 起播 `1725ms` / 速度 `466 KB/s` (`suxuang-ipv6`)
- **CCTV第一剧场** — 起播 `727ms` / 速度 `278 KB/s` (`suxuang-ipv6`)
- **CCTV风云剧场** — 起播 `1660ms` / 速度 `546 KB/s` (`suxuang-ipv6`)
- **CGTN** — 起播 `243ms` / 速度 `3250 KB/s` (`vbskycn-ipv4`)
- **CGTN Arabic** — 起播 `2201ms` / 速度 `4321 KB/s` (`iptv-org-index`)
- **CGTN Documentary** — 起播 `2359ms` / 速度 `3422 KB/s` (`iptv-org-index`)
- **CGTN French** — 起播 `2379ms` / 速度 `1215 KB/s` (`iptv-org-index`)
- **CGTN Global Biz** — 起播 `1176ms` / 速度 `544 KB/s` (`iptv-org-index`)
- **CGTN Russian** — 起播 `2311ms` / 速度 `2289 KB/s` (`iptv-org-index`)
- **CGTN Spanish** — 起播 `2334ms` / 速度 `2210 KB/s` (`iptv-org-index`)

### 全国卫视 (37)
- **北京卫视** — 起播 `118ms` / 速度 `2061 KB/s` (`suxuang-ipv6`)
- **湖南卫视** — 起播 `137ms` / 速度 `1781 KB/s` (`fanmingming-ipv6`)
- **浙江卫视** — 起播 `82ms` / 速度 `3313 KB/s` (`suxuang-ipv6`)
- **江苏卫视** — 起播 `367ms` / 速度 `657 KB/s` (`fanmingming-ipv6`)
- **东方卫视** — 起播 `239ms` / 速度 `2785 KB/s` (`suxuang-ipv4`)
- **深圳卫视** — 起播 `312ms` / 速度 `747 KB/s` (`fanmingming-ipv6`)
- **广东卫视** — 起播 `151ms` / 速度 `765 KB/s` (`vbskycn-ipv4`)
- **山东卫视** — 起播 `166ms` / 速度 `1335 KB/s` (`fanmingming-ipv6`)
- **安徽卫视** — 起播 `365ms` / 速度 `465 KB/s` (`fanmingming-ipv6`)
- **天津卫视** — 起播 `211ms` / 速度 `475 KB/s` (`fanmingming-ipv6`)
- **湖北卫视** — 起播 `333ms` / 速度 `330 KB/s` (`fanmingming-ipv6`)
- **黑龙江卫视** — 起播 `322ms` / 速度 `555 KB/s` (`fanmingming-ipv6`)
- **辽宁卫视** — 起播 `322ms` / 速度 `587 KB/s` (`fanmingming-ipv6`)
- **四川卫视** — 起播 `138ms` / 速度 `1808 KB/s` (`fanmingming-ipv6`)
- **河南卫视** — 起播 `1605ms` / 速度 `409 KB/s` (`Guovin-iptv-api`)
- **江西卫视** — 起播 `304ms` / 速度 `510 KB/s` (`vbskycn-ipv4`)
- **河北卫视** — 起播 `221ms` / 速度 `2466 KB/s` (`suxuang-ipv4`)
- **重庆卫视** — 起播 `362ms` / 速度 `617 KB/s` (`fanmingming-ipv6`)
- **东南卫视** — 起播 `376ms` / 速度 `1863 KB/s` (`vbskycn-ipv4`)
- **云南卫视** — 起播 `366ms` / 速度 `612 KB/s` (`fanmingming-ipv6`)
- **贵州卫视** — 起播 `1650ms` / 速度 `416 KB/s` (`Guovin-iptv-api`)
- **广西卫视** — 起播 `339ms` / 速度 `476 KB/s` (`fanmingming-ipv6`)
- **山西卫视** — 起播 `256ms` / 速度 `391 KB/s` (`fanmingming-ipv6`)
- **陕西卫视** — 起播 `190ms` / 速度 `1153 KB/s` (`fanmingming-ipv6`)
- **吉林卫视** — 起播 `136ms` / 速度 `1836 KB/s` (`fanmingming-ipv6`)
- **内蒙古卫视** — 起播 `139ms` / 速度 `1456 KB/s` (`fanmingming-ipv6`)
- **宁夏卫视** — 起播 `376ms` / 速度 `495 KB/s` (`fanmingming-ipv6`)
- **青海卫视** — 起播 `317ms` / 速度 `704 KB/s` (`fanmingming-ipv6`)
- **甘肃卫视** — 起播 `375ms` / 速度 `517 KB/s` (`fanmingming-ipv6`)
- **新疆卫视** — 起播 `1616ms` / 速度 `422 KB/s` (`Guovin-iptv-api`)
- **西藏卫视** — 起播 `262ms` / 速度 `1040 KB/s` (`Guovin-iptv-api`)
- **海南卫视** — 起播 `321ms` / 速度 `691 KB/s` (`fanmingming-ipv6`)
- **大湾区卫视** — 起播 `1841ms` / 速度 `398 KB/s` (`Guovin-iptv-api`)
- **三沙卫视** — 起播 `1827ms` / 速度 `422 KB/s` (`Guovin-iptv-api`)
- **康巴卫视** — 起播 `333ms` / 速度 `524 KB/s` (`fanmingming-ipv6`)
- **厦门卫视** — 起播 `1762ms` / 速度 `399 KB/s` (`Guovin-iptv-api`)
- **延边卫视** — 起播 `211ms` / 速度 `1920 KB/s` (`Guovin-iptv-api`)

### 港台频道 (25)
- **TVB翡翠台** — 起播 `1197ms` / 速度 `2703 KB/s` (`suxuang-ipv4`)
- **TVB明珠台** — 起播 `1514ms` / 速度 `3599 KB/s` (`suxuang-ipv4`)
- **TVB Plus** — 起播 `1594ms` / 速度 `717 KB/s` (`suxuang-ipv4`)
- **TVB无线新闻** — 起播 `1722ms` / 速度 `1325 KB/s` (`suxuang-ipv4`)
- **ViuTV** — 起播 `1717ms` / 速度 `1814 KB/s` (`suxuang-ipv4`)
- **HOY TV** — 起播 `1390ms` / 速度 `891 KB/s` (`Free-TV-IPTV`)
- **凤凰中文** — 起播 `409ms` / 速度 `1869 KB/s` (`suxuang-ipv4`)
- **凤凰资讯** — 起播 `1801ms` / 速度 `2684 KB/s` (`suxuang-ipv4`)
- **凤凰香港** — 起播 `338ms` / 速度 `1232 KB/s` (`suxuang-ipv4`)
- **港台电视31** — 起播 `1917ms` / 速度 `1855 KB/s` (`suxuang-ipv6`)
- **港台电视32** — 起播 `2092ms` / 速度 `2998 KB/s` (`suxuang-ipv6`)
- **TVBS亚洲** — 起播 `1060ms` / 速度 `527 KB/s` (`Guovin-iptv-api`)
- **TVBS新闻台** — 起播 `485ms` / 速度 `1985 KB/s` (`suxuang-ipv6`)
- **东森超视** — 起播 `1059ms` / 速度 `520 KB/s` (`Guovin-iptv-api`)
- **三立戏剧** — 起播 `464ms` / 速度 `447 KB/s` (`suxuang-ipv4`)
- **纬来体育** — 起播 `2381ms` / 速度 `254 KB/s` (`Guovin-iptv-api`)
- **纬来精采** — 起播 `488ms` / 速度 `1840 KB/s` (`suxuang-ipv6`)
- **人间卫视** — 起播 `539ms` / 速度 `2799 KB/s` (`suxuang-ipv6`)
- **凤凰卫视台** — 起播 `2065ms` / 速度 `3253 KB/s` (`suxuang-ipv4`)
- **华丽翡翠台** — 起播 `2051ms` / 速度 `3823 KB/s` (`suxuang-ipv4`)
- **台视新闻** — 起播 `1012ms` / 速度 `532 KB/s` (`suxuang-ipv4`)
- **无线星河** — 起播 `1308ms` / 速度 `2436 KB/s` (`Guovin-iptv-api`)
- **澳视卫星** — 起播 `2309ms` / 速度 `3252 KB/s` (`suxuang-ipv4`)
- **澳视澳门** — 起播 `1799ms` / 速度 `1479 KB/s` (`suxuang-ipv4`)
- **翡翠台北美版** — 起播 `2037ms` / 速度 `1068 KB/s` (`suxuang-ipv4`)

### BBC频道 (5)
- **BBC Earth Czechia** — 起播 `1545ms` / 速度 `324 KB/s` (`iptv-org-index`)
- **BBC Earth Hungary** — 起播 `1541ms` / 速度 `337 KB/s` (`iptv-org-index`)
- **BBC Drama** — 起播 `1533ms` / 速度 `4122 KB/s` (`iptv-org-index`)
- **BBC Asian Network** — 起播 `2587ms` / 速度 `2135 KB/s` (`Free-TV-IPTV`)
- **CBeebies Asia Vietnam** — 起播 `1545ms` / 速度 `492 KB/s` (`iptv-org-index`)

### HBO频道 (6)
- **HBO 2 (Czech Republic)** — 起播 `1533ms` / 速度 `310 KB/s` (`iptv-org-index`)
- **HBO 2 (Poland)** — 起播 `1727ms` / 速度 `451 KB/s` (`Free-TV-IPTV`)
- **HBO 2 Latin America HD** — 起播 `2191ms` / 速度 `292 KB/s` (`iptv-org-index`)
- **HBO 3 (Czech Republic)** — 起播 `1491ms` / 速度 `319 KB/s` (`iptv-org-index`)
- **HBO 3 (Poland)** — 起播 `2058ms` / 速度 `555 KB/s` (`Free-TV-IPTV`)
- **HBO (Czech Republic)** — 起播 `1535ms` / 速度 `304 KB/s` (`iptv-org-index`)

### 欧美新闻与财经 (37)
- **CNN** — 起播 `1795ms` / 速度 `302 KB/s` (`iptv-org-index`)
- **CNN International** — 起播 `1926ms` / 速度 `2521 KB/s` (`iptv-org-index`)
- **CNN International North America** — 起播 `2484ms` / 速度 `3126 KB/s` (`iptv-org-index`)
- **LiveNOW from FOX** — 起播 `2144ms` / 速度 `287 KB/s` (`iptv-org-index`)
- **Bloomberg** — 起播 `2760ms` / 速度 `1748 KB/s` (`Free-TV-IPTV`)
- **Bloomberg Asia** — 起播 `1980ms` / 速度 `3515 KB/s` (`iptv-org-index`)
- **Bloomberg TV+** — 起播 `2739ms` / 速度 `2757 KB/s` (`Free-TV-IPTV`)
- **CNBC Asia** — 起播 `2732ms` / 速度 `2191 KB/s` (`iptv-org-index`)
- **CNBC Mongolia** — 起播 `1867ms` / 速度 `2190 KB/s` (`iptv-org-index`)
- **CNBC UK** — 起播 `2008ms` / 速度 `2782 KB/s` (`iptv-org-index`)
- **Sky News** — 起播 `2901ms` / 速度 `316 KB/s` (`iptv-org-index`)
- **Sky News Extra 3** — 起播 `2631ms` / 速度 `734 KB/s` (`iptv-org-index`)
- **ABC News** — 起播 `2171ms` / 速度 `1518 KB/s` (`Free-TV-IPTV`)
- **ABC News (Australia)** — 起播 `1340ms` / 速度 `2123 KB/s` (`iptv-org-index`)
- **ABC News Live** — 起播 `2596ms` / 速度 `2669 KB/s` (`suxuang-ipv6`)
- **NBC News** — 起播 `2639ms` / 速度 `2324 KB/s` (`Free-TV-IPTV`)
- **NBC News NOW** — 起播 `2489ms` / 速度 `1645 KB/s` (`Free-TV-IPTV`)
- **Al Jazeera** — 起播 `1814ms` / 速度 `2669 KB/s` (`iptv-org-index`)
- **Euronews English** — 起播 `2888ms` / 速度 `321 KB/s` (`iptv-org-index`)
- **Euronews Romania** — 起播 `2787ms` / 速度 `446 KB/s` (`iptv-org-index`)
- **France 24** — 起播 `2679ms` / 速度 `953 KB/s` (`iptv-org-index`)
- **France 24 English** — 起播 `2482ms` / 速度 `995 KB/s` (`iptv-org-index`)
- **DW English** — 起播 `1604ms` / 速度 `2127 KB/s` (`Free-TV-IPTV`)
- **CNA** — 起播 `816ms` / 速度 `2230 KB/s` (`suxuang-ipv6`)
- **CNA International** — 起播 `2928ms` / 速度 `2346 KB/s` (`iptv-org-index`)
- **CNA Originals** — 起播 `2712ms` / 速度 `2059 KB/s` (`iptv-org-index`)
- **Discovery Channel (United States)** — 起播 `2134ms` / 速度 `316 KB/s` (`iptv-org-index`)
- **Discovery Turbo (United States)** — 起播 `2613ms` / 速度 `266 KB/s` (`iptv-org-index`)
- **Fox (United States) KBSI** — 起播 `2013ms` / 速度 `2751 KB/s` (`iptv-org-index`)
- **Fox (United States) WFTX-TV** — 起播 `2671ms` / 速度 `2456 KB/s` (`iptv-org-index`)
- **Fox (United States) WXXV-TV** — 起播 `2670ms` / 速度 `2374 KB/s` (`iptv-org-index`)
- **Fox Soul** — 起播 `2531ms` / 速度 `2783 KB/s` (`iptv-org-index`)
- **Fox Sports 1** — 起播 `1801ms` / 速度 `376 KB/s` (`iptv-org-index`)
- **PBS America** — 起播 `1740ms` / 速度 `415 KB/s` (`iptv-org-index`)
- **PBS Antiques Roadshow** — 起播 `2604ms` / 速度 `727 KB/s` (`iptv-org-index`)
- **PBS Kids Mountain** — 起播 `2773ms` / 速度 `539 KB/s` (`iptv-org-index`)
- **PBS Kids Pacific** — 起播 `2809ms` / 速度 `528 KB/s` (`iptv-org-index`)

### 日本频道 (12)
- **NHK World-Japan** — 起播 `1806ms` / 速度 `3141 KB/s` (`Free-TV-IPTV`)
- **NHK World-Japan HD** — 起播 `2565ms` / 速度 `1658 KB/s` (`iptv-org-index`)
- **NHK General TV** — 起播 `1831ms` / 速度 `2884 KB/s` (`iptv-org-jp`)
- **NHK World Premium** — 起播 `1339ms` / 速度 `2996 KB/s` (`iptv-org-index`)
- **CNNj** — 起播 `1530ms` / 速度 `1739 KB/s` (`iptv-org-jp`)
- **Weathernews** — 起播 `1244ms` / 速度 `1840 KB/s` (`iptv-org-jp`)
- **Cartoon Network (Japan) HD** — 起播 `618ms` / 速度 `712 KB/s` (`iptv-org-jp`)
- **Disney Channel (Japan)** — 起播 `602ms` / 速度 `772 KB/s` (`iptv-org-jp`)
- **MTV (Japan)** — 起播 `651ms` / 速度 `664 KB/s` (`iptv-org-jp`)
- **Sakuranbo TV** — 起播 `1329ms` / 速度 `3307 KB/s` (`iptv-org-jp`)
- **TV-U Yamagata** — 起播 `1646ms` / 速度 `3614 KB/s` (`iptv-org-jp`)
- **YTS Yamagata TV** — 起播 `1387ms` / 速度 `2523 KB/s` (`iptv-org-jp`)

### 韩国频道 (16)
- **Arirang TV** — 起播 `2721ms` / 速度 `2301 KB/s` (`suxuang-ipv6`)
- **EBS 1** — 起播 `2789ms` / 速度 `1254 KB/s` (`Free-TV-IPTV`)
- **EBS 2** — 起播 `2514ms` / 速度 `1181 KB/s` (`Free-TV-IPTV`)
- **EBS Kids** — 起播 `2554ms` / 速度 `877 KB/s` (`Free-TV-IPTV`)
- **EBS Plus 1** — 起播 `2416ms` / 速度 `3079 KB/s` (`Free-TV-IPTV`)
- **EBS Plus 2** — 起播 `2451ms` / 速度 `961 KB/s` (`Free-TV-IPTV`)
- **TV Chosun** — 起播 `2966ms` / 速度 `1604 KB/s` (`iptv-org-kr`)
- **TV Chosun 2** — 起播 `2736ms` / 速度 `1702 KB/s` (`iptv-org-kr`)
- **ABN** — 起播 `1475ms` / 速度 `721 KB/s` (`iptv-org-kr`)
- **Gugak TV** — 起播 `2016ms` / 速度 `2350 KB/s` (`iptv-org-kr`)
- **Gugbang TV** — 起播 `1061ms` / 速度 `1151 KB/s` (`iptv-org-kr`)
- **KTV (South Korea)** — 起播 `2268ms` / 速度 `2027 KB/s` (`iptv-org-kr`)
- **OUN** — 起播 `2045ms` / 速度 `2141 KB/s` (`iptv-org-kr`)
- **RUTC TV** — 起播 `871ms` / 速度 `2383 KB/s` (`iptv-org-kr`)
- **TBS TV** — 起播 `1582ms` / 速度 `2167 KB/s` (`iptv-org-kr`)
- **WBC TV** — 起播 `2211ms` / 速度 `1987 KB/s` (`iptv-org-kr`)
