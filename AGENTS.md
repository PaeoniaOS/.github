# AGENTS.md - PaeoniaOS/.github

## 1. Identity & Real Status
- **Repository**: `PaeoniaOS/.github` (organization-wide governance policies, brand SVG assets, dual-theme architecture diagrams, default issue/PR templates, and reusable GitHub Actions gates for both `PaeoniaOS` and `PaeoniaOS-Devices`).
- **Project scope**: PaeoniaOS is **not a standalone OS** (`16 dual-org public`: `11` in `PaeoniaOS` + `5` in `PaeoniaOS-Devices`, plus `51` active private `2+2` repos; `10 SoCs / 14 devices`).
- **Status**: Active production governance repository (`MIT` license).

## 2. Directory Ownership & Key Symbols
- `.github/workflows/reusable-hygiene-gate.yml`: Shared visibility fuse (`Private-Only Visibility & Incubation Fuse`), zero-blob, secret, canonical URL, and DCO 1.1 CI gate.
- `.github/workflows/reusable-pr-assistant.yml` & `reusable-stale.yml`: Shared zero-code-execution PR triage/DCO hints and 60d/14d stale lifecycle workflows.
- `.github/workflows/hygiene-selfcheck.yml`: Governance self-test validating `CODEOWNERS`, YAML schemas, JS syntax (`node --check`), zero-checkout rule on PR assistant, and visibility fuse tests.
- `.github/ISSUE_TEMPLATE/` & `.github/PULL_REQUEST_TEMPLATE.md`: Default intake forms and PR checklists.
- `profile/README*.md`, `LEGAL*.md`, `CONTRIBUTING*.md`, `DEVICE-GUIDELINES*.md`, `CODE_OF_CONDUCT*.md`, `SECURITY*.md`: Bilingual organization policies.
- `brand/` & `brand/diagrams/`: Authoritative flat vector logo and 5 bilingual light/dark SVG 1.1 diagram sets (`20` SVGs, mirrored to `PaeoniaOS/docs/docs/public/diagrams/`).

## 3. Clean-Container Verified Commands & CI Boundary
- Run the governance & visibility-fuse checks defined in `.github/workflows/hygiene-selfcheck.yml` (`python3` YAML load, `node --check` on PR assistant JS, and 16 fuse test cases).
- **CI verifies**: `CODEOWNERS`, workflow/dependabot YAML validity, PR assistant JS syntax and zero-checkout guard, 16-case visibility fuse unit tests, and reusable hygiene/DCO gate.
- **CI does NOT verify**: Downstream callers in other repositories, GitHub org permission settings, or SVG visual layout rendering.

## 4. Hard Invariants
- **DCO 1.1**: Every non-merge commit requires `Signed-off-by:` (`git commit -s`).
- **Public CI confidentiality rule**: Never add private/internal codenames or internal root wordlists to `reusable-hygiene-gate.yml` or any public workflow.
- **Zero-checkout PR assistant rule**: `reusable-pr-assistant.yml` and `pr-assistant.yml` run on `pull_request_target` and must NEVER contain the token `checkout` (even in comments).
- **Cross-repo sync**: Keep `brand/diagrams/*.svg` synced with `PaeoniaOS/docs/docs/public/diagrams/` and `profile/README*.md` aligned with `PaeoniaOS/PaeoniaOS` and `PaeoniaOS/devices`.
- **Zero-blob & hygiene**: Zero binaries outside allowed `brand/` PNGs, zero private-repo 404 URLs, zero personal `/home/<user>/` paths, zero middle dots (`U+00B7`/`U+30FB`).

## 5. Anti-Hallucination & Known Limits
- `hygiene-selfcheck.yml` enforces `steps[0].name == "Private-Only Visibility & Incubation Fuse"` and exact `env` keys on `reusable-hygiene-gate.yml`; preserve step order and env mapping.
- `PaeoniaOS/mesa-ohos` and `PaeoniaOS/ohos-kernel-drivers` are `[SCAFFOLD_ONLY]`; `PaeoniaOS/builder` planners are `[PLAN_ONLY]`.

## 6. PR Discipline
- Keep PRs in `Draft` until YAML/JS/fuse self-checks pass and bilingual policy docs are synchronized.
- Never write bare GitHub user handles or org-team mentions in commits, PR bodies, or docs.
- Preserve Scheme 1 single-maintainer `.github/CODEOWNERS`; never switch it to an org-team entry.
