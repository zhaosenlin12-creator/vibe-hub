/**
 * Public path helpers.
 *
 * Macro lists: "/" for 前端, "/topics/:macroId" otherwise.
 * Keeps list URLs off catalog entry slugs (frontend / backend / git).
 */
import { MACRO_GROUPS } from "./catalog/config.ts";
import type { MacroId } from "../src/content/model/types.ts";
import { DEFAULT_LOCALE, localePath, normalizeLocale, stripLocalePrefix } from "./locale.ts";

interface MacroGroup {
  id: MacroId;
  zh: string;
}

const MACRO_GROUPS_TYPED = MACRO_GROUPS as readonly MacroGroup[];
const DEFAULT_MACRO = MACRO_GROUPS_TYPED[0];

if (!DEFAULT_MACRO) {
  throw new Error("MACRO_GROUPS must contain at least one macro.");
}

export const DEFAULT_MACRO_ID = DEFAULT_MACRO.id;
const MACRO_ID_SET: ReadonlySet<string> = new Set(MACRO_GROUPS_TYPED.map((group) => group.id));

export const SITE_BASE_PATH = (process.env.NEXT_PUBLIC_SITE_BASE_PATH || "").replace(/\/+$/, "");

export function withBasePath(pathname: string): string {
  if (!SITE_BASE_PATH || pathname === SITE_BASE_PATH || pathname.startsWith(`${SITE_BASE_PATH}/`)) {
    return pathname;
  }
  return `${SITE_BASE_PATH}${pathname.startsWith("/") ? pathname : `/${pathname}`}`;
}

export function stripBasePath(pathname: string): string {
  if (!SITE_BASE_PATH) return pathname;
  if (pathname === SITE_BASE_PATH) return "/";
  return pathname.startsWith(`${SITE_BASE_PATH}/`)
    ? pathname.slice(SITE_BASE_PATH.length)
    : pathname;
}

export function contentLocalePath(pathname: string, locale: unknown): string {
  const localized = localePath(pathname, locale);
  if (!SITE_BASE_PATH || localized === "/" || normalizeLocale(locale) !== DEFAULT_LOCALE) {
    return withBasePath(localized);
  }
  return withBasePath(`/${DEFAULT_LOCALE}${localized}`);
}

/**
 * Public zh/en paths for one logical content path.
 *
 * Accepts a path that already carries the base path and a locale prefix and
 * rebuilds both language versions from it, so a site mounted under a
 * subpath still points each language at a URL that exists.
 */
export function alternateLocalePaths(pathname: string): { zh: string; en: string } {
  const bare = stripLocalePrefix(stripBasePath(pathname)).pathname;
  return {
    zh: contentLocalePath(bare, DEFAULT_LOCALE),
    en: contentLocalePath(bare, "en"),
  };
}

/** First path segments that are product pages, not catalog entry slugs. */
export const SPECIAL_ROOT_SEGMENTS = [
  "vibehub-skill",
  "practice",
  "anti-ai-flavor",
  "favorites",
  "changelog",
] as const;

export function isMacroId(value: unknown): value is MacroId {
  return MACRO_ID_SET.has(String(value ?? ""));
}

export function macroZhFromId(id: string): string | null {
  return MACRO_GROUPS_TYPED.find((group) => group.id === id)?.zh || null;
}

export function macroIdFromZh(zh: string): string {
  return MACRO_GROUPS_TYPED.find((group) => group.zh === zh)?.id || DEFAULT_MACRO_ID;
}

/** Canonical list path for a macro id or zh label. */
export function listPathForMacro(macroIdOrZh: string, locale: unknown = DEFAULT_LOCALE): string {
  const id = isMacroId(macroIdOrZh) ? macroIdOrZh : macroIdFromZh(macroIdOrZh);
  return contentLocalePath(id === DEFAULT_MACRO_ID ? "/" : `/topics/${id}`, locale);
}

export function entryPath(id: string, locale: unknown = DEFAULT_LOCALE): string {
  return contentLocalePath(`/${id}`, locale);
}

/** Apply the public locale policy to any internal content path. */
export function withLocale(pathname: string, locale: unknown = DEFAULT_LOCALE): string {
  return withBasePath(localePath(pathname, locale));
}

export function skillPath(locale: unknown = DEFAULT_LOCALE): string {
  return contentLocalePath("/vibehub-skill", locale);
}

export function labPath(locale: unknown = DEFAULT_LOCALE): string {
  return contentLocalePath("/vibehub-skill/lab", locale);
}

export function practicePath(locale: unknown = DEFAULT_LOCALE): string {
  return contentLocalePath("/practice", locale);
}

export function antiAiFlavorPath(locale: unknown = DEFAULT_LOCALE): string {
  return contentLocalePath("/anti-ai-flavor", locale);
}

export function favoritesPath(locale: unknown = DEFAULT_LOCALE): string {
  return contentLocalePath("/favorites", locale);
}

export function changelogPath(locale: unknown = DEFAULT_LOCALE): string {
  return contentLocalePath("/changelog", locale);
}

/** Static project and resource atlas mounted next to the generated VibeHub app. */
export function projectsPath(locale: unknown = DEFAULT_LOCALE): string {
  return `${withLocale("/projects", locale).replace(/\/+$/, "")}/`;
}

/** Macro zh from pathname, or null if not a list URL. */
export function macroZhFromPathname(pathname: string): string | null {
  const { pathname: unprefixed } = stripLocalePrefix(stripBasePath(pathname));
  const segments = String(unprefixed || "")
    .split("/")
    .filter(Boolean);
  if (segments.length === 0) return macroZhFromId(DEFAULT_MACRO_ID);
  const macroId = segments[1];
  if (segments[0] === "topics" && isMacroId(macroId)) return macroZhFromId(macroId);
  return null;
}
