---
type: web_source
source_url: "https://vibe-hub.org/en/api-key"
title: "API Key"
language: en
category: "api-key"
engine: scrapling
fetched_at: 2026-08-31T06:56:34+00:00
---
Copy as MarkdownCopied

←OpenAI-Compatible APIConfiguration File→

# API Key

You might say

Connect the LLM API for me; read the API Key from environment variables, and never hardcode its value in the source code.

**An API key is a credential a program presents to prove it has permission to call an API service.**·For example, a web app can read an API key from an environment variable and send it with an AI request. The service usually associates permissions and usage with the key's account, project, or application—not necessarily a specific person. A leaked key may spend quota or expose data, so keep it out of source code, repositories, and chat logs, then revoke and replace it immediately if exposed.

Know first

[API](/en/api)[Env Var](/en/env-var)

Further reading

[API Key Security Best PracticesOpenAI ↗](https://platform.openai.com/docs/guides/production-best-practices/api-keys)[GitHub Secret ScanningGitHub ↗](https://docs.github.com/en/code-security/secret-scanning)
