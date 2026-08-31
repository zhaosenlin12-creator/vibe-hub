---
type: web_source
source_url: "https://vibe-hub.org/cookie"
title: "Cookie"
language: zh
category: "cookie"
engine: scrapling
fetched_at: 2026-08-31T06:54:30+00:00
---
复制为 Markdown已复制

←HTTPHTTPS→

# Cookie

你可能会说

登录成功但一刷新就退出，帮我检查会话 Cookie 有没有被设置和随请求带回去。

**由浏览器按服务器要求保存并在符合规则的后续请求中自动携带的文本数据**·例如登录响应通过 `Set-Cookie` 保存会话标识，之后访问同一站点时浏览器会在匹配条件下带上 `Cookie` 请求头，服务器就能找到对应会话。Cookie 只是请求往返机制，不等于完整的身份认证、权限判断或数据库；敏感会话还要考虑 Secure、HttpOnly 和 SameSite 等安全属性。

先知道

[HTTP](/http)[浏览器存储 **Browser Storage**](/browser-storage)

也常被叫作*HTTP Cookie**浏览器 Cookie**网页 Cookie*

延伸阅读 · 权威出处

[Set-Cookie 响应头MDN ↗](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie)[HTTP 状态管理机制IETF HTTP Working Group ↗](https://httpwg.org/specs/rfc6265.html)
