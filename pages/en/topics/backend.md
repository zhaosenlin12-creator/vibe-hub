---
type: web_source
source_url: "https://vibe-hub.org/en/topics/backend"
title: "Backend Terms for Vibe Coding"
language: en
category: "topics"
engine: scrapling
fetched_at: 2026-08-31T06:55:16+00:00
---
Frontend137Backend39Product17Tech Stack26AI37Git12Design Styles24Favorites0

Web & Addresses9 entries

[### Domain](/en/domain)

I want people to be able to type an easy-to-remember name to open my website.

[### DNS](/en/dns)

I bought a domain, so why do I still need to set up DNS? Help me point it to my server.

[### URL](/en/url)

What's that long string in the address bar? I want every page to have its own permanent address.

[### HTTP](/en/http)

When I click a button, what actually happens between the browser and the server?

[### Cookie](/en/cookie)

Login succeeds, but a refresh signs the user out. Help me check whether the session cookie is set and sent back with requests.

[### HTTPS](/en/https)

My browser says the site isn't secure. How do I get that lock icon in the address bar?

[### CDN](/en/cdn)

People far away say the images load slowly. Can they download them from somewhere closer?

[### Port](/en/port)

The local app runs on port 3000 and the API on 4000. Help me confirm which one the browser reaches.

[### Redirect](/en/redirect)

The old event link should take people to the new page instead of showing a 404.

APIs & Data4 entries

[### API](/en/api)

My website needs data from the backend. People keep saying I need an API—what is that?

[### JSON](/en/json)

AI keeps returning data with curly braces inside curly braces. How do I read and write it?

[### CORS](/en/cors)

The browser blocked this page's API request. Check whether CORS is not allowing this site.

[### Validation](/en/data-validation)

People can submit complete nonsense. How do I stop bad input before it gets saved?

Databases3 entries

[### Browser Storage](/en/browser-storage)

Keep this draft after refresh, but do not treat it as a database shared by every user.

[### Database](/en/database)

The content people submit disappears after a refresh. We need somewhere to actually save it.

[### SQL](/en/sql)

How do I write a query for users who placed an order in the last seven days?

Backend Development3 entries

[### Backend](/en/backend)

Where does the part users can't see run, and who handles things like login and saving data?

[### Backend Framework](/en/backend-framework)

Is there a ready-made framework for building the backend, so I don't have to start from scratch?

[### Route & Endpoint](/en/route)

When people visit different URLs, how do I send each one to the right code?

Accounts & Access2 entries

[### Authentication](/en/authentication)

How do I verify that someone is who they say they are? I need to add sign-in.

[### Authorization](/en/authorization)

After people sign in, I still need different access levels for admins and regular users.

Launch & Debugging18 entries

[### Cache](/en/cache)

The new styles are deployed, but some people still see the old version. Find out which cache layer has not updated.

[### SEO](/en/seo)

Help me clarify this product article's title, body hierarchy, and links so both readers and search engines can understand it.

[### Canonical URL](/en/canonical-url)

Keep the product's campaign URLs accessible, but declare the parameter-free URL as canonical and use it in the sitemap.

[### XML Sitemap](/en/xml-sitemap)

The new article is live but has few internal links. Generate a sitemap.xml containing only valid canonical URLs.

[### Robots.txt](/en/robots-txt)

Limit crawler access to duplicate filter paths, but do not use robots.txt as permission for the admin area.

[### Not Found Page](/en/not-found-page)

This article URL no longer exists. Make a real 404 page that still lets people return to the article list.

[### Env Var](/en/env-var)

I know a secret key shouldn't go in the code. Where should I put it?

[### Deployment](/en/deployment)

I finished the site. How do I make it available at a URL that other people can open?

[### Web Hosting](/en/web-hosting)

Confirm that this project has hosting that can continuously serve the site, then deploy it publicly. Do not treat localhost as live.

[### CD](/en/cd)

Send this CI-passing version to testing first; production needs human approval unless we explicitly choose continuous deployment.

[### Staging](/en/staging)

Deploy the candidate to staging with production-like configuration and de-identified order data; do not run destructive verification in production.

[### Monitoring](/en/monitoring)

After release, monitor login error rate and checkout success rate; alert above a threshold and show which version was running then.

[### Rollback](/en/rollback)

When a new version sends login error rate sharply up, roll back to the last known-good version; then confirm both running version and metrics recover.

[### Feature Flag](/en/feature-flag)

Open the new recommendation feature to employees first; if error rate rises, turn off the new path immediately without redeploying.

[### Canary Release](/en/canary-release)

Send 5% of users to the new release first; expand only while error rate stays healthy, and return to the stable release on anomaly.

[### Blue-Green Deployment](/en/blue-green-deployment)

Keep blue serving while deploying and accepting the new release on green; switch production traffic only after it passes.

[### Serverless](/en/serverless)

I only have a small feature. Is there a way to run code on demand without buying or managing a server?

[### Server Logs](/en/server-log)

There's an error in production. Where can I see what happened on the server?
