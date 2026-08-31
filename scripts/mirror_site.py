#!/usr/bin/env python3
"""Mirror a public site (HTML + referenced assets) for offline browsing.

Improvements over v2:
  - URL-decodes path components (so /app/%5Blocale%5D/ becomes /app/[locale]/)
  - Parses downloaded CSS files for url(...) references and downloads them
  - Downloads /favicon.ico when referenced via <link rel="icon">
  - Parses Next.js webpack runtime to discover lazy-loaded JS + CSS chunks
  - Fetches /catalog/details/{slug}.json for every sitemap slug
  - Phases: pages -> direct assets -> css assets -> favicon
            -> webpack chunks -> catalog JSON
"""
from __future__ import annotations

import argparse
import re
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from bs4 import BeautifulSoup
from scrapling.fetchers import Fetcher

UA = "SenlinSiteMirror/3.0"


def fetch_page(url):
    r = Fetcher.get(url, stealthy_headers=True, timeout=60)
    return r.status, r.html_content, dict(r.headers)


def fetch_bytes(url):
    r = Fetcher.get(url, stealthy_headers=True, timeout=60)
    return r.status, r.body, dict(r.headers)


def safe_path_for(url, out_root):
    """Map a URL to a local file path. URL-decode path components.

    Rules:
      - https://host/                -> <out>/index.html
      - https://host/foo/            -> <out>/foo/index.html
      - https://host/foo             -> <out>/foo/index.html (treated as dir)
      - https://host/foo/bar.html    -> <out>/foo/bar.html
      - https://host/_next/x.css     -> <out>/_next/x.css
    """
    parsed = urllib.parse.urlparse(url)
    rel = urllib.parse.unquote(parsed.path).strip("/")
    parts = rel.split("/") if rel else []
    if not parts:
        target = out_root / "index.html"
    elif "." in parts[-1]:
        target = out_root.joinpath(*parts)
    else:
        target = out_root.joinpath(*parts, "index.html")
    target.parent.mkdir(parents=True, exist_ok=True)
    return target


def rewrite_url(value, page_url):
    if not value:
        return value
    if value.startswith(("data:", "javascript:", "#", "mailto:", "tel:")):
        return value
    absolute = urllib.parse.urljoin(page_url, value)
    if not absolute.startswith(("http://", "https://")):
        return value
    parsed = urllib.parse.urlparse(absolute)
    if parsed.netloc != urllib.parse.urlparse(page_url).netloc:
        return value
    rel = urllib.parse.unquote(parsed.path).lstrip("/")
    if rel:
        return "/" + rel + (("?" + parsed.query) if parsed.query else "") + (("#" + parsed.fragment) if parsed.fragment else "")
    return value


def collect_assets(html, page_url):
    soup = BeautifulSoup(html, "html.parser")
    urls = set()
    for tag in soup.find_all(["link", "script", "img", "source", "audio", "video", "iframe"]):
        for attr in ("href", "src"):
            v = tag.get(attr)
            if v:
                urls.add(urllib.parse.urljoin(page_url, v))
        srcset = tag.get("srcset")
        if srcset:
            for part in srcset.split(","):
                u = part.strip().split(" ")[0]
                if u:
                    urls.add(urllib.parse.urljoin(page_url, u))
    for tag in soup.find_all(style=True):
        for u in re.findall(r"url\(([^)]+)\)", tag["style"]):
            u = u.strip().strip("'\"")
            if u and not u.startswith("data:"):
                urls.add(urllib.parse.urljoin(page_url, u))
    return urls, soup


def rewrite_html(soup, page_url):
    for tag in soup.find_all(["link", "script", "img", "source", "audio", "video", "iframe"]):
        for attr in ("href", "src"):
            if tag.get(attr):
                tag[attr] = rewrite_url(tag[attr], page_url)
        if tag.get("srcset"):
            parts = []
            for part in tag["srcset"].split(","):
                tokens = part.strip().split(" ")
                if tokens:
                    tokens[0] = rewrite_url(tokens[0], page_url)
                parts.append(" ".join(tokens))
            tag["srcset"] = ", ".join(parts)
    for tag in soup.find_all(style=True):
        tag["style"] = re.sub(
            r"url\(([^)]+)\)",
            lambda m: "url(" + rewrite_url(m.group(1).strip().strip("'\""), page_url) + ")",
            tag["style"],
        )
    return str(soup)


def save_page(url, out_root):
    try:
        status, html, _ = fetch_page(url)
        if status != 200 or not html:
            return None, f"status={status}"
        asset_urls, soup = collect_assets(html, url)
        target = safe_path_for(url, out_root)
        target.write_text(rewrite_html(soup, url), encoding="utf-8")
        return asset_urls, None
    except Exception as exc:  # noqa: BLE001
        return None, str(exc)


