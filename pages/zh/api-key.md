---
type: web_source
source_url: "https://vibe-hub.org/api-key"
title: "API 密钥 API Key"
language: zh
category: "api-key"
engine: scrapling
fetched_at: 2026-08-31T06:55:13+00:00
---
复制为 Markdown已复制

←OpenAI 兼容 API配置文件→

# API 密钥API Key

你可能会说

帮我接上大模型 API，把 API Key 放在环境变量中读取，千万不要硬编码在代码里。

**API Key（API 密钥）是供程序向 API 服务证明自己有调用权限的一串凭证。**·例如给网页接上 AI 能力：程序从环境变量读取 API Key，并随请求交给服务验证。服务通常把权限和用量记到 Key 所属的账户、项目或应用，而不一定代表某个具体的人。Key 一旦泄露，别人可能消耗额度或访问数据；不要把它写进代码、仓库或聊天记录，发现泄露后立即吊销并更换。

先知道

[API](/api)[环境变量 **Env Var**](/env-var)

也常被叫作*接口密钥**服务密钥*

延伸阅读 · 权威出处

[API Key 安全最佳实践OpenAI ↗](https://platform.openai.com/docs/guides/production-best-practices/api-keys)[GitHub 敏感信息扫描GitHub ↗](https://docs.github.com/en/code-security/secret-scanning)
