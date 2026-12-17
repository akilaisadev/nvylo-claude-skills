# NVYLO Skills — Centralized Software Engineering Skill Studio

**NVYLO** is a centralized, multi-agent software engineering skills company. It synthesizes the strongest patterns from the open Agent Skills ecosystem (`anthropics/skills`, `obra/superpowers`, `mattpocock/skills`, `trailofbits/skills`, `vercel-labs/agent-skills`, `hashicorp/skills`, `supabase/agent-skills`, `nextlevelbuilder/ui-ux-pro-max-skill`, `pbakaus/impeccable`, `alirezarezvani/claude-skills`, `getsentry/skills`, `ollygarden/opentelemetry-agent-skills`, `expo/skills`, and `qaskills.sh`) into **17 cohesive, high-rigor NVYLO skills** backed by deterministic validation, security scanning, and UI quality scripts.

## Why NVYLO Is Better Than Raw Skill Packs

1. **Zero Contradictions, One SDLC**: Instead of installing 100 disconnected skills that fight each other in context, NVYLO exposes one master director (`nvylo`) and 16 specialized division sub-skills that share uniform quality gates.
2. **Hard Engineering Gates**:
   - **Spec Gate (`nvylo-grill`)**: Ambiguous branches are resolved before code starts.
   - **TDD Iron Law (`nvylo-tdd`)**: No production code without a failing test watched fail first.
   - **Zero-Slop UI Gate (`nvylo-ui-ux`)**: Real design tokens, empty/loading/error states, WCAG 2.2 AA contrast, plus a deterministic static scanner (`scripts/ui_slop_check.py`).
   - **AppSec & Supply-Chain Gate (`nvylo-appsec`)**: Differential security checks + third-party skill injection scanner (`scripts/skill_security_scan.py`).
   - **Evidence Gate (`nvylo-verify-gate`)**: Never claim "done" or "passing" without fresh observed command output after the final edit.
3. **Multi-Agent Native**: Uses the open `SKILL.md` standard compatible with **Claude Code**, **Antigravity**, **Codex**, **Cursor**, **Gemini CLI**, and **OpenCode**.

## SDLC Routing Architecture

```mermaid
flowchart LR
  U["User Request"] --> N["nvylo (Director)"]
  N --> G["nvylo-grill / nvylo-architect"]
  G --> D["nvylo-ui-ux / nvylo-design-system"]
  G --> B["nvylo-web-frontend / nvylo-backend-api / nvylo-database / nvylo-mobile"]
  D --> T["nvylo-tdd / nvylo-e2e-qa"]
  B --> T
  T --> S["nvylo-appsec / nvylo-review-git"]
  S --> O["nvylo-devops-infra / nvylo-observability-sre"]
  O --> V["nvylo-verify-gate"]
```

## Skill Suites (17 Skills)

