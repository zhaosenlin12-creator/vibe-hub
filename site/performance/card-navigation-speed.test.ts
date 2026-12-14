import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import path from "node:path";
import test, { type TestContext } from "node:test";
import { fileURLToPath } from "node:url";
import { createPreloadedComponent } from "../features/detail/preloaded-component.ts";
import {
  HOVER_PREFETCH_DELAY_MS,
  shouldSkipSpeculativePrefetch,
} from "../features/catalog/intent-prefetch.ts";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");

function readRepoFile(relativePath: string): string {
  return readFileSync(path.join(root, relativePath), "utf8");
}

function replaceGlobal(t: TestContext, name: string, value: unknown) {
  const previous = Object.getOwnPropertyDescriptor(globalThis, name);
  Object.defineProperty(globalThis, name, { configurable: true, writable: true, value });
  t.after(() => {
    if (previous) Object.defineProperty(globalThis, name, previous);
    else Reflect.deleteProperty(globalThis, name);
  });
}

test("createPreloadedComponent deduplicates concurrent loads, retries failures, and resolves synchronously once ready", async () => {
  let attempts = 0;
  let shouldFail = true;
  const FakeView = (props: { label: string }) => props.label as unknown as null;

  const resource = createPreloadedComponent<{ label: string }>(async () => {
    attempts += 1;
    if (shouldFail) throw new Error("network blip");
    return { default: FakeView };
  });

  assert.equal(resource.isReady(), false);
  assert.equal(resource.getModule(), null);

  const firstAttempt = Promise.allSettled([resource.preload(), resource.preload()]);
  const outcomes = await firstAttempt;
  assert.equal(attempts, 1, "concurrent preload calls must share one in-flight promise");
  assert.ok(outcomes.every((result) => result.status === "rejected"));
  assert.equal(resource.isReady(), false);

  shouldFail = false;
  const [compA, compB] = await Promise.all([resource.preload(), resource.preload()]);
  assert.equal(attempts, 2, "failed preload must be retryable");
  assert.strictEqual(compA, FakeView);
  assert.strictEqual(compB, FakeView);
  assert.equal(resource.isReady(), true);
  assert.strictEqual(resource.getModule()?.default, FakeView);

  const renderComponent = resource.Component as (props: { label: string }) => {
    type: unknown;
    props: unknown;
  };
  const element = renderComponent({ label: "ready" });
  assert.strictEqual(element.type, FakeView);
  assert.deepEqual(element.props, { label: "ready" });
});

test("subscribeClientEntry notifies only listeners for the hydrated entry id", async () => {
  const clientCatalog = (await import(
    `../catalog/client-catalog.ts?entry-sub-test=${Date.now()}`
  )) as typeof import("../catalog/client-catalog.ts");
  const { isClientEntryHydrated, seedClientEntryDetail, subscribeClientEntry } = clientCatalog;

  let buttonNotified = 0;
  let modalNotified = 0;
  const unsubButton = subscribeClientEntry("button", () => {
    buttonNotified += 1;
  });
  const unsubModal = subscribeClientEntry("modal", () => {
    modalNotified += 1;
  });

  try {
    assert.equal(isClientEntryHydrated("button"), false);
    seedClientEntryDetail({ id: "button", scenes: ["unit-test"] });
    assert.equal(isClientEntryHydrated("button"), true);
    assert.equal(buttonNotified, 1);
    assert.equal(modalNotified, 0, "hydrating button must not wake modal listeners");
  } finally {
    unsubButton();
    unsubModal();
  }
});

test("shouldSkipSpeculativePrefetch respects Save-Data and 2G connections", (t) => {
  replaceGlobal(t, "navigator", { connection: { saveData: true, effectiveType: "4g" } });
  assert.equal(shouldSkipSpeculativePrefetch(), true);

  replaceGlobal(t, "navigator", { connection: { saveData: false, effectiveType: "2g" } });
  assert.equal(shouldSkipSpeculativePrefetch(), true);

  replaceGlobal(t, "navigator", { connection: { saveData: false, effectiveType: "slow-2g" } });
  assert.equal(shouldSkipSpeculativePrefetch(), true);

  replaceGlobal(t, "navigator", { connection: { saveData: false, effectiveType: "4g" } });
  assert.equal(shouldSkipSpeculativePrefetch(), false);

  replaceGlobal(t, "navigator", {});
  assert.equal(shouldSkipSpeculativePrefetch(), false);
  assert.ok(HOVER_PREFETCH_DELAY_MS > 0 && HOVER_PREFETCH_DELAY_MS <= 60);
});

test("navigation performance guardrails remain intact across warmup, pointerdown, audio, and head observer", () => {
  const detailResources = readRepoFile("site/features/detail/detail-resources.tsx");
  for (const loader of ["standard", "lesson", "special", "flow"]) {
    assert.match(
      detailResources,
      new RegExp(`detailChunkLoaders\\.${loader}\\(\\)`),
      `warmSharedDetailChunks must warm detailChunkLoaders.${loader}`,
    );
  }

  const warmup = readRepoFile("site/features/shell/use-route-warmup.ts");
  assert.match(warmup, /warmSharedDetailChunks\(\)/);

  const catalogUi = readRepoFile("site/features/catalog/catalog-ui.tsx");
  assert.match(
    catalogUi,
    /onPointerDown=/,
    "CatalogCard must trigger immediate prefetch on pointerdown",
  );
  assert.match(catalogUi, /HOVER_PREFETCH_DELAY_MS/);

  const pronunciation = readRepoFile("site/pronunciation-button.tsx");
  assert.match(
    pronunciation,
    /onPointerEnter=\{ensureAudio\}/,
    "PronunciationButton should defer MP3 network download until hover/focus/click",
  );

  const clientHead = readRepoFile("site/features/shell/client-head.ts");
  assert.doesNotMatch(
    clientHead,
    /clientHeadObserver\.observe\(document\.documentElement/,
    "client-head observer must not watch subtree characterData on the entire documentElement",
  );
});

test("site navigation renders the project library link during the first React render", () => {
  const navigation = readRepoFile("site/features/shell/site-navigation.tsx");
  const termsIndex = navigation.indexOf("onGoTermsPage()");
  const projectsIndex = navigation.indexOf("projectsPath(locale)");
  const practiceIndex = navigation.indexOf("onGoPracticePage()");

  assert.ok(termsIndex >= 0, "terms navigation item must exist");
  assert.ok(projectsIndex > termsIndex, "projects must follow terms");
  assert.ok(practiceIndex > projectsIndex, "practice must follow projects");
  assert.match(
    navigation,
    /data-vibehub-project-library-link/,
    "the projects link must remain stable across hydration",
  );
});

test("client-side navigation writes canonical trailing-slash URLs", () => {
  const navigationHelpers = readRepoFile("site/features/shell/navigation-helpers.ts");
  assert.match(
    navigationHelpers,
    /const canonicalPathname = pathname\.endsWith\("\/"\) \? pathname : `\$\{pathname\}\/`;/,
    "refreshing a client-side route must resolve to the same static directory URL",
  );
});

test("404 sample links use locale-aware routes and disable speculative prefetch", () => {
  const rootNotFound = readRepoFile("app/not-found.tsx");
  assert.match(rootNotFound, /entryPath\("button", "zh"\)/);
  assert.doesNotMatch(rootNotFound, /href="\/button"/);
  for (const file of [
    "app/not-found.tsx",
    "app/[locale]/not-found.tsx",
    "app/global-not-found.tsx",
  ]) {
    const source = readRepoFile(file);
    assert.match(source, /prefetch=\{false\}/, `${file} must not prefetch from a 404 route`);
  }
});
