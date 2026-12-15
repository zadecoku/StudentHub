# Project Status

This is the only document that records current state. Update it at the end of every phase and whenever a readiness item changes.

**Last updated:** 2026-12-15

| | |
|---|---|
| Current phase | Phase 1.2: GitHub publication and version control |
| Phase state | Approved 2026-12-15; in progress |
| Next step | Tag, integrate into `main`, publish `main` and the approved tags, verify CI; then stop for review |
| Application code | Phases 1 and 1.1 committed on `phase-1-foundation` |
| Commits | Phase 0, Phase 1 and Phase 1.1 |
| Remote repository | `origin`: the owner's private GitHub repository (configured 2026-12-15); publication of `main`, `v0.1.0` and `v0.1.1` authorised |
| Deployments and external services | None |

## Phase progress

| Phase | State |
|---|---|
| 0 | Complete; approved 2026-12-15 |
| 1 | Conditionally approved 2026-12-15, on the local results below; committed |
| 1.1 | Complete for local development; approved 2026-12-15 |
| 1.2 | Approved 2026-12-15; in progress |
| 2–7 | Not started |
| 8–13 | Not started; entry conditions apply |

## Phase 0 checklist

- [x] Sixteen approved documentation files created
- [x] Approved decisions recorded in DECISIONS.md
- [x] MVP requirements have IDs, priorities, dependencies and acceptance criteria
- [x] Git repository confirmed at the project root and branch named `main`
- [x] Cross-document consistency review performed
- [x] Project owner has reviewed and approved the documents
- [x] ADR-015 and ADR-018 approved, subject to compatibility verification
- [x] ADR-019 approved; ADR-016 and ADR-017 approved in principle, with Phase 2 review
- [x] Unapproved policy values marked provisional (PV-01 to PV-10)

## Phase 1 checks

