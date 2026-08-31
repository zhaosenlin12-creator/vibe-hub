---
type: web_source
source_url: "https://vibe-hub.org/slider"
title: "滑块 Slider"
language: zh
category: "slider"
engine: scrapling
fetched_at: 2026-08-31T06:54:05+00:00
---
复制为 Markdown已复制

←开关评分→

# 滑块Slider

你可能会说

价格范围想用一根可以拖着走的滑杆来调。

**滑块是沿着一段连续或分级范围调整数值的表单控件**·音量、亮度和价格区间可用滑块调整。应显示范围、当前值并支持键盘操作；需要精确输入 50 等具体数值时，还要提供 [数字输入框 **InputNumber**](/input-number)。

音量
亮度

### 什么时候用

- **音量、亮度**这类连续调节

  🔊60
- **价格区间**筛选：双滑块框定范围

  价格

  ¥100 — ¥300
- 调节**程度、强度**：允许近似选择

  创作强度较强
- 拖动时**实时预览**效果

  ☀

### 什么时候不用

- 需要**精确到个位**：使用 [数字输入框 **InputNumber**](/input-number)

  需要精确数值时，应配合数字输入框
- 只有**少量固定档位**：使用 [单选框 **Radio**](/radio)

  只有少量离散档位时，可直接列出选项
- **范围跨度很大**且难以拖到目标值：配合 [数字输入框 **InputNumber**](/input-number)

  2,431 / 100,000

  范围跨度过大，拖动难以定位目标值
- 需要**选择日期**：使用 [日期选择器 **DatePicker**](/date-picker)

  7 月 12 日

  日期应使用日期选择器

组成结构 · Anatomy

**60**

1轨道Track整段可选范围

2已选部分Fill显示当前已选范围

3手柄Handle可拖动，悬停时放大

4当前值Value拖动时实时跟着变

常见变体 · Variants

默认Default

音量、亮度等连续量的调节

双滑块区间Range

要框定起止范围，比如价格带

带刻度With Marks

050100

帮用户对齐几个关键档位

禁用Disabled

该调节项当前不可用

典型使用场景

音量亮度调节

🔊 音量**60**

☀️ 亮度**80**

🎧 低音**35**

价格区间筛选

**价格区间**¥100 — ¥300

¥0¥500

已筛选出 86 件商品查看结果

图片缩放

![](/assets/photo-cat.png)

缩放**80%**

10%200%

AI 创作强度

🤖 AI 写作设置

创作强度较强

回复长度适中

延伸阅读 · 权威出处

[滑块模式WAI-ARIA APG ↗](https://www.w3.org/WAI/ARIA/apg/patterns/slider/)
