# VibeHub 本地学习镜像

> 来源：<https://vibe-hub.org/>
> 抓取日期：2026-07-27
> 抓取引擎：Scrapling（本地、无需 API key）
> 抓取结果：484 页（中文 242 + 英文 242），失败 0

这是 [vibe-hub.org](https://vibe-hub.org/) 的本地可检索镜像，专为 Vibe Coding 学习场景设计。学生 clone 这份仓库后可以直接用 Obsidian 阅读、按目录浏览，或者启动本地服务器像原站一样交互。

## 三种使用方式

### 方式一：在 Obsidian 里检索（推荐日常）

把 `pages/` 当成一个普通 vault 的子目录即可：
- 中文术语在 `pages/zh/`，英文在 `pages/en/`
- 顶层主题分类索引：`pages/zh/topics/` 和 `pages/en/topics/`（AI / Backend / Design / Git / Product / Technology 六个分类）
- 用 Excel 打开 `index.csv`，按语言、分类、标题筛选
- 每个 `.md` 文件都有 frontmatter：`type / source_url / title / language / category / engine / fetched_at`

### 方式二：在浏览器里像原站一样预览（推荐体验）

`site/` 是完整镜像（HTML + CSS + JS + 图片 + 音频），用 Python 自带的 HTTP 服务器即可启动：

**Windows**：
```powershell
start-server.bat
```

**Linux / macOS**：
```bash
python -m http.server 8765 --directory site
```

然后浏览器打开 <http://localhost:8765/>。中文站走 `/`，英文站走 `/en/`。

> 第一次启动是直接用仓库里已经生成好的 `site/`。如果你要刷新镜像，看下面的「更新本地镜像」。

### 方式三：让 Codex / AI 检索（推荐 AI 辅助）

所有 `pages/**/*.md` 都是干净的 Markdown，前置 `type / source_url / title / language / category / engine / fetched_at`。在 Codex 里直接说：

> 去 `pages/zh/topics/ai.md` 给我讲讲 vibe coding 是什么

或：

> 在这个仓库里搜所有关于 "prompt" 的术语

AI 立刻可以按 frontmatter 字段检索、按主题分类浏览、按日期范围过滤。


## 仓库结构

```
vibe-hub/
├── pages/              # 484 个 Markdown 页面（核心内容，1.3 MB）
│   ├── zh/             # 中文
│   └── en/             # 英文
├── site/               # 浏览器镜像（HTML + 资源，42 MB）
├── scripts/            # 重新抓取 / 重新镜像的工具
│   ├── crawl_site.py   # 抓 Markdown + CSV 索引
│   └── mirror_site.py  # 抓 HTML + 资源做离线浏览
├── index.csv           # 全站术语索引（标题、URL、语言、分类、本地文件）
├── failures.csv        # 抓取失败记录（这次是空的）
├── start-server.bat    # Windows 一键启动本地预览
├── stop-server.bat     # Windows 一键停止
├── restart-server.bat  # 重启
├── scripts-README.md   # 三个 .bat 脚本的说明
└── README.md           # 你正在读的这份
```

## 学习路径建议

按 `pages/zh/topics/` 里六个分类的顺序读：
1. **AI** — 入门先看 vibe coding、AI agent、prompt
2. **Product** — 然后看产品视角的术语
3. **Design** — 接着看 UI / UX 的视觉词汇
4. **Technology** — 再看技术栈的工程词汇
5. **Backend** — 然后是后端基础
6. **Git** — 最后看开发协作词汇

不推荐从头到尾读。先按分类通读，再按需深入。


## 更新本地镜像

如果 `vibe-hub.org` 更新了（一般一两个月一次），可以重新抓：

### 抓 Markdown + CSV

```bash
pip install scrapling beautifulsoup4 markdownify
python scripts/crawl_site.py https://vibe-hub.org pages --workers 4 --delay 0.15 --engine scrapling
```

参数说明：
- `--workers 4`：4 个并发
- `--delay 0.15`：每个请求间隔 0.15 秒（避免被限流）
- `--engine scrapling`：本地引擎；可换 `firecrawl` 或 `auto`

### 抓 HTML 镜像

```bash
python scripts/mirror_site.py https://vibe-hub.org site --workers 6
```

这会重新生成 `site/` 目录（1030 个文件，42 MB 左右）。


## 引擎选择

- **Scrapling**（默认）：本地 Python 库，无需任何 API key，自带反爬能力。`pip install scrapling` 即可。
- **Firecrawl**（可选）：托管或自部署服务，需要环境变量 `FIRECRAWL_API_KEY` 和 `FIRECRAWL_API_URL`。适合大规模商业爬取。
- **auto**：先用 Scrapling，失败时自动 fallback 到 Firecrawl（如果配了 key 的话）。

## 常见问题

### 端口被占用

`start-server.bat` 默认用 8765。改的话三个 .bat 文件里的 `PORT` 变量都要同步改。

### 想在 Obsidian 里搜索

把 `pages/` 目录加入你的 vault 即可，所有 Markdown 都是干净的带 frontmatter 文件，Obsidian 的 Dataview、Search、Bases 都能直接用。

### 抓取失败了

看 `failures.csv`。如果某一两个 URL 失败很常见，重跑就行；如果是大量失败，把 `--engine` 换成 `firecrawl` 通常能解决。

## 致谢

- 原始内容：[vibe-hub.org](https://vibe-hub.org/) 的所有贡献者
- 抓取工具：[Scrapling](https://github.com/D4Vinci/Scrapling) 和 [Firecrawl](https://firecrawl.dev/)
- 仓库维护：森林（zhaosenlin12-creator）

## License

仓库内的 `pages/` 和 `site/` 内容版权归 [vibe-hub.org](https://vibe-hub.org/) 所有，仅供个人学习使用。