Run locally on 2026-12-15. Phase 1 remains open on two points: CI must run on GitHub (the roadmap's 10-minute CI criterion is unproven), and manual accessibility review has not been done. CI is defined in `.github/workflows/ci.yml` but has **not run on GitHub**, because no remote exists.

| Check | Result |
|---|---|
| Unit and integration tests | 50 passed |
| Browser and automated accessibility tests (Chromium) | 20 passed, 1 third-party deprecation warning |
| Ruff lint and format | Passed |
| mypy | No issues in 40 files |
| Migrations up to date | No changes detected |
| Translations complete | Passed |
| pip-audit | No known vulnerabilities |
| gitleaks (working tree and history) | No leaks |
| actionlint | Passed |
| Backup and restore drill | Passed with synthetic data |
| Fresh copy starts from tracked files | Passed |

## Phase 1.1 checks

Run locally on 2026-12-15. CI has still not run on GitHub. **92 automated tests passed in total** (56 unit and integration, 36 browser) at the visual review. After the owner's approval, the landing-page timeline was updated to show Phase 1.1 as complete and Phase 2 as next but not started; with its new test, **93 tests passed** (57 and 36). Screenshots at every reviewed width are in `evidence/phase-1.1/`, which is excluded from Git.

| Check | Result |
|---|---|
| Unit and integration tests | 56 passed |
| Browser and automated accessibility tests (Chromium) | 36 passed, 1 third-party deprecation warning |
| Widths checked by test and screenshot | 320, 375, 390, 768, 1024, 1440, 1920 px: no horizontal overflow |
| Keyboard checks (completed) | Tab order walked in Chromium at 1440 and 390 px and reviewed by the developer: logical order, skip link first, visible focus on every element, collapsed menu links skipped on mobile; plus automated keyboard, skip-link and focus tests |
| Text spacing (WCAG 1.4.12) | No overflow at 320 and 1440 px |
| Contrast of new colour pairs | All pass AA; lowest 5.21:1 (DESIGN_SYSTEM.md) |
| Ruff, mypy, migrations, translations, pip-audit, gitleaks | Passed |
| Stylesheet and script size | 32.9 KB CSS (7.5 KB gzipped), 2.8 KB JavaScript; no new dependencies |

**Still open:** GitHub CI execution, screen reader testing (no screen reader in this environment; only the accessibility tree was inspected), real-device testing, cross-browser testing (Firefox and WebKit), native-speaker review of the Albanian copy, and and Firefox and WebKit testing remain open as listed. The owner gave final visual approval on 2026-12-15. These results do not establish WCAG conformance.

**Owner decision (2026-12-15):** below 640 px the hero preview shows two of its four decorative cards, provided no meaningful content or accessibility information is lost. The caption and all page content remain on every width.

## Releases

Version-control rules are in AGENTS.md (adopted 2026-12-15).

| Tag | Milestone | Commit |
|---|---|---|
| `v0.1.0` | Phase 1: application foundation | `f2e5da0` |
| `v0.1.1` | Phase 1.1: UI/UX refinement | `63686f6` |

## Gate state

| Gate | State | Waiting for |
|---|---|---|
| A: Development | Passed 2026-12-15 | – |
| B: Closed pilot | Not passed | Phases 1–4, Phase 5 hardening, and RD-01 to RD-14 |
| C: Public launch | Not passed | Gate B, Phases 5 and 6, resolved pilot findings, and RD-15 to RD-18 |

Gates are defined in [ROADMAP.md](ROADMAP.md).

## Readiness items

### Required for the closed pilot

| ID | Item | Owner | State |
|---|---|---|---|
| RD-01 | Operating legal entity confirmed (UQ-01) | Project owner | Not started |
| RD-02 | Data controller confirmed (UQ-02) | Project owner | Not started |
| RD-03 | Legal review of age, legal bases, retention and terms (UQ-03) | Lawyer | Not started |
| RD-04 | Legal review of copyright and hosting duties (UQ-06, UQ-07) | Lawyer | Not started |
| RD-05 | Data protection impact assessment completed and any consultation finished | Data controller | Not started |
| RD-06 | Terms, privacy notice, rules and copyright policy approved | Data controller | Not started |
| RD-07 | Pilot institution, faculty and email availability confirmed (UQ-04) | Project owner | Not started |
| RD-08 | At least 10 student interviews summarised without personal data | Project owner | Not started |
| RD-09 | Security review done, with no open critical or high findings | Developer | Not started |
| RD-10 | Incident, breach and restore procedures tested | Developer and controller | Not started |
| RD-11 | At least two active moderators besides the developer, trained (UQ-10) | Project owner | Not started |
| RD-12 | Provider prices and terms verified on official pages (UQ-08) | Project owner | Not started |
| RD-13 | Data processing agreements in place with providers | Data controller | Not started |
| RD-14 | Pilot running costs funded (UQ-11) | Project owner | Not started |

### Additionally required for public launch

| ID | Item | Owner | State |
|---|---|---|---|
| RD-15 | Verification route decided for students without institutional email (UQ-05) | Project owner | Not started |
| RD-16 | Moderation capacity confirmed using pilot data | Project owner | Not started |
| RD-17 | Second person has tested emergency access (UQ-13) | Project owner | Not started |
| RD-18 | Twelve months of running costs funded | Project owner | Not started |

## Known issues

| Issue | Effect | Action |
|---|---|---|
| `C:\` contains a separate, empty Git repository | If StudentHub's own `.git` folder is removed, Git commands here would act on `C:\` | Owner instructed that it must not be modified or deleted |
| `gh` and `uv` are not installed on the host | None; uv runs in containers | `gh` is needed only once a remote is approved |
| CI has never run | Workflow is validated but unproven on GitHub | Run once a remote is approved |
| Albanian copy not reviewed by a native speaker | Revised in Phase 1.1 by the developer, not by a native speaker | Review before the pilot |
| No manual screen reader or real-device check | Automated checks cannot prove WCAG conformance | Manual review before the pilot |
| HTMX not vendored; no production image | None yet | DD-13, DD-14 |

## Session log

| Date | Summary |
|---|---|
| 2026-12-14 | Phase 0 assessment presented and conditionally approved. Branch renamed to `main`. Sixteen documents created. No code, installations or commits. |
| 2026-12-15 | Phase 0 approved. ADR-015, ADR-018 and ADR-019 approved; ADR-016 and ADR-017 approved in principle. Provisional values registered. First local commit created. Phase 1 started. |
| 2026-12-15 | Phase 1 implemented on `phase-1-foundation`: Docker services, settings, user model, design system, landing page, tests, CI definition, backup and restore, documentation. ADR-020 to ADR-024 proposed. All local checks pass. Not committed; awaiting review. |
| 2026-12-15 | Phase 1 conditionally approved; ADR-020 to ADR-024 approved (ADR-022 subject to continuous security testing). Phase 1 committed on `phase-1-foundation`; not merged or pushed. Phase 1.1 added to the roadmap and approved. |
| 2026-12-15 | Phase 1.1 implemented: conceptual hero preview, active-section navigation, redesigned sections, timeline matching this document, footer, Albanian language review, responsive and accessibility checks. No schema, security or dependency changes. Not committed; awaiting review. |
| 2026-12-15 | Phase 1.1 technical results provisionally accepted. Screenshots preserved in `evidence/phase-1.1/` (Git-ignored). Final consistency and technical review against the Phase 1 commit (now tagged `v0.1.0`) done. Awaiting final visual approval; not committed. |
| 2026-12-15 | Phase 1.1 approved by the owner and completed for local development; timeline updated (Phase 2 shown as next, not started). Phase 1.2 (GitHub publication) approved. |
| 2026-12-15 | Phase 1.1 committed; version-control rules adopted; tags created; `main` integrated by fast-forward. GitHub refused the first push because commits carried a private email address. With the owner's approval, the four unpublished commits were rewritten to the owner's GitHub noreply address (contents, names, dates and messages unchanged) and both tags recreated; this repository's Git email is now set locally to that address. |
