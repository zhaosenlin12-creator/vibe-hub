---
type: web_source
source_url: "https://vibe-hub.org/provider"
title: "模型提供方 Provider"
language: zh
category: "provider"
engine: scrapling
fetched_at: 2026-08-31T06:55:33+00:00
---
复制为 Markdown已复制

←配置档案服务基准地址→

# 模型提供方Provider

你可能会说

配置里的 Provider 和 Model 分别指什么？我的请求最后会发给谁？

**Provider 是你通过它访问 AI 模型的服务平台。**·模型厂商、云平台、聚合网关，甚至本地模型服务，都可能在工具里作为 Provider。它负责接收请求并提供模型访问，通常还处理凭证、限流或计费，但不一定训练或直接运行底层模型；要结合 Base URL、Key 签发方和账单方判断请求实际经过谁。

也常被叫作*模型提供方**Model Provider*

延伸阅读 · 权威出处

[Anthropic API 入门Anthropic ↗](https://docs.anthropic.com/en/api/getting-started)[OpenAI API 概览OpenAI ↗](https://platform.openai.com/docs/overview)
