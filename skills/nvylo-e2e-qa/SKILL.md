---
name: nvylo-e2e-qa
description: >-
  End-to-end QA automation with Playwright, headless browser verification, Page
  Object Model (POM), API contract test suites, visual/a11y checks, and flaky test
  quarantine. Use when verifying live web apps, user journeys, or API suites.
---

# NVYLO End-to-End QA & Browser Verification

Verify real user flows against a running application—unit tests alone do not prove the app works in a real browser.

## Playwright & Browser Verification Rules

1. **Resilient Locators Only**:
   - Prefer user-facing locators in order: `getByRole`, `getByLabel`, `getByPlaceholder`, `getByText`, then `getByTestId`.
   - Never rely on brittle CSS class chains or deep XPath selectors.
2. **Zero Arbitrary Sleeps**:
   - Never write `waitForTimeout(2000)`. Use web-first auto-retrying assertions (`await expect(locator).toBeVisible()`) and network/state readiness checks.
3. **Page Object Model (POM) & Isolation**:
   - Keep selectors and multi-step page actions inside dedicated POM classes; keep assertions in spec files.
   - Each test must create its own isolated test data / storage state so specs run safely in parallel.
4. **Live Visual & Console Inspection**:
   - Capture console errors, uncaught `pageerror`s, and HTTP `>= 500` responses—fail the test if unexpected runtime errors occur.
   - Verify desktop (`1280x800`) and mobile (`375x812`) viewports plus keyboard-only tab navigation on critical flows.

## API Test Suite & Flaky Test Quarantine

- **API Suites**: Cover happy path, boundary payloads, malformed types (`400`/`422`), unauthenticated (`401`), unauthorized cross-tenant access (`403` IDOR check), and idempotent retries (`409` / safe replay).
- **Flaky Test Quarantine**: When a test flakes, reproduce with `--repeat-each=10`, identify the race (shared DB row, clock/timezone, animation timing, unawaited request), fix the root cause, and never leave silent retries hiding races.
