#!/usr/bin/env python3
"""Crawl a public sitemap into Markdown pages and a searchable CSV index.

Engines:
  - scrapling (default): local, no API key, uses Scrapling Fetcher.
  - firecrawl (fallback): uses hosted or self-hosted Firecrawl API; needs
    FIRECRAWL_API_KEY and FIRECRAWL_API_URL env vars.

In auto mode, each page is attempted with Scrapling first. If Scrapling
fails or returns too-little content, Firecrawl is used as a fallback when
its credentials are configured.
"""
from __future__ import annotations

import argparse
import csv
import os
import re
import time
import urllib.parse
import urllib.request
import urllib.robotparser
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

from bs4 import BeautifulSoup
from markdownify import markdownify
from scrapling.fetchers import Fetcher

UA = "SenlinKnowledgeCrawler/2.0"
MIN_BODY_LEN = 80


def fetch_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", errors="replace")


def sitemap_urls(url):
    root = ET.fromstring(fetch_text(url))
    return [n.text.strip() for n in root.iter() if n.tag.endswith("loc") and n.text]


def safe_rel_path(url):
    parts = [urllib.parse.unquote(p) for p in urllib.parse.urlparse(url).path.strip("/").split("/") if p]
    lang = "en" if parts and parts[0] == "en" else "zh"
    if lang == "en":
        parts = parts[1:]
    if not parts:
        parts = ["index"]
    parts = [re.sub(r"[^A-Za-z0-9._-]+", "-", p).strip("-") or "page" for p in parts]
    return Path(lang, *parts).with_suffix(".md")


def clean_markdown(html):
    soup = BeautifulSoup(html, "html.parser")
    title_node = soup.find("h1") or soup.find("title")
    title = title_node.get_text(" ", strip=True) if title_node else "Untitled"
    desc = soup.find("meta", attrs={"name": "description"})
    description = desc.get("content", "").strip() if desc else ""
    main = soup.find("main") or soup.find("article") or soup.find(attrs={"role": "main"}) or soup.body or soup
    for node in main.select("script,style,noscript,svg,nav,footer,header"):
        node.decompose()
    text = markdownify(str(main), heading_style="ATX", bullets="-")
    return title, description, re.sub(r"\n{3,}", "\n\n", text).strip()


def quote(v):
    return '"' + v.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ") + '"'


def fetch_with_scrapling(url):
    response = Fetcher.get(url, stealthy_headers=True, timeout=30)
    return response.html_content


def fetch_with_firecrawl(url):
    """Return HTML content for a URL using the Firecrawl hosted/self-hosted API."""
    api_key = os.environ.get("FIRECRAWL_API_KEY")
    api_url = os.environ.get("FIRECRAWL_API_URL")
    if not api_key or not api_url:
        raise RuntimeError("FIRECRAWL_API_KEY and FIRECRAWL_API_URL must be set to use firecrawl engine")
    from firecrawl import Firecrawl  # imported lazily so the dependency is optional
    client = Firecrawl(api_key=api_key, api_url=api_url)
    doc = client.scrape(url, formats=["html"])
    html = getattr(doc, "html", None)
    if not html:
        # some versions only return markdown; fall back to markdown for downstream parser
        md = getattr(doc, "markdown", None)
        if md:
            html = "<article><h1>" + (doc.metadata.title if doc.metadata else "") + "</h1>" + md + "</article>"
    if not html:
        raise RuntimeError("Firecrawl returned no html or markdown")
    return html


def fetch_with_auto(url, primary):
    """Try primary engine, fall back to the other if it fails or content is too short."""
    engines = [primary, "firecrawl" if primary == "scrapling" else "scrapling"]
    last_error = None
    for engine in engines:
        if engine == "firecrawl" and not (os.environ.get("FIRECRAWL_API_KEY") and os.environ.get("FIRECRAWL_API_URL")):
            continue
        try:
            html = fetch_with_scrapling(url) if engine == "scrapling" else fetch_with_firecrawl(url)
            title, description, body = clean_markdown(html)
            if len(body) >= MIN_BODY_LEN:
                return engine, html, title, description, body
            last_error = RuntimeError(f"{engine} produced only {len(body)} chars")
        except Exception as exc:  # noqa: BLE001
            last_error = exc
    raise last_error or RuntimeError("all engines failed")


