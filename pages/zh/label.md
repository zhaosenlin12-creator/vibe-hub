---
type: web_source
source_url: "https://vibe-hub.org/label"
title: "表单标签 Label"
language: zh
category: "label"
engine: scrapling
fetched_at: 2026-08-31T06:54:08+00:00
---
复制为 Markdown已复制

←颜色选择器占位文字→

# 表单标签Label

你可能会说

每栏前面得写清楚要填什么，不然用户看不懂。

**表单标签是说明一个输入控件需要填写或选择什么的可见文字**·登录页的“邮箱”标签应始终显示，并且点击后能让对应输入框获得焦点。必填、格式和错误原因应在附近补充，不能只依赖占位文字。

也常被叫作*字段标签**输入标签*

工作邮箱 **\***用于接收审核通知请输入完整邮箱地址

容易混淆？这样区分

表单标签Label**≠**[标签 **Tag**](/tag)

[表单标签 **Label**](/label) 说明控件需要填写什么；[标签 **Tag**](/tag) 用来标记内容的类别、状态或筛选条件。

表单标签Label**≠**[表单 **Form**](/form)

[表单标签 **Label**](/label) 只描述一个控件；[表单 **Form**](/form) 负责组织并提交整组字段。

### 什么时候用

- **所有可填写字段**：名称、邮箱、密码先说清楚

  邮箱 **\****you@example.com*
- **必填或格式要求**：在标签附近说明规则

  邮箱 **\****you@example.com*
- **复杂控件**：为日期、上传和选择器补一个明确名称

  邮箱 **\****you@example.com*

### 什么时候不用

- 只把 placeholder 当作标签：输入后字段用途不再可见

  邮箱 **\****you@example.com*
- 把字段名写成模糊的“信息”或“内容”

  邮箱 **\****you@example.com*
- 将整段帮助文本放入标签，增加扫描难度

  邮箱 **\****you@example.com*

组成结构 · Anatomy

邮箱**\***用于登录

1字段名称Text一句话说明用户要提供什么

2必填标记Required只在真正必填时标出来

3关联控件Control标签点击后应能聚焦这里

4辅助说明Help text补充格式、用途或隐私说明

常见变体 · Variants

顶部标签Top

姓名

窄屏和字段较长时

左侧标签Left

姓名

桌面端紧凑筛选区

带辅助说明Help text

密码至少 8 位

需要提醒格式或用途时

典型使用场景

注册表单

邮箱

注册

个人资料设置

昵称

订单地址填写

收货地址

延伸阅读 · 权威出处

[<label> 表单标签元素MDN ↗](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/label)
