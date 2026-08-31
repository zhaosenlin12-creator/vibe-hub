---
type: web_source
source_url: "https://vibe-hub.org/topics/backend"
title: "后端 VibeCoding 术语"
language: zh
category: "topics"
engine: scrapling
fetched_at: 2026-08-31T06:54:01+00:00
---
前端137后端39产品17技术栈26AI37Git12设计风格24收藏0

网络与地址9 个条目

[### 域名Domain](/domain)

我想让别人输入一个好记的名字，就能打开我的网站。

[### DNS](/dns)

买了名字为什么还要“解析”？帮我把名字指到我的服务器上。

[### URL](/url)

地址栏里那一长串是什么？我想让每个页面都有自己固定的地址。

[### HTTP](/http)

我就想知道，点一下按钮，浏览器和服务器之间到底发生了什么。

[### Cookie](/cookie)

登录成功但一刷新就退出，帮我检查会话 Cookie 有没有被设置和随请求带回去。

[### HTTPS](/https)

浏览器说我的网站“不安全”，地址栏那个小锁怎么弄出来？

[### CDN](/cdn)

外地用户说图片加载慢，能不能让他们从就近的地方下载？

[### 端口Port](/port)

本地项目跑在 3000 端口，接口服务在 4000；帮我确认浏览器连的是哪一个。

[### 重定向Redirect](/redirect)

旧的活动链接要带到新版页面，别让用户打开后直接看到 404。

接口与数据4 个条目

[### API](/api)

我的网页想从后台拿数据，听说要有个什么“接口”，到底是啥？

[### JSON](/json)

AI 返回给我的那种大括号套小括号的数据，怎么读、怎么写？

[### CORS](/cors)

网页请求接口被浏览器拦住了，帮我检查是不是 CORS 配置没有允许这个站点。

[### 数据校验Validation](/data-validation)

用户乱填也能提交成功，怎么在保存之前先拦住？

数据库3 个条目

[### 浏览器存储Browser Storage](/browser-storage)

刷新页面后保留这个草稿，但不要把它当成所有用户共享的数据库。

[### 数据库Database](/database)

用户发的内容刷新就没了，得找个地方真正存下来。

[### SQL](/sql)

我想查出“最近 7 天下单的用户”，那句话怎么写？

后端开发3 个条目

[### 后端Backend](/backend)

用户看不见的那部分在哪跑？登录、存数据这些事是谁干的？

[### 后端框架Backend Framework](/backend-framework)

写后端有没有现成的架子，别让我从零搭。

[### 路由与端点Route & Endpoint](/route)

用户访问不同的网址，怎么让不同的代码来接管？

账号与权限2 个条目

[### 身份认证Authentication](/authentication)

怎么证明“你是你”？我要加登录功能。

[### 权限控制Authorization](/authorization)

登录之后还要分谁能看谁不能看，管理员和普通用户不一样。

上线与排错18 个条目

[### 缓存Cache](/cache)

新样式已经发布，但有些人还看到旧版，帮我查清到底是哪一层缓存没有更新。

[### SEO](/seo)

帮我把这篇产品说明的标题、正文层级和链接改清楚，让搜索引擎和读者都看得懂。

[### 规范网址Canonical URL](/canonical-url)

商品的广告参数地址仍要能打开，但请把无参数地址声明成规范 URL，并让 Sitemap 使用同一个地址。

[### XML 站点地图XML Sitemap](/xml-sitemap)

新文章已经上线但还没有多少内部链接，帮我生成只包含有效主地址的 sitemap.xml。

[### Robots.txt](/robots-txt)

请让爬虫少抓重复筛选路径，但不要把 robots.txt 当成管理页的访问权限。

[### 找不到页面Not Found Page](/not-found-page)

这个文章地址已经不存在了，帮我做一个真正返回 404、还能回到文章列表的页面。

[### 环境变量Env Var](/env-var)

密钥不能直接写进代码里，那应该放哪？

[### 部署上线Deployment](/deployment)

我做好了，怎么才能让别人用一个网址就能打开我的页面？

[### 网站托管Web Hosting](/web-hosting)

请确认这个项目有能持续提供网页的托管环境，再部署到公网，不要把 localhost 当成已经上线。

[### 持续交付 / 持续部署CD](/cd)

检查通过的版本先送到测试地址；正式发布前保留人工确认，除非团队明确要自动发布。

[### 预发布环境Staging](/staging)

先把候选版本部署到和生产配置接近的预发布环境，用脱敏数据走完流程，别直接碰生产。

[### 监控Monitoring](/monitoring)

上线后盯住错误率和请求延迟，超过阈值就告警，并标出是哪个版本开始异常。

[### 回滚Rollback](/rollback)

新版本让预订失败率升高，先切回上一版，并确认版本号和错误率真的恢复。

[### 功能开关Feature Flag](/feature-flag)

新行程编辑器先只给内部同事看，出问题时不用重新部署就能立刻关闭。

[### 金丝雀发布Canary Release](/canary-release)

先让 5% 用户使用新版本，错误率正常再逐步扩大，异常就立刻退回稳定版。

[### 蓝绿部署Blue-Green Deployment](/blue-green-deployment)

先让蓝色环境继续服务，在绿色环境部署并验收新版本，通过后再切生产流量。

[### Serverless](/serverless)

我就一个小功能，不想买服务器也不想运维，有没有按次跑代码的？

[### 服务端日志Server Logs](/server-log)

线上报错了，我想知道服务器那边到底发生了什么，去哪看？
