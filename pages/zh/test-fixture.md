---
type: web_source
source_url: "https://vibe-hub.org/test-fixture"
title: "测试数据与 Fixture Test Data and Fixture"
language: zh
category: "test-fixture"
engine: scrapling
fetched_at: 2026-08-31T06:54:44+00:00
---
复制为 Markdown已复制

←测试替身不稳定测试→

# 测试数据与 FixtureTest Data and Fixture

你可能会说

每次测试前都准备同一个用户和订单，跑完后清理掉，保证下一次还是同样的起点。

**测试数据是检查时使用的固定内容；Fixture 是每次准备和清理这些内容的步骤。**·例如固定用户和订单用于每次检查，Fixture 会在开始前创建它们、结束后删除或重置。前者说明“用什么内容”，后者说明“怎样准备和还原”；它不负责假装成外部服务。

先知道

[测试用例 **Test Case**](/test-case)[数据库 **Database**](/database)

也常被叫作*Test Fixture**Fixture**测试夹具**测试数据*

延伸阅读 · 权威出处

[ISTQB GlossaryISTQB ↗](https://glossary.istqb.org/)[Playwright 测试与 FixturePlaywright ↗](https://playwright.dev/docs/intro)
