---
type: web_source
source_url: "https://vibe-hub.org/integration-test"
title: "集成测试 Integration Test"
language: zh
category: "integration-test"
engine: scrapling
fetched_at: 2026-08-31T06:54:42+00:00
---
复制为 Markdown已复制

←单元测试端到端测试→

# 集成测试Integration Test

你可能会说

别只测函数，确认下单接口真的能把订单写进测试数据库，再把结果读回来。

**集成测试是验证多个模块、服务或依赖之间能否按约定正确协作的测试。**·例如提交订单后，页面把正确内容交给保存服务，保存服务再把结果返回页面。它能发现两边对字段名称、数据格式或连接方式理解不一致的问题；从用户打开页面到看到最终结果的完整检查，属于端到端测试。

先知道

[单元测试 **Unit Test**](/unit-test)[API](/api)

也常被叫作*Integration Test**集成测*

延伸阅读 · 权威出处

[ISTQB GlossaryISTQB ↗](https://glossary.istqb.org/)