def crawl_one(url, output, delay, engine):
    if delay:
        time.sleep(delay)
    if engine == "auto":
        used_engine, html, title, description, body = fetch_with_auto(url, "scrapling")
    elif engine == "firecrawl":
        html = fetch_with_firecrawl(url)
        title, description, body = clean_markdown(html)
        used_engine = "firecrawl"
    else:
        html = fetch_with_scrapling(url)
        title, description, body = clean_markdown(html)
        used_engine = "scrapling"
    if len(body) < MIN_BODY_LEN:
        raise ValueError(f"extracted content too short: {len(body)}")
    rel = safe_rel_path(url)
    target = output / "pages" / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    lang = "en" if rel.parts[0] == "en" else "zh"
    parts = urllib.parse.urlparse(url).path.strip("/").split("/")
    category = parts[1] if lang == "en" and len(parts) > 1 else (parts[0] if parts and parts[0] else "home")
    fetched = datetime.now(timezone.utc).isoformat(timespec="seconds")
    fm = "\n".join([
        "---",
        "type: web_source",
        f"source_url: {quote(url)}",
        f"title: {quote(title)}",
        f"language: {lang}",
        f"category: {quote(category)}",
        f"engine: {used_engine}",
        f"fetched_at: {fetched}",
        "---",
        "",
    ])
    target.write_text(fm + body + "\n", encoding="utf-8")
    summary = description or re.sub(r"[#*`>|\[\]()]", "", body).replace("\n", " ")[:240]
    return {
        "title": title,
        "url": url,
        "language": lang,
        "category": category,
        "file": target.relative_to(output).as_posix(),
        "summary": summary,
        "engine": used_engine,
        "status": "ok",
    }


def write_csv(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def main():
    p = argparse.ArgumentParser(description="Crawl a public sitemap into Markdown pages.")
    p.add_argument("site")
    p.add_argument("output", type=Path)
    p.add_argument("--sitemap")
    p.add_argument("--max-pages", type=int, default=0)
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--delay", type=float, default=0.15)
    p.add_argument("--engine", choices=["scrapling", "firecrawl", "auto"], default="scrapling",
                   help="scrapling (local), firecrawl (hosted/self-hosted), auto (fallback)")
    args = p.parse_args()
    site = args.site.rstrip("/")
    sitemap = args.sitemap or site + "/sitemap.xml"
    host = urllib.parse.urlparse(site).netloc
    robot = urllib.robotparser.RobotFileParser(urllib.parse.urljoin(site + "/", "robots.txt"))
    robot.read()
    urls = [u for u in sitemap_urls(sitemap) if urllib.parse.urlparse(u).netloc == host and robot.can_fetch(UA, u)]
    urls = list(dict.fromkeys(urls))
    urls = urls[: args.max_pages] if args.max_pages else urls
    args.output.mkdir(parents=True, exist_ok=True)
    rows, fails = [], []
    print(f"[INFO] engine={args.engine}  workers={args.workers}  delay={args.delay}s")
    if args.engine in ("firecrawl", "auto"):
        has_fc = bool(os.environ.get("FIRECRAWL_API_KEY") and os.environ.get("FIRECRAWL_API_URL"))
        print(f"[INFO] Firecrawl credentials present: {has_fc}")
    print(f"Crawling {len(urls)} pages from {site}")
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futures = {pool.submit(crawl_one, u, args.output, args.delay, args.engine): u for u in urls}
        for i, f in enumerate(as_completed(futures), 1):
            try:
                rows.append(f.result())
            except Exception as e:  # noqa: BLE001
                fails.append({"url": futures[f], "error": str(e)})
            if i % 25 == 0 or i == len(urls):
                print(f"  {i}/{len(urls)} complete; failures={len(fails)}")
    rows.sort(key=lambda r: (r["language"], r["category"], r["title"]))
    fields = ["title", "url", "language", "category", "file", "summary", "engine", "status"]
    write_csv(args.output / "index.csv", rows, fields)
    write_csv(args.output / "failures.csv", fails, ["url", "error"])
    readme = (
        f"# Website Knowledge Archive\n\n"
        f"- Source: {site}\n"
        f"- Sitemap: {sitemap}\n"
        f"- Engine: {args.engine}\n"
        f"- Crawled at: {datetime.now().astimezone().isoformat(timespec='seconds')}\n"
        f"- Successful pages: {len(rows)}\n"
        f"- Failed pages: {len(fails)}\n\n"
        f"Open `index.csv` for filtering, or search `pages/` with Obsidian or ripgrep.\n"
    )
    readme_path = args.output / "README.md"
    if not readme_path.exists():
        readme_path.write_text(readme, encoding="utf-8")
    else:
        (args.output / "crawl-report.md").write_text(readme, encoding="utf-8")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())