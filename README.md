<div align="center">

<img src="assets/nvylo-banner.png" alt="NVYLO Claude Code Skills Banner" width="100%" />

# NVYLO — Production Claude Code & Agent Skills

**One centralized Software Engineering skill suite for Claude Code, Cursor, Codex, Antigravity, Gemini CLI & OpenCode.**  
*17 gate-enforced engineering skills + zero-dependency Python scanners covering Specs, UI/UX, Web, Backend, Postgres, TDD, Playwright QA, DevOps, SRE, AppSec & Mobile.*

[![GitHub stars](https://img.shields.io/github/stars/akilaisadev/nvylo-claude-skills?style=for-the-badge&color=yellow)](https://github.com/akilaisadev/nvylo-claude-skills/stargazers)
[![Skills](https://img.shields.io/badge/Skills-17_Suites-6366f1?style=for-the-badge)](#the-17-nvylo-engineering-skills)
[![SDLC Coverage](https://img.shields.io/badge/SDLC-100%2B_Workflows-10b981?style=for-the-badge)](CATALOG.md)
[![Zero Dependencies](https://img.shields.io/badge/Scanners-Stdlib_Python-f59e0b?style=for-the-badge)](#built-in-deterministic-scanners)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)

[**Install in 10 Seconds**](#install-in-10-seconds) · [**Why NVYLO**](#why-nvylo-vs-random-skill-packs) · [**17 Skills**](#the-17-nvylo-engineering-skills) · [**Built-In Scanners**](#built-in-deterministic-scanners) · [**100-Skill Lineage**](CATALOG.md)

</div>

---

## Install in 10 Seconds

### Claude Code Plugin Marketplace (Recommended)
Run inside Claude Code:
```bash
/plugin marketplace add akilaisadev/nvylo-claude-skills
/plugin install nvylo-core@nvylo-claude-skills
```
Or install a focused bundle:
```bash
/plugin install nvylo-product-ui@nvylo-claude-skills      # UI/UX + Design Systems + Web Frontend
/plugin install nvylo-qa-devops-sec@nvylo-claude-skills   # TDD + Playwright QA + DevOps + SRE + AppSec
```

### Universal Skills CLI (`skills.sh` — Claude Code, Cursor, Codex, Gemini CLI, OpenCode)
```bash
npx skills add akilaisadev/nvylo-claude-skills
```

### One-Line Shell Installer (Linux / macOS, No Node Required)
```bash
# Claude Code (~/.claude/skills)
curl -fsSL https://raw.githubusercontent.com/akilaisadev/nvylo-claude-skills/main/install.sh | bash

# Google Antigravity (~/.gemini/config/skills)
curl -fsSL https://raw.githubusercontent.com/akilaisadev/nvylo-claude-skills/main/install.sh | bash -s -- --target antigravity

# OpenAI Codex (~/.codex/skills)
curl -fsSL https://raw.githubusercontent.com/akilaisadev/nvylo-claude-skills/main/install.sh | bash -s -- --target codex
```

---

## Why NVYLO vs. Random Skill Packs

Most awesome lists leave you with 50 disconnected `SKILL.md` files that contradict each other and bloat your context window. **NVYLO** consolidates the strongest engineering workflows from `anthropics/skills`, `obra/superpowers`, `mattpocock/skills`, `trailofbits/skills`, `vercel-labs/agent-skills`, `hashicorp/skills`, `supabase/agent-skills`, `nextlevelbuilder/ui-ux-pro-max-skill`, `pbakaus/impeccable`, `getsentry/skills`, `alirezarezvani/claude-skills`, and `qaskills.sh` into **one non-overlapping SDLC system**.

| Without NVYLO | With NVYLO |
|---|---|
| Agent starts coding on vague requirements | **`nvylo-grill`** resolves every decision branch before code starts |
| Generic "AI slop" cards, gradients, and missing error states | **`nvylo-ui-ux`** + **`ui_slop_check.py`** enforce design tokens, states & WCAG 2.2 AA |
| Tests written after code (or mocked into passing) | **`nvylo-tdd`** enforces strict Red-Green-Refactor (no code without a failing test) |
| Guesswork debugging patches symptoms | **`nvylo-debug`** enforces 4-phase root-cause tracing + 3-strike escalation |
| Subtle IDOR, SQLi, or prompt-injected skills slip in | **`nvylo-appsec`** + **`skill_security_scan.py`** audit diffs & third-party `SKILL.md`s |
| Agent claims "done" without running checks | **`nvylo-verify-gate`** blocks completion claims without fresh exit-0 output |

---

## End-to-End SDLC Workflow

```mermaid
flowchart LR
  U["Feature / Bug / Idea"] --> N["nvylo (Director)"]
  N --> G["nvylo-grill -> nvylo-architect"]
  G --> D["nvylo-design-system -> nvylo-ui-ux"]
  G --> B["nvylo-web-frontend / nvylo-backend-api / nvylo-database / nvylo-mobile"]
  D --> T["nvylo-tdd -> nvylo-e2e-qa"]
  B --> T
  T --> S["nvylo-appsec -> nvylo-review-git"]
  S --> O["nvylo-devops-infra -> nvylo-observability-sre"]
  O --> V["nvylo-verify-gate"]
```

---

## The 17 NVYLO Engineering Skills

| Division | Skill | What It Does |
|---|---|---|
| **Director** | [`nvylo`](skills/nvylo/SKILL.md) | Master SDLC router and cross-cutting quality gate enforcer |
| **Specs & Strategy** | [`nvylo-grill`](skills/nvylo-grill/SKILL.md) | Relentless spec interrogation, decision-tree resolution, `GLOSSARY.md` |
| **Architecture** | [`nvylo-architect`](skills/nvylo-architect/SKILL.md) | Domain modeling, ADRs, vertical-slice plans, legacy strangler-fig migration |
| **UI / UX Craft** | [`nvylo-ui-ux`](skills/nvylo-ui-ux/SKILL.md) | Anti-AI-slop design director, typography, motion, edge states, WCAG 2.2 AA |
| **Design Systems** | [`nvylo-design-system`](skills/nvylo-design-system/SKILL.md) | `DESIGN.md` semantic tokens, Tailwind v4, `shadcn/ui`, Apple HIG / Material 3 |
| **Web Frontend** | [`nvylo-web-frontend`](skills/nvylo-web-frontend/SKILL.md) | React, Next.js App Router, composition patterns, Core Web Vitals, i18n |
| **Backend & APIs** | [`nvylo-backend-api`](skills/nvylo-backend-api/SKILL.md) | REST/OpenAPI, GraphQL, FastAPI/NestJS/Workers, Better Auth, Stripe webhooks |
| **Databases** | [`nvylo-database`](skills/nvylo-database/SKILL.md) | Postgres schemas, RLS, zero-downtime migrations, `EXPLAIN` tuning, ClickHouse |
| **QA & TDD** | [`nvylo-tdd`](skills/nvylo-tdd/SKILL.md) | Red-Green-Refactor TDD, pairwise PICT matrices, property-based testing |
| **Browser & API QA** | [`nvylo-e2e-qa`](skills/nvylo-e2e-qa/SKILL.md) | Playwright E2E, Page Object Model, API contract suites, flaky test quarantine |
| **DevOps & Cloud** | [`nvylo-devops-infra`](skills/nvylo-devops-infra/SKILL.md) | Multi-stage Docker, worktree Compose, CI/CD, Kubernetes/Helm, Terraform `.tftest` |
| **SRE & Observability** | [`nvylo-observability-sre`](skills/nvylo-observability-sre/SKILL.md) | OpenTelemetry, Sentry triage, SLO burn-rate alerts, incidents, FinOps |
| **Security & AppSec** | [`nvylo-appsec`](skills/nvylo-appsec/SKILL.md) | Threat modeling, OWASP/IDOR checks, Semgrep/SAST, supply-chain & skill auditing |
| **Debugging** | [`nvylo-debug`](skills/nvylo-debug/SKILL.md) | 4-phase backward dataflow root-cause debugging before any edit |
| **Code Review & Git** | [`nvylo-review-git`](skills/nvylo-review-git/SKILL.md) | Two-stage spec+quality PR review, git worktrees, secret-safe atomic commits |
| **Mobile** | [`nvylo-mobile`](skills/nvylo-mobile/SKILL.md) | Expo / React Native / Flutter native UI, 60fps perf, iOS/Android store gates |
| **Verification Gate** | [`nvylo-verify-gate`](skills/nvylo-verify-gate/SKILL.md) | Mandatory fresh-proof completion gate + NVYLO skill factory |

See [CATALOG.md](CATALOG.md) for the full mapping across 100+ ecosystem capabilities.

---

## Built-In Deterministic Scanners

Every scanner uses **Python 3 standard library only** (zero `pip install`):

```bash
# Validate all SKILL.md frontmatter, links, skills.json, and marketplace.json
python3 scripts/validate_skills.py

# Scan frontend HTML/JSX/TSX/Astro/Vue/Svelte/CSS for UI slop & accessibility bugs
python3 scripts/ui_slop_check.py path/to/src

# Security-lint any external SKILL.md for prompt injection or unsafe shell patterns
python3 scripts/skill_security_scan.py path/to/untrusted/SKILL.md
```

---

## Multi-Agent Compatibility

Follows the open [`agentskills.io`](https://agentskills.io) `SKILL.md` standard and works out of the box with:

- **Claude Code** (`/plugin marketplace add akilaisadev/nvylo-claude-skills` or `~/.claude/skills/`)
- **Google Antigravity** (`~/.gemini/config/skills/` or `.agents/skills/`)
- **Cursor / Codex CLI / Gemini CLI / OpenCode** (`npx skills add akilaisadev/nvylo-claude-skills`)

---

## FAQ

**How does NVYLO avoid bloating Claude's context window?**  
Each skill uses progressive disclosure: only the short YAML `name` and `description` load up front, and the full `SKILL.md` loads only when triggered for that domain.

**Can I install only UI/UX or QA skills instead of all 17?**  
Yes. Install `nvylo-product-ui@nvylo-claude-skills` or `nvylo-qa-devops-sec@nvylo-claude-skills` via Claude Code plugins, or pass `--skill nvylo-ui-ux` to `scripts/nvylo_install.py`.

**How do I verify third-party Claude skills are safe?**  
Run `python3 scripts/skill_security_scan.py path/to/SKILL.md` to scan for prompt injection, hidden HTML instructions, remote pipe-to-shell commands, and credential access before installing.

---

## Contributing & Starring

Pull requests for new division skills, language/framework references, and deterministic scanner rules are welcome—run `python3 scripts/validate_skills.py` and `python3 scripts/skill_security_scan.py skills` before opening a PR.

If **NVYLO** upgraded your Claude Code workflow, drop a **Star** on [`akilaisadev/nvylo-claude-skills`](https://github.com/akilaisadev/nvylo-claude-skills) so more engineers can find it.
