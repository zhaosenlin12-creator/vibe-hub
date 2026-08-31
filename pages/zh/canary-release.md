---
type: web_source
source_url: "https://vibe-hub.org/canary-release"
title: "金丝雀发布 Canary Release"
language: zh
category: "canary-release"
engine: scrapling
fetched_at: 2026-08-31T06:54:45+00:00
---
复制为 Markdown已复制

←功能开关蓝绿部署→

# 金丝雀发布Canary Release

你可能会说

先让 5% 用户使用新版本，错误率正常再逐步扩大，异常就立刻退回稳定版。

**金丝雀发布是先把新版本交给少量真实流量验证，再根据健康信号扩大或停止的发布策略。**·例如结账服务 v2 先承接 5% 请求，其余 95% 仍由 v1 处理；若 v2 错误率越过阈值，就停止扩大并把流量退回 v1。它限制的是版本发布范围，不等于只开关某一个功能。

先知道

[部署上线 **Deployment**](/deployment)[监控 **Monitoring**](/monitoring)

也常被叫作*Canary Release**Canary Deployment**金丝雀部署**灰度发布*

延伸阅读 · 权威出处

[金丝雀部署AWS ↗](https://docs.aws.amazon.com/whitepapers/latest/overview-deployment-options/canary-deployments.html)