def save_asset(url, out_root):
    try:
        status, body, _ = fetch_bytes(url)
        if status != 200 or not body:
            return None, f"status={status}"
        target = safe_path_for(url, out_root)
        if isinstance(body, str):
            target.write_text(body, encoding="utf-8")
        else:
            target.write_bytes(body)
        return url, None
    except Exception as exc:  # noqa: BLE001
        return url, str(exc)


def collect_assets_from_css(css_text, page_url, css_url):
    urls = set()
    for m in re.finditer(r"url\(([^)]+)\)", css_text):
        u = m.group(1).strip().strip("'\"")
        if u and not u.startswith("data:"):
            urls.add(urllib.parse.urljoin(css_url, u))
    return urls


def parse_webpack_chunks(runtime_text):
    """Extract chunk ID -> hash mappings from Next.js webpack runtime.

    Returns (js_chunks, css_chunks) lists of relative paths like
    "_next/static/chunks/1301.d75905cad32b8804.js".
    """
    js_chunks, css_chunks = [], []
    js_match = re.search(r'r\.u=e=>"static/chunks/"\+e\+"\."\+\(\{([^}]+)\}', runtime_text)
    if js_match:
        for m in re.finditer(r'(\d+):"([a-f0-9]+)"', js_match.group(1)):
            js_chunks.append(f"_next/static/chunks/{m.group(1)}.{m.group(2)}.js")
    css_match = re.search(r'r\.miniCssF=e=>"static/css/"\+\(\{([^}]+)\}', runtime_text)
    if css_match:
        for m in re.finditer(r'(\d+):"([a-f0-9]+)"', css_match.group(1)):
            css_chunks.append(f"_next/static/css/{m.group(2)}.css")
    return js_chunks, css_chunks


def host_of(site):
    return urllib.parse.urlparse(site).netloc


def run_phase(name, urls, fn, args, log_every=50):
    """Run a list of (url -> future) tasks, return failures list."""
    failures = []
    if not urls:
        return failures
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = {pool.submit(fn, u, args.output): u for u in urls}
        for i, f in enumerate(as_completed(futs), 1):
            _u, err = f.result()
            if err:
                failures.append((futs[f], err))
            if i % log_every == 0 or i == len(urls):
                print(f"  {name} {i}/{len(urls)}; failures={len(failures)}")
    return failures