| Division | Skill | Focus |
|---|---|---|
| **Orchestrator** | [`nvylo`](skills/nvylo/SKILL.md) | Master SDLC director, sub-skill router, and cross-cutting gate enforcer |
| **Strategy & Arch** | [`nvylo-grill`](skills/nvylo-grill/SKILL.md) | Relentless spec interrogation, decision-tree resolution, `GLOSSARY.md` & ADRs |
| **Strategy & Arch** | [`nvylo-architect`](skills/nvylo-architect/SKILL.md) | System design, domain modeling, API contracts, and phased execution plans |
| **UI / UX & Design** | [`nvylo-ui-ux`](skills/nvylo-ui-ux/SKILL.md) | Anti-AI-slop design craft, typography, motion, states, WCAG 2.2 AA accessibility |
| **UI / UX & Design** | [`nvylo-design-system`](skills/nvylo-design-system/SKILL.md) | `DESIGN.md` tokens, Tailwind v4, `shadcn/ui`, Apple HIG / Material 3 rules |
| **Web & Frontend** | [`nvylo-web-frontend`](skills/nvylo-web-frontend/SKILL.md) | React/Next.js App Router, composition patterns, Core Web Vitals, i18n |
| **Backend & APIs** | [`nvylo-backend-api`](skills/nvylo-backend-api/SKILL.md) | REST/OpenAPI, GraphQL, FastAPI/NestJS/Edge Workers, Auth, Stripe webhooks |
| **Databases & Data** | [`nvylo-database`](skills/nvylo-database/SKILL.md) | Postgres schemas, RLS, zero-downtime migrations, `EXPLAIN` tuning, data audits |
| **QA & Testing** | [`nvylo-tdd`](skills/nvylo-tdd/SKILL.md) | Red-Green-Refactor TDD, pairwise matrices, property-based testing |
| **QA & Testing** | [`nvylo-e2e-qa`](skills/nvylo-e2e-qa/SKILL.md) | Playwright E2E, Page Object Model, headless browser checks, flaky-test quarantine |
| **DevOps & Cloud** | [`nvylo-devops-infra`](skills/nvylo-devops-infra/SKILL.md) | Docker, worktree Compose, CI/CD pipelines, Kubernetes/Helm, Terraform + `.tftest` |
| **SRE & Observability** | [`nvylo-observability-sre`](skills/nvylo-observability-sre/SKILL.md) | OpenTelemetry, Sentry triage, SLOs/error budgets, incidents, profiling, FinOps |
| **Security & AppSec** | [`nvylo-appsec`](skills/nvylo-appsec/SKILL.md) | Threat maps, OWASP hardening, SAST/Semgrep, diff security review, supply chain |
| **Debug & Review** | [`nvylo-debug`](skills/nvylo-debug/SKILL.md) | 4-phase hypothesis-driven root-cause debugging before any fix |
| **Debug & Review** | [`nvylo-review-git`](skills/nvylo-review-git/SKILL.md) | Two-stage spec+quality review, worktrees, atomic secret-safe commits |
| **Mobile** | [`nvylo-mobile`](skills/nvylo-mobile/SKILL.md) | Expo / React Native / Flutter native UI, 60fps bridge perf, store release gates |
| **Meta & Gate** | [`nvylo-verify-gate`](skills/nvylo-verify-gate/SKILL.md) | Pre-completion proof-of-execution gate + NVYLO skill factory |

## Quick Install (From Anywhere)

### Option 1: Claude Code Plugin Marketplace (Recommended)

Run inside Claude Code:

```bash
/plugin marketplace add akilaisadev/nvylo-skills
/plugin install nvylo-core@nvylo-skills
```

Or install only a focused bundle:

```bash
/plugin install nvylo-product-ui@nvylo-skills
/plugin install nvylo-qa-devops-sec@nvylo-skills
```

### Option 2: Universal Skills CLI (`skills.sh`)

Works with Claude Code, Antigravity, Cursor, Codex, Gemini CLI, and OpenCode:

```bash
npx skills add akilaisadev/nvylo-skills
```

### Option 3: One-Command Shell Installer (Linux / macOS)

```bash
# Install all 17 NVYLO skills into Claude Code (~/.claude/skills)
curl -fsSL https://raw.githubusercontent.com/akilaisadev/nvylo-skills/main/install.sh | bash

# Or target Antigravity (~/.gemini/config/skills) or Codex (~/.codex/skills)
curl -fsSL https://raw.githubusercontent.com/akilaisadev/nvylo-skills/main/install.sh | bash -s -- --target antigravity
curl -fsSL https://raw.githubusercontent.com/akilaisadev/nvylo-skills/main/install.sh | bash -s -- --target codex
```

### Local Validation & Scanners

```bash
python3 scripts/validate_skills.py
python3 scripts/ui_slop_check.py /path/to/frontend/src
python3 scripts/skill_security_scan.py /path/to/untrusted/SKILL.md
```
