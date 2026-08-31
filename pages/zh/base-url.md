---
type: web_source
source_url: "https://vibe-hub.org/base-url"
title: "服务基准地址 Base URL"
language: zh
category: "base-url"
engine: scrapling
fetched_at: 2026-08-31T06:55:12+00:00
---
复制为 Markdown已复制

←模型提供方API 代理 / 中转站→

# 服务基准地址Base URL

你可能会说

我把大模型的 API 地址换成我们团队自己部署的中转服务了，现在需要改哪里的 Base URL 才能生效？

**Base URL（基准地址）是一组 API 请求共同使用的地址前缀。**·例如某个客户端把 `https://openrouter.ai/api/v1` 与 `/chat/completions` 拼成完整请求地址。是否包含 `/v1`、客户端会补哪一段路径，都取决于服务接口和客户端的拼接规则；配置时要同时核对两边的官方文档，不能套用一个固定写法。

延伸阅读 · 权威出处

[OpenRouter API 概览OpenRouter ↗](https://openrouter.ai/docs/api-reference/overview)[Ollama OpenAI 兼容接口Ollama ↗](https://github.com/ollama/ollama/blob/main/docs/openai.md)[Codex 配置参考OpenAI ↗](https://developers.openai.com/codex/config-reference/)[Claude Code 设置Claude Code ↗](https://code.claude.com/docs/en/settings)
