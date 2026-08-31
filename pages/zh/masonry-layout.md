---
type: web_source
source_url: "https://vibe-hub.org/masonry-layout"
title: "瀑布流 Masonry"
language: zh
category: "masonry-layout"
engine: scrapling
fetched_at: 2026-08-31T06:54:28+00:00
---
复制为 Markdown已复制

←居中窄栏布局分屏布局→

# 瀑布流Masonry

你可能会说

图片高矮不一样，别硬裁成一样高，矮的下面自动补上新的就行。

**瀑布流是一种保持列对齐、让不同高度的卡片依次补进当前最短列的页面布局**·作品墙和灵感流里的图片高度各不相同，瀑布流让新卡片补进最短的空隙，页面不会出现整行留白。代价是阅读顺序按列推进而不是按行；手机端收成单列后，内容顺序需要单独验收。

先知道

[卡片 **Card**](/card)[网格布局 **Grid**](/grid)

也常被叫作*瀑布流布局**Masonry 布局**Masonry Layout*

**卡片网格**行被最高的卡片撑开，矮卡片下方留白

*1*
*2*
*3*
*4*
*5*
*6*

**瀑布流**4 补进最短列，横向扫读变成 5、6、4

*1**5*

*2**6*

*3**4*

**手机端**收成一列，回到 1 到 6 的原始顺序

*1**2**3**4*

容易混淆？这样区分

瀑布流Masonry**≠**[卡片网格布局 **Card Grid**](/card-grid-layout)

[卡片网格布局 **Card Grid**](/card-grid-layout) 保持严格行列对齐、同行等高，适合比较和扫描；[瀑布流 **Masonry**](/masonry-layout) 放弃行对齐换取紧凑，适合以看为主的浏览。

瀑布流Masonry**≠**[Bento 便当格 **Bento Grid**](/style-bento)

[Bento 便当格 **Bento Grid**](/style-bento) 用格子大小表达设计好的内容优先级；[瀑布流 **Masonry**](/masonry-layout) 的位置由补位规则自动产生，不表达优先级。

### 什么时候用

- **作品墙**：摄影、插画比例不一，保持原始比例展示，见 [卡片 **Card**](/card)
- 灵感、素材内容流：强调连续向下浏览，不需要逐行比较

  向下滚动继续加载
- 商品或案例封面尺寸不统一，又希望页面紧凑

  降噪耳机¥ 899

  护眼台灯¥ 199
- **纵向空间紧张**：内容持续增长，补位比整行留白更省高度

### 什么时候不用

- 内容有严格先后顺序（步骤、时间线）：**补位会打乱顺序**

  步骤 1步骤 2

  步骤 4 排到了步骤 3 前面
- 需要逐行比较同类信息：列不对齐时比较成本更高，用 [卡片网格布局 **Card Grid**](/card-grid-layout)
- 手机端仍保留多列：**卡片被压得过窄**，应收成一到两列
- 把长文列表也塞进瀑布流：阅读顺序混乱，段落难以连续读完

组成结构 · Anatomy

卡片补位

1等宽的列Equal Columns列宽保持一致，只有高度自由变化

2不同高度的卡片Cards of Varying Height卡片保持内容原始比例，不被裁成统一高度

3补位Gap Filling下一张卡片进入当前最短的列，这也是顺序被打乱的原因

常见变体 · Variants

三列Three Columns

桌面作品墙和内容流的常见列数

两列Two Columns

窄屏或需要更大卡片预览时

单列Single Column

手机端默认形态，内容回到原始顺序

典型使用场景

摄影作品墙

晨雾港口

山城步道

静物练习

植物园温室

老城夜色

插画灵感流

筛选

已收藏 236 条灵感 · 向下滚动继续加载

商品封面列表

🎧

降噪耳机 Pro

**¥ 899**

🪑

人体工学椅

**¥ 1,299**

💡

护眼台灯

**¥ 199**

⌨️

机械键盘

**¥ 349**

素材模板库

作品集模板

免费使用

活动报名页

免费使用

博客主题

免费使用

延伸阅读 · 权威出处

[CSS 网格布局：瀑布流布局MDN ↗](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Masonry_layout)[多列布局的基本概念MDN ↗](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Multicol_layout/Basic_concepts)
