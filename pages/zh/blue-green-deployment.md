---
type: web_source
source_url: "https://vibe-hub.org/blue-green-deployment"
title: "蓝绿部署 Blue-Green Deployment"
language: zh
category: "blue-green-deployment"
engine: scrapling
fetched_at: 2026-08-31T06:54:46+00:00
---
复制为 Markdown已复制

←金丝雀发布Serverless→

# 蓝绿部署Blue-Green Deployment

你可能会说

先让蓝色环境继续服务，在绿色环境部署并验收新版本，通过后再切生产流量。

**蓝绿部署是用两套都能承载生产的环境运行新旧版本，验证候选环境后再切换流量的部署策略。**·例如蓝色环境运行旅游站 v1，绿色环境独立部署 v2；登录和预订检查通过后，生产入口才从蓝切到绿，并暂留蓝色环境用于回退。两套应用环境不代表数据库也自动隔离或兼容。

先知道

[部署上线 **Deployment**](/deployment)[预发布环境 **Staging**](/staging)

也常被叫作*Blue-Green Deployment**Blue/Green Deployment**蓝绿发布**红黑部署*

延伸阅读 · 权威出处

[蓝绿部署方法AWS ↗](https://docs.aws.amazon.com/whitepapers/latest/blue-green-deployments/introduction.html)[Azure Container Apps 中的蓝绿部署Microsoft ↗](https://learn.microsoft.com/en-us/azure/container-apps/blue-green-deployment)
