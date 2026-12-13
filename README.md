# 自定义 APTV 直播源自动聚合与测速订阅（方案 3）

零第三方依赖（仅需系统自带 Python 3.9+），自动从开源社区抓取公开直播源、按你的自定义分类筛选排序、并发测速剔除死链、补齐高清台标与多地区 EPG 节目单，生成可直接导入 **APTV** 的标准 M3U 订阅。

## 频道分组顺序
1. **北京地方**（置顶 `BRTV体育休闲`，包含北京台全套地方频道）
2. **央视频道**（`CCTV1` ~ `CCTV17`、`CCTV5+`、`CCTV4K/8K`、`CGTN`）
3. **全国卫视**（全部省级卫视规范排序）
4. **咪咕体育**（咪咕体育/直播频道）
5. **港台频道**（翡翠台、明珠台、ViuTV、凤凰、TVBS、东森、中天、三立、民视、纬来等）
6. **BBC频道**（BBC One/Two/Four/News/Earth/Drama/Food 等）
7. **HBO频道**（HBO Asia / US / Hits / Family / Signature 等）

---

## 快速开始（本地运行 + APTV 局域网订阅）

### 1. 生成并测速筛选订阅
```bash
python3 build_iptv.py
```
运行完成后会生成 3 个文件：
- `output/iptv.m3u`：主订阅（每个频道保留最多 2 条最快可用线路，方便 APTV 切源）
- `output/iptv_single.m3u`：精简版（每个频道仅保留最快 1 条线路）
- `output/report.md`：本次抓取与测速报告（各分组可用数量与延迟详情）

### 2. 启动本地订阅服务给 APTV 导入
```bash
python3 serve.py
```
终端会打印你的局域网订阅地址（例如 `http://192.168.x.x:8088/iptv.m3u`），在同一 Wi-Fi 下的 iPhone / iPad / Apple TV 打开 **APTV → 添加订阅 → 输入该地址** 即可观看。

---

## 免费云端托管（GitHub Actions 每 6 小时自动更新）

如果你希望有一个**永久固定、全网随时可访问、自动每 6 小时更新**的 HTTPS 订阅链接：

1. 在 GitHub 创建一个新仓库（建议设为 Public 以便 APTV 直接访问 Raw 链接，或配合 Cloudflare Pages/GitHub Pages）。
2. 将本目录推送到该仓库：
   ```bash
   git init
   git add .
   git commit -m "init iptv aggregator"
   git branch -M main
   git remote add origin https://github.com/<你的用户名>/<你的仓库名>.git
   git push -u origin main
   ```
3. 在 GitHub 仓库的 **Settings → Actions → General → Workflow permissions** 中勾选 **Read and write permissions**。
4. 进入仓库 **Actions** 页面，手动点一次 `Update IPTV Playlist → Run workflow` 测试，之后每 6 小时自动更新。
5. 将下面的链接直接导入 **APTV**：
   ```text
   https://raw.githubusercontent.com/<你的用户名>/<你的仓库名>/main/output/iptv.m3u
   ```
   *(如果直连 GitHub 慢，可在仓库 Settings → Pages 开启 GitHub Pages，或套一层国内加速/Cloudflare Workers 转发。)*

---

## 可选：本地安全接入你自己的私有/付费源（不上传 Git）

如果你希望把现有付费订阅（或将来的北京移动组播源）一起合并进来补齐 HBO/BBC/咪咕：
1. 复制 `local_sources.example.json` 为 `local_sources.json`（已在 `.gitignore` 中，**不会被提交到 Git**）。
2. 填入你的订阅链接，并将 `"enabled": true`；如果是 IP 绑定或防测速的付费源，**务必保持 `"verify": false`**（避免并发测速触发风控），且只在本地电脑运行，不要上传到 GitHub。
