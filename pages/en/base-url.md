---
type: web_source
source_url: "https://vibe-hub.org/en/base-url"
title: "Base URL"
language: en
category: "base-url"
engine: scrapling
fetched_at: 2026-08-31T06:56:33+00:00
---
Copy as MarkdownCopied

←ProviderAPI Proxy→

# Base URL

You might say

I've switched the model API endpoint to our team's self-hosted proxy. Where do I update the Base URL to make it work?

**A Base URL is the address prefix shared by a group of API requests.**·For example, one client may combine `https://openrouter.ai/api/v1` with `/chat/completions` to form the full request URL. Whether `/v1` belongs in the prefix and which path the client appends depend on both the service and the client. Check both sets of official documentation instead of applying one fixed pattern.

Further reading

[OpenRouter API overviewOpenRouter ↗](https://openrouter.ai/docs/api-reference/overview)[Ollama OpenAI compatibilityOllama ↗](https://github.com/ollama/ollama/blob/main/docs/openai.md)[Codex configuration referenceOpenAI ↗](https://developers.openai.com/codex/config-reference/)[Claude Code settingsClaude Code ↗](https://code.claude.com/docs/en/settings)
