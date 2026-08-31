---
type: web_source
source_url: "https://vibe-hub.org/split-screen-layout"
title: "分屏布局 Split-screen"
language: zh
category: "split-screen-layout"
engine: scrapling
fetched_at: 2026-08-31T06:54:28+00:00
---
复制为 Markdown已复制

←瀑布流响应式设计→

# 分屏布局Split-screen

你可能会说

首页左右各一半，左边放品牌介绍，右边直接登录，手机上改成上下。

**分屏布局是一种把首屏分成两个权重接近的区域、各自承载一个并列任务或入口的页面结构**·登录页常用左半屏讲品牌、右半屏放表单，入口页也会让个人版和企业版各占一半。成立的条件是两边任务真的并列；手机上左右分屏不可读，要改成上下排列，并由你先决定哪块在前。

先知道

[响应式设计 **Responsive Design**](/responsive-design)

也常被叫作*分屏**Split Screen**Split-screen Layout*

ATELIER OS
**为独立工作室而建的协作工具**
了解服务
*任务：建立信任*

**登录工作台**

登录
*任务：完成登录*

各占一半 · 任务并列

**手机端：上下排列**要完成的任务在前，品牌区在后

登录表单

品牌区

容易混淆？这样区分

分屏布局Split-screen**≠**[左侧栏布局 **Sidebar**](/sidebar-layout)

[左侧栏布局 **Sidebar**](/sidebar-layout) 的侧栏是导航，权重明显小于主工作区；[分屏布局 **Split-screen**](/split-screen-layout) 两边权重接近，各自完成一个独立任务。

分屏布局Split-screen**≠**左图右文

左图右文的图片只为右侧内容服务；[分屏布局 **Split-screen**](/split-screen-layout) 两侧各自承载任务或入口，拿掉任何一边都会少完成一件事。

### 什么时候用

- **登录 / 注册页**：一侧品牌传达，一侧完成表单

  品牌介绍登录表单
- 两类用户入口：个人版 / 企业版、买家 / 卖家各占一半

  个人版企业版
- 产品双路径：在线试用与预约演示并列呈现

  在线试用预约演示
- 两个方案或版本需要同屏对照，权重接近

  方案 A · 按年付方案 B · 按月付

### 什么时候不用

- 一边只是装饰图、另一边才是唯一任务：**那是左图右文**，不是分屏

  全部内容都在右侧
- 两边权重悬殊：主内容配窄导航应使用 [左侧栏布局 **Sidebar**](/sidebar-layout)
- 手机端保留左右分屏：**文字和按钮被压窄**，应改成上下排列
- 两块都塞满内容：首屏变成两个拥挤的页面，焦点互相争抢

组成结构 · Anatomy

区域 A动作区域 B动作

1并列区域 AParallel Area A约占一半宽度，独立承载一个任务或入口

2并列区域 BParallel Area B与 A 权重接近；拿掉任何一边都少完成一件事

3各自的动作Separate Actions每边有自己的标题和动作，这是与左图右文的分界

常见变体 · Variants

等宽分屏Even Split

两个任务权重相同，例如两类用户入口

轻偏分屏Slightly Offset

一边内容更重，但另一边仍是独立任务

上下堆叠Stacked

手机端默认形态，任务区在前

典型使用场景

品牌登录页

**把工作室装进一个页面**
项目、文件和收款，都在同一个地方。
了解服务

**登录**
邮箱
密码
进入工作台

个人 / 企业入口

**个人版**
自由职业者与小型项目
免费开始 · 随时升级
创建个人空间

**企业版**
权限、审计与专属支持
按席位计费
预约演示

双方案对比

**方案 A · 按年付**

¥ 99 / 月

含全部模板与 100G 空间

**方案 B · 按月付**

¥ 128 / 月

同样功能，按月灵活取消

试用与演示入口

**先自己试试**
14 天完整功能，不需要信用卡
在线试用

**找人讲讲**
30 分钟演示，回答你的问题
预约演示

延伸阅读 · 权威出处

[CSS 布局 cookbookMDN ↗](https://developer.mozilla.org/en-US/docs/Web/CSS/How_to/Layout_cookbook)[Flexbox 的基本概念MDN ↗](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_flexible_box_layout/Basic_concepts_of_flexbox)
