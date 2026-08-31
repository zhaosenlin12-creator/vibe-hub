---
type: web_source
source_url: "https://vibe-hub.org/stateless-request"
title: "无状态请求 Stateless Request"
language: zh
category: "stateless-request"
engine: scrapling
fetched_at: 2026-08-31T06:55:00+00:00
---
复制为 Markdown已复制

←流式响应结构化输出→

# 无状态请求Stateless Request

你可能会说

聊天里明明有刚才的表格，为什么只发“继续”时 AI 还是不知道要做什么？

**无状态请求是一次模型调用只依据本次收到的内容，不会自动保留上一轮输入和结果。**·例如上一轮生成了表格，下一轮只发送“继续”，模型就不知道要继续哪张表。产品可以保存表格和聊天记录，但仍要把本轮需要的目标、表格和上一轮结果重新放进请求。

先知道

[API](/api)[HTTP](/http)

也常被叫作*无状态 API*

延伸阅读 · 权威出处

[管理对话状态OpenAI ↗](https://developers.openai.com/api/docs/guides/conversation-state)