def main():
    p = argparse.ArgumentParser()
    p.add_argument("site")
    p.add_argument("output", type=Path)
    p.add_argument("--sitemap")
    p.add_argument("--max-pages", type=int, default=0)
    p.add_argument("--workers", type=int, default=6)
    args = p.parse_args()
    import urllib.request
    import xml.etree.ElementTree as ET
    sitemap = args.sitemap or args.site.rstrip("/") + "/sitemap.xml"
    print(f"[INFO] fetching sitemap {sitemap}")
    sm = ET.fromstring(urllib.request.urlopen(sitemap, timeout=30).read().decode("utf-8"))
    page_urls = [n.text.strip() for n in sm.iter() if n.tag.endswith("loc") and n.text]
    page_urls = list(dict.fromkeys(page_urls))
    page_urls = page_urls[: args.max_pages] if args.max_pages else page_urls
    print(f"[INFO] {len(page_urls)} pages to mirror")

    args.output.mkdir(parents=True, exist_ok=True)
    asset_set = set()
    host = host_of(args.site)
    asset_failures = []

    # Phase 1: pages
    page_failures = []
    print("[INFO] Phase 1: pages")
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = {pool.submit(save_page, u, args.output): u for u in page_urls}
        for i, f in enumerate(as_completed(futs), 1):
            assets, err = f.result()
            if err:
                page_failures.append((futs[f], err))
            else:
                asset_set.update(assets)
            if i % 25 == 0 or i == len(page_urls):
                print(f"  pages {i}/{len(page_urls)}; failures={len(page_failures)}; assets queued={len(asset_set)}")

    # Phase 2: direct assets
    direct_assets = {u for u in asset_set if urllib.parse.urlparse(u).netloc == host}
    print(f"[INFO] Phase 2: {len(direct_assets)} direct assets")
    asset_failures.extend(run_phase("assets", direct_assets, save_asset, args, log_every=50))

    # Phase 3: scan CSS for url() refs
    css_files = list(args.output.rglob("*.css"))
    print(f"[INFO] Phase 3: scanning {len(css_files)} CSS files for url() refs")
    css_assets = set()
    for css_path in css_files:
        try:
            css_text = css_path.read_text(encoding="utf-8", errors="replace")
            rel = css_path.relative_to(args.output).as_posix()
            css_url = args.site.rstrip("/") + "/" + rel
            for u in collect_assets_from_css(css_text, args.site, css_url):
                if urllib.parse.urlparse(u).netloc == host:
                    css_assets.add(u)
        except Exception:  # noqa: BLE001,S110  best-effort: one bad CSS file should not abort the whole scan
            pass

    # Phase 4: download CSS-referenced assets
    print(f"[INFO] Phase 4: {len(css_assets)} CSS-referenced assets")
    asset_failures.extend(run_phase("css-assets", css_assets, save_asset, args, log_every=20))

    # Phase 5: favicon
    print("[INFO] Phase 5: favicon")
    saved = False
    for candidate in ("icon.png", "icon.svg", "icon.jpg"):
        src = args.output / candidate
        if src.exists():
            (args.output / "favicon.ico").write_bytes(src.read_bytes())
            print(f"  copied {candidate} -> favicon.ico")
            saved = True
            break
    if not saved:
        try:
            status, body, _ = fetch_bytes(args.site.rstrip("/") + "/favicon.ico")
            if status == 200 and body:
                if isinstance(body, str):
                    (args.output / "favicon.ico").write_text(body, encoding="utf-8")
                else:
                    (args.output / "favicon.ico").write_bytes(body)
                print("  saved /favicon.ico")
        except Exception as exc:  # noqa: BLE001
            print(f"  [WARN] favicon: {exc}")

    # Phase 6: webpack runtime chunks (lazy JS + CSS)
    webpack_runtimes = list(args.output.glob("_next/static/chunks/webpack-*.js"))
    extra_urls = []
    if webpack_runtimes:
        runtime_text = webpack_runtimes[0].read_text(encoding="utf-8", errors="replace")
        js_chunks, css_chunks = parse_webpack_chunks(runtime_text)
        print(f"[INFO] Phase 6: webpack runtime lists {len(js_chunks)} JS chunks and {len(css_chunks)} CSS chunks")
        for rel in js_chunks + css_chunks:
            extra_urls.append(args.site.rstrip("/") + "/" + rel)
    else:
        print("[INFO] Phase 6: no webpack runtime found, skipping")
    asset_failures.extend(run_phase("webpack-chunks", extra_urls, save_asset, args, log_every=10))

    # Phase 7: catalog JSON for each sitemap slug
    slugs = set()
    for u in page_urls:
        path = urllib.parse.urlparse(u).path.strip("/")
        parts = [p for p in path.split("/") if p]
        if parts:
            slugs.add(parts[-1])
    catalog_urls = [args.site.rstrip("/") + f"/catalog/details/{s}.json" for s in slugs]
    print(f"[INFO] Phase 7: downloading {len(catalog_urls)} catalog JSON files")
    asset_failures.extend(run_phase("catalog", catalog_urls, save_asset, args, log_every=50))

# Phase 8: audio pronunciations for each sitemap slug
    audio_urls = []
    for s in slugs:
        audio_urls.append(args.site.rstrip("/") + f"/audio/pronunciations/{s}.mp3")
    print(f"[INFO] Phase 8: probing {len(audio_urls)} audio pronunciation files")
    asset_failures.extend(run_phase("audio", audio_urls, save_asset, args, log_every=50))

    # Phase 9: Vercel Web Analytics script (deployment ID from layout JS)
    layout_js = list(args.output.glob("_next/static/chunks/app/*/layout-*.js"))
    analytics_urls = []
    if layout_js:
        text = layout_js[0].read_text(encoding="utf-8", errors="replace")
        m = re.search(r'"scriptSrc":"([^"]+/script\.js)"', text)
        if m:
            analytics_urls.append(args.site.rstrip("/") + "/" + m.group(1))
            print("[INFO] Phase 9: Vercel Analytics script detected")
    asset_failures.extend(run_phase("analytics", analytics_urls, save_asset, args, log_every=5))
    print(f"[DONE] pages ok={len(page_urls) - len(page_failures)}; "
          f"page failures={len(page_failures)}; "
          f"asset failures={len(asset_failures)}")
    if page_failures:
        for u, e in page_failures[:5]:
            print(f"  PAGE FAIL {u}: {e}")
    if asset_failures:
        for u, e in asset_failures[:10]:
            print(f"  ASSET FAIL {u}: {e}")
    print(f"[SERVE] python -m http.server 8765 --directory {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())