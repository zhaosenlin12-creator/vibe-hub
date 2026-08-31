---
type: web_source
source_url: "https://vibe-hub.org/en/topics/technology"
title: "Tech Stack Terms for Vibe Coding"
language: en
category: "topics"
engine: scrapling
fetched_at: 2026-08-31T06:55:16+00:00
---
Frontend137Backend39Product17Tech Stack26AI37Git12Design Styles24Favorites0

Developer Tools6 entries

[### Terminal](/en/terminal)

AI gave me a command to run, but I don't know what it will do. Is it safe to run?

[### Browser DevTools](/en/browser-devtools)

Clicking Save does not update the page. Use browser developer tools to find the evidence instead of guessing from the screen.

[### npm](/en/npm)

AI told me to install dependencies, and one command downloaded a ton of stuff. What's going on?

[### Build](/en/build)

Build this commit into a deployable front-end artifact and retain a version identifier; do not treat “build succeeded” as being live.

[### CI](/en/ci)

For every PR or merge, automatically run lint, build, and key tests, with results shown on the pull request.

[### Lint](/en/lint)

Use lint to flag unused variables and unhandled promises first, but do not say a passing lint means the button really works.

Testing11 entries

[### Acceptance Criteria](/en/acceptance-criteria)

Write clear acceptance criteria for the itinerary feature: saving shows the trip, refresh keeps it, and invalid dates explain how to fix them.

[### Test Case](/en/test-case)

Write a failed-login test case so another person can use the same account and steps and see the same result.

[### Unit Test](/en/unit-test)

Add unit tests for price calculation: 100 gets 20 off, 99 does not, and external payment must not participate.

[### Integration Test](/en/integration-test)

Test that submitting a registration form sends correct fields, the API saves them, and the page shows server errors.

[### End-to-End Test](/en/e2e-test)

Like a real user, create an itinerary from the travel home page, save it, reopen it, and confirm the confirmation page shows that same trip.

[### Smoke Test](/en/smoke-test)

After a new version reaches testing, first check that home opens, login works, and the core API responds; if one fails, do not start full regression.

[### Regression Test](/en/regression-test)

After changing tax rules, rerun payment, coupons, and order confirmation as well as the new rule to ensure working checkout was not broken.

[### Test Coverage](/en/test-coverage)

Do not only report “90% coverage”; also show whether the high-risk path combining payment failure and a coupon was actually tested.

[### Test Double](/en/test-double)

When testing an order failure message, use a controllable payment test double that returns “payment rejected” instead of depending on the real payment service every time.

[### Test Data and Fixture](/en/test-fixture)

Prepare fixed user and product data for the order test, and create it before every run and clean it after so the next run starts identically.

[### Flaky Test](/en/flaky-test)

Run the same commit five times: it sometimes passes and sometimes times out. Check waiting conditions and shared accounts first; do not hide red with endless retries.

Tech Stack1 entries

[### Tech Stack](/en/tech-stack)

When someone asks what tech stack I use, what am I supposed to say?

Programming Languages3 entries

[### JavaScript](/en/javascript)

What language makes the interactive parts of a webpage move and respond?

[### TypeScript](/en/typescript)

I've heard there's a stricter version of JavaScript that catches mistakes early. What is it?

[### Python](/en/python)

What's the language everyone recommends for automating spreadsheets and files with a script?

Frontend Frameworks3 entries

[### React](/en/react)

People keep saying to use React for websites. What's better about it than writing the page directly?

[### Vue](/en/vue)

Is Vue really friendlier for beginners, and how is it different from React?

[### Next.js](/en/nextjs)

Is there a framework for building a full React site with routing and SEO?

CSS & Components2 entries

[### Tailwind CSS](/en/tailwind-css)

Do I really have to open a separate CSS file for every style change? Can I adjust styles right where I write the markup?

[### shadcn/ui](/en/shadcn-ui)

Is there a set of good-looking components I can copy into my project and customize?
