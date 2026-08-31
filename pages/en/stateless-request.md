---
type: web_source
source_url: "https://vibe-hub.org/en/stateless-request"
title: "Stateless Request"
language: en
category: "stateless-request"
engine: scrapling
fetched_at: 2026-08-31T06:56:22+00:00
---
Copy as MarkdownCopied

←Streaming ResponseStructured Output→

# Stateless Request

You might say

The table is still visible in the chat. Why does the AI not know what to do when I send only “continue”?

**A stateless request is a model call that uses only what it receives this time and does not automatically retain prior input or results**·If one request creates a table and the next contains only “continue,” the model does not know which table to continue. The product may save the table and chat, but it must include the current goal, table, and relevant result again.

Know first

[API](/en/api)[HTTP](/en/http)

Further reading

[Conversation stateOpenAI ↗](https://developers.openai.com/api/docs/guides/conversation-state)
