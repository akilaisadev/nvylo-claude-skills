---
name: nvylo-devops-infra
description: >-
  DevOps, CI/CD pipelines (GitHub Actions / GitLab CI), Docker & Compose,
  Kubernetes & Helm charts, Terraform HCL & .tftest verification, and cloud
  deployments (AWS, Azure, Vercel, Cloudflare). Use for infra or release automation.
---

# NVYLO DevOps, CI/CD & Cloud Infrastructure

Build reproducible, least-privilege, verifiable infrastructure and deployment pipelines.

## Containers & Local Stacks

- **Docker**: Use multi-stage builds, pinned base image digests/versions, `.dockerignore`, and non-root runtime users (`USER appuser`). Never bake secrets into image layers (`ENV`/`ARG`).
- **Worktree Isolation**: Isolate per-branch Compose stacks with unique `COMPOSE_PROJECT_NAME` and non-colliding host ports so parallel agents never clobber databases.

## CI/CD Pipelines

- Fail fast: `lint & typecheck -> unit tests -> security/dependency scan -> build -> E2E/smoke -> deploy`.
- Pin third-party GitHub Actions to full commit SHAs where possible, scope `permissions:` to minimum required (`contents: read`), and cache dependencies keyed on lockfile hashes.
- Gate production deploys on environment approvals and automated post-deploy health/smoke checks.

## Infrastructure as Code (Terraform, Kubernetes & Helm)

- **Terraform**:
  - Follow HashiCorp style conventions, separate state per environment, enable remote state locking and encryption, and validate changes with `terraform fmt -check`, `terraform validate`, `terraform plan`, and `.tftest.hcl` tests.
  - Never commit `.tfstate` or plaintext secrets; inject secrets via KMS/Secrets Manager/OIDC workload identity.
- **Kubernetes & Helm**:
  - Every Deployment sets explicit `resources.requests`/`limits`, `readinessProbe`, `livenessProbe`, `PodDisruptionBudget`, and restrictive `securityContext` (`runAsNonRoot: true`, `readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`).
  - Parameterize Helm values cleanly with `helm lint` and `helm template` dry-run checks before apply.
