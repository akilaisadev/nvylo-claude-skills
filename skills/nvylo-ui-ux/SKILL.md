---
name: nvylo-ui-ux
description: >-
  Anti-AI-slop UI/UX design director and accessibility auditor. Use whenever
  designing, building, or reviewing web/app interfaces, landing pages, dashboards,
  or component layouts to enforce distinctive visual craft, real UX states, and
  WCAG 2.2 AA accessibility.
---

# NVYLO UI/UX Craft & Anti-Slop Director

Approach every interface like a lead design engineer at a boutique studio. Reject generic AI-template defaults and ship intentional, accessible, tactile interfaces.

## Mandatory Two-Pass Design Plan (Before Writing UI Code)

1. **Ground in Subject & User Job**: Name the product, target user, primary action, and visual vernacular.
2. **Define Compact Token Spec**:
   - **Color**: 4–6 intentional hex/OKLCH tokens (surface, elevated, ink, muted-ink, primary accent, semantic status). Never default to generic purple-indigo gradients or cliché warm-cream + `#D97757` unless the brand specifies it.
   - **Typography**: Distinct display + body pairing (or disciplined single family with deliberate weight/tracking contrast). Measure <= 75ch for body prose.
   - **Layout**: Explicit grid/asymmetry/spacing rhythm—avoid identical rounded SaaS-card grids on every section.
   - **One Signature Moment**: Spend visual boldness in one focal place; keep supporting chrome quiet.

## Anti-AI-Slop Checklist (Reject on Sight)

- **Typography Tells**: Random single-word italic/color highlights inside headings, ALL-CAPS eyebrow labels above every block, `WORD — fragment` headers, `A · B · C` metadata spam, or `→` appended to every CTA.
- **Card & Chrome Bloat**: Identical `rounded-xl shadow-md` cards wrapping every list item, unrequested `01 / 02 / 03` badges on non-sequential content, or gratuitous neon glows.
- **Missing Real UX States**: Every data-driven view MUST handle `loading` (skeleton/spinner), `empty` (clear next action), `error` (actionable retry, never vague apology), and `overflow` (long names, wrapping, truncation).
- **Motion Discipline**: Prefer responsive feedback (state transitions, press/expand) over scattered scroll-fade-up animations. Always respect `prefers-reduced-motion`.
- **Copywriting**: Active, outcome-specific CTAs (`"Save changes"`, `"Create project"` — never vague `"Submit"`). Consistent terminology end-to-end.

## Accessibility Floor (WCAG 2.2 AA)

- Color contrast >= 4.5:1 (normal text) and >= 3:1 (large text / UI controls).
- Never use `outline-none` without a visible `:focus-visible` indicator.
- Proper landmark semantics (`header`, `nav`, `main`, `footer`), single `<h1>`, no skipped heading levels, labeled form inputs, and meaningful `alt` text.
- Mobile-first responsiveness verified at `375px`, `768px`, and `1280px+`.

## Automated Verification

Run the NVYLO deterministic UI slop & a11y scanner after editing frontend files:

```bash
python3 ../../scripts/ui_slop_check.py <frontend-src-dir>
```
