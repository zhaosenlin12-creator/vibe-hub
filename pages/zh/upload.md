---
type: web_source
source_url: "https://vibe-hub.org/upload"
title: "上传 Upload"
language: zh
category: "upload"
engine: scrapling
fetched_at: 2026-08-31T06:54:07+00:00
---
复制为 Markdown已复制

←时间选择器表单→

# 上传Upload

你可能会说

用户要能把自己的图片传上来。

**让用户从电脑或手机选择图片、视频或文档，并提交给当前网站或软件**·例如更换头像时，页面应先说明支持的格式和大小，选择图片后显示上传进度、成功或失败。网站后面的服务器仍要再次检查文件是否安全、格式是否正确。

先知道

[表单 **Form**](/form)

也常被叫作*文件上传**上传控件*

⬆点击或拖拽文件到这里*支持 JPG / PNG，不超过 10MB*

📄**设计稿-首页.fig**66%

容易混淆？这样区分

上传Upload**≠**[文件项 **File**](/file)

[上传 **Upload**](/upload) 负责选择、传输和失败重试；[文件项 **File**](/file) 展示一个已经存在或正在处理的文件。

### 什么时候用

- **拖拽上传**：适合大文件或批量选择

  ⬆ 把文件拖到这里，或点击选择
- **图片上传带预览**：头像、封面，传完马上看到

  🖼🖼＋
- **文件列表 + 进度**：多个文件各自的状态清清楚楚

  📄 需求文档.pdf✓

  📄 设计稿.fig66%
- **写清格式和大小限制**：传之前就知道行不行

  ⬆ 点击或拖拽上传

  支持 JPG / PNG，单个不超过 10MB

### 什么时候不用

- 用户只有**文件链接**：使用 [输入框 **Input**](/input) 填写 URL

  视频链接⬆ 上传

  用户手里只有一个 URL，给个输入框就行
- **大量小文件逐个上传**：先打包，或支持选择文件夹

  🖼 IMG\_001.jpg12 / 38
- **失败不给重试**：传到 99% 失败只能从头再来

  📄 视频素材.mp4✕ 失败

  缺少重试入口，失败后需要重新上传
- **不设大小上限**：1.8GB 传半小时才报错

  🎬 成片-4K.mp4（1.8GB）99%

  传到 99% 才提示超出大小限制

组成结构 · Anatomy

⬆*支持 JPG / PNG，不超过 10MB*

📄**设计稿.fig**

1拖拽区Drop Zone虚线框，拖文件进来或点击选择

2限制说明Hint格式、大小上限，提前说清

3文件项File Item一个文件一行，可删除、可重试

4文件名File Name显示文件叫什么

5进度条Progress传到哪了一目了然

常见变体 · Variants

拖拽区Drag

⬆拖拽文件到这里*或点击选择*

上传大文件或批量选择文件时

按钮触发Button

⬆ 上传文件

页面空间有限，使用按钮打开文件选择器

图片卡片Picture

＋

上传头像或封面时，需要展示已选图片

文件列表List

📄**需求文档.pdf**✓

📄**设计稿.fig**66%

同时上传多个文件时，需要分别显示处理进度

典型使用场景

上传头像

![](/assets/avatar-fox.png)✎

**头像**

支持 JPG / PNG，不超过 2MB

更换头像

提交附件

**提交工单**

🖼**问题截图.png**✓

📄**日志文件.log**66%

导入数据文件

**批量导入成员**
下载模板

⬆拖拽 Excel / CSV 到这里*或点击选择文件，单次最多 500 行*

取消
开始导入

发布配图

周末去爬了塘朗山，云海绝了 🌤

＋

发布

延伸阅读 · 权威出处

[<input type="file">：文件输入控件MDN ↗](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/file)[HTML 拖放 APIMDN ↗](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API)
