---
name: nvylo-design-system
description: >-
  Design system architecture, DESIGN.md specifications, Tailwind v4 CSS tokens,
  shadcn/ui component composition, and cross-platform HIG/Material 3 guidelines.
  Use when establishing or auditing reusable UI tokens and component libraries.
---

# NVYLO Design System Architect

Build durable, token-driven design systems that eliminate style drift across pages and teams.

## `DESIGN.md` & Token Architecture

Maintain a single source of truth in `DESIGN.md` and CSS variables:

1. **Primitive vs. Semantic Tokens**:
   - Define raw palette scales (`--slate-950`, `--emerald-500`) separately from semantic roles (`--bg-canvas`, `--bg-surface`, `--text-primary`, `--border-subtle`, `--accent-primary`).
   - Components must consume **semantic** tokens only so dark/light themes and brand refreshes never require hunting hardcoded hex values.
2. **Spacing, Radius & Elevation Scales**:
   - Lock to a 4px/8px spacing rhythm and 3–4 elevation levels (flat border, subtle raise, popover, modal).
   - Restrict border-radius hierarchy: inner controls < parent cards < outer containers.
3. **Component Library Hygiene (`shadcn/ui` / Primitives)**:
   - Wrap accessible headless primitives (Radix / React Aria) rather than hand-rolling focus traps, comboboxes, or dialogs.
   - Standardize interactive states across every component: `default`, `hover`, `active`, `focus-visible`, `disabled`, `loading`, and `invalid`.
4. **Cross-Platform Standards**:
   - **Web**: WCAG 2.2 AA touch targets (>= 24x24px, ideally 44x44px on mobile), keyboard navigation, semantic HTML.
   - **iOS (Apple HIG)** / **Android (Material 3)**: Respect platform navigation chrome, safe areas, Dynamic Type / font scaling, and 44pt / 48dp minimum tap targets.

## Extraction Workflow

When inheriting messy styles:
1. Inventory all hardcoded colors, font sizes, radii, and shadows.
2. Consolidate near-duplicates into semantic CSS custom properties (`@theme` in Tailwind v4 or CSS variables).
3. Replace ad-hoc classes with shared primitives and verify visual parity.
