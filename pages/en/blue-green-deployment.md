---
type: web_source
source_url: "https://vibe-hub.org/en/blue-green-deployment"
title: "Blue-Green Deployment"
language: en
category: "blue-green-deployment"
engine: scrapling
fetched_at: 2026-08-31T06:56:06+00:00
---
Copy as MarkdownCopied

←Canary ReleaseServerless→

# Blue-Green Deployment

You might say

Keep blue serving while deploying and accepting the new release on green; switch production traffic only after it passes.

**Blue-green deployment runs old and new releases in two production-capable environments, then switches traffic after the candidate environment is verified.**·Blue can keep travel site v1 live while green independently runs v2; after login and booking checks pass, the production entry switches to green and blue remains temporarily available for return. Two application environments do not automatically isolate or make the database compatible.

Know first

[Deployment](/en/deployment)[Staging](/en/staging)

*Blue-Green Deployment**Blue/Green Deployment*

Further reading

[Blue/Green deployment methodologyAWS ↗](https://docs.aws.amazon.com/whitepapers/latest/blue-green-deployments/introduction.html)[Blue-green deployment in Azure Container AppsMicrosoft ↗](https://learn.microsoft.com/en-us/azure/container-apps/blue-green-deployment)
