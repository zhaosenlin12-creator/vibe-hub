import path from "node:path";
import { fileURLToPath } from "node:url";
import type { NextConfig } from "next";

const projectRoot = path.dirname(fileURLToPath(import.meta.url));
const basePath = (process.env.NEXT_PUBLIC_SITE_BASE_PATH || "").replace(/\/+$/, "");

const nextConfig: NextConfig = {
  distDir: process.env.NEXT_DIST_DIR || ".next",
  basePath: basePath || undefined,
  images: { unoptimized: true },
  /* The root layout lives under [locale], so use Next 15's routing-level 404. */
  experimental: { globalNotFound: true },
  // Pin tracing root to this app so parent monorepo lockfiles don't break vendor chunks.
  outputFileTracingRoot: projectRoot,
};

export default nextConfig;
