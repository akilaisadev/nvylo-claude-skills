---
name: nvylo-web-frontend
description: >-
  Production web frontend engineering for React, Next.js App Router, Angular,
  TypeScript, Core Web Vitals performance, component composition, and i18n.
  Use when building, optimizing, or refactoring modern web applications.
---

# NVYLO Web Frontend Engineering

Ship fast, type-safe, maintainable web applications with zero waterfall fetches or prop-drilling sprawl.

## React & Next.js Best Practices

1. **Eliminate Async Waterfalls**:
   - Parallelize independent fetches with `Promise.all` or React Server Component streaming (`<Suspense>` boundaries).
   - Keep Server Components (`RSC`) as the default for data loading; push `"use client"` down to the smallest interactive leaf nodes.
2. **Clean Component Composition**:
   - Avoid monolithic components driven by 12 boolean props (`isCompact`, `withFooter`, `showBadge`). Use compound components, slots (`children`), and explicit variants.
   - Derive state during render rather than syncing redundant state inside `useEffect`.
3. **Strict TypeScript Discipline**:
   - Zero `any` leaks at API/form boundaries; parse untrusted JSON/searchParams with schemas (e.g., Zod / Valibot).

## Web Performance & Core Web Vitals

- **LCP <= 2.5s**: Preload hero image/font, avoid client-side fetch waterfalls for above-the-fold content, size images explicitly (`width`/`height`, modern formats, responsive `srcset`).
- **INP <= 200ms**: Defer heavy third-party scripts, avoid large synchronous state work on keystrokes, debounce/virtualize large tables/lists.
- **CLS <= 0.1**: Reserve dimensions for images, skeletons, ads, and dynamic banners.
- **Bundle Hygiene**: Audit dynamic `import()` boundaries for heavy charting/editor/PDF libraries; verify tree-shaking.

## Internationalization (i18n)

- Never concatenate translated fragments or hardcode plural logic; use ICU MessageFormat / CLDR plural rules.
- Extract all user-facing strings, format dates/numbers/currencies with `Intl`, and test pseudo-locales / RTL layouts before shipping.
