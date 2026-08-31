---
type: web_source
source_url: "https://vibe-hub.org/conversation-history"
title: "对话历史 Conversation History"
language: zh
category: "conversation-history"
engine: scrapling
fetched_at: 2026-08-31T06:55:00+00:00
---
复制为 Markdown已复制

←系统提示词提示词→

# 对话历史Conversation History

你可能会说

聊天界面里明明还有前面的内容，AI 为什么还是答错了我说的第二条？

**对话历史是产品保存的旧消息，其中与当前问题有关的部分可以在下一次请求中再次交给模型。**·例如用户说“把第二条改短”时，应用需要从记录中找回原来的三个标题，并把相关内容放进本次请求。聊天界面保存了全部消息，不代表模型这次收到了全部消息。

先知道

[上下文窗口 **Context Window**](/context-window)

也常被叫作*聊天记录**消息历史*

延伸阅读 · 权威出处

[管理对话状态OpenAI ↗](https://developers.openai.com/api/docs/guides/conversation-state)
