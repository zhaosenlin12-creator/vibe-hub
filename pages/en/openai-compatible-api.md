---
type: web_source
source_url: "https://vibe-hub.org/en/openai-compatible-api"
title: "OpenAI-Compatible API"
language: en
category: "openai-compatible-api"
engine: scrapling
fetched_at: 2026-08-31T06:56:33+00:00
---
Copy as MarkdownCopied

←API ProxyAPI Key→

# OpenAI-Compatible API

You might say

My AI tool only has settings for OpenAI, but I want to use DeepSeek. Can I just swap the Base URL and API Key?

**An OpenAI-compatible API is an interface whose request and response shapes resemble some OpenAI API endpoints.**·For example, a tool that only sends OpenAI-shaped requests may connect to another model service after changing the Base URL, API key, and model name. The service may implement that shape directly or through a translation layer. Compatibility usually covers only some endpoints and fields, so tool calls, images, streaming, and other capabilities still need separate checks.

*OpenAI-compatible API*

Further reading

[DeepSeek API integrationDeepSeek ↗](https://api-docs.deepseek.com/)[Ollama OpenAI compatibilityOllama ↗](https://github.com/ollama/ollama/blob/main/docs/openai.md)
