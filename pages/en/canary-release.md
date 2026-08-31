---
type: web_source
source_url: "https://vibe-hub.org/en/canary-release"
title: "Canary Release"
language: en
category: "canary-release"
engine: scrapling
fetched_at: 2026-08-31T06:56:06+00:00
---
Copy as MarkdownCopied

←Feature FlagBlue-Green Deployment→

# Canary Release

You might say

Send 5% of users to the new release first; expand only while error rate stays healthy, and return to the stable release on anomaly.

**A canary release exposes a new version to a small amount of real traffic before health signals decide whether to expand or stop.**·Checkout v2 can serve 5% of requests while stable v1 keeps the other 95%; if v2 crosses its error threshold, its traffic returns to v1. This limits exposure to a release version. It is not merely switching one feature on or off inside the same release.

Know first

[Deployment](/en/deployment)[Monitoring](/en/monitoring)

*Canary Release**Canary Deployment*

Further reading

[Canary deploymentsAWS ↗](https://docs.aws.amazon.com/whitepapers/latest/overview-deployment-options/canary-deployments.html)
