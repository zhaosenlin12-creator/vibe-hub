---
type: web_source
source_url: "https://vibe-hub.org/topics/technology"
title: "技术栈 VibeCoding 术语"
language: zh
category: "topics"
engine: scrapling
fetched_at: 2026-08-31T06:54:02+00:00
---
前端137后端39产品17技术栈26AI37Git12设计风格24收藏0

开发工具6 个条目

[### 终端命令行Terminal](/terminal)

AI 丢给我一串命令让我运行，我都不知道它会干什么，敢直接跑吗？

[### 浏览器开发者工具Browser DevTools](/browser-devtools)

保存按钮点了没有更新，请用浏览器开发者工具帮我找到证据，不要只凭页面现象猜。

[### npm](/npm)

AI 让我先“装依赖”，敲了一行命令就哗啦啦下载一堆东西，这是在干嘛？

[### 构建Build](/build)

把这次源码真正构建成可以发布的成品，告诉我输出目录和对应的 commit。

[### 持续集成CI](/ci)

每次有人准备把改动合进项目时，都自动检查页面能不能正常生成、有没有明显错误、关键功能有没有出错；没通过就先别合并。

[### 代码规范检查Lint](/lint)

提交前跑一下 Lint，把未使用变量和明显可疑写法定位到具体行。

测试11 个条目

[### 验收标准Acceptance Criteria](/acceptance-criteria)

先把这个旅行攻略怎么算完成写清楚：每天有路线、交通时间和官方开放信息，缺一项就不能验收。

[### 测试用例Test Case](/test-case)

把登录失败写成一条别人也能照着重现的测试：准备什么、点哪里、最后应该看到什么。

[### 单元测试Unit Test](/unit-test)

先单独测一下总价计算函数，优惠券、运费和边界值都别连真实支付。

[### 集成测试Integration Test](/integration-test)

别只测函数，确认下单接口真的能把订单写进测试数据库，再把结果读回来。

[### 端到端测试End-to-End Test](/e2e-test)

像游客本人一样，从选择日期、预订行程一直点到确认页，把整条流程跑一遍。

[### 冒烟测试Smoke Test](/smoke-test)

新版本刚部署，先用几分钟检查首页、登录和预订入口，坏一个就先别继续。

[### 回归测试Regression Test](/regression-test)

这次只改了优惠券，也要确认原来的支付、退款和订单查询没有被带坏。

[### 测试覆盖率Test Coverage](/test-coverage)

别只报一个覆盖率数字，直接指出支付流程还有哪些高风险分支没有测到。

[### 测试替身Test Double](/test-double)

单测别真的扣款，用一个可控的支付替身返回成功和超时，再检查订单模块怎么处理。

[### 测试数据与 FixtureTest Data and Fixture](/test-fixture)

每次测试前都准备同一个用户和订单，跑完后清理掉，保证下一次还是同样的起点。

[### 不稳定测试Flaky Test](/flaky-test)

同一个 commit 的测试一会儿过一会儿不过，别只点重试，查清是时序还是共享数据。

技术栈1 个条目

[### 技术栈Tech Stack](/tech-stack)

别人问我“你用什么技术栈”，我到底该怎么回答？

编程语言3 个条目

[### JavaScript](/javascript)

网页上会动、能交互的那部分，是用什么语言写的？

[### TypeScript](/typescript)

听说有种更严格的 JavaScript，写错了能提前提醒我，是什么？

[### Python](/python)

我想写个脚本自动处理表格和文件，大家推荐的那个语言叫什么？

前端框架3 个条目

[### React](/react)

老听人说做网页要用 React，它到底比直接写页面强在哪？

[### Vue](/vue)

听说 Vue 对新手更友好，是真的吗？跟 React 比呢？

[### Next.js](/nextjs)

我想用 React 做个完整网站，带路由和 SEO，有没有一站式的框架？

CSS 与组件2 个条目

[### Tailwind CSS](/tailwind-css)

调个样式还要专门开 CSS 文件，能不能在写结构的地方顺手就调了？

[### shadcn/ui](/shadcn-ui)

有没有一套好看的现成组件，代码直接复制进项目就能改？
