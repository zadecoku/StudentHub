# Project Status

This is the only document that records current state. Update it at the end of every phase and whenever a readiness item changes.

**Last updated:** 2026-12-15

| | |
|---|---|
| Current phase | Phase 1: Project foundation |
| Phase state | Approved and in progress |
| Next step | Complete Phase 1, then stop for review |
| Application code | None yet |
| Commits | Phase 0 documentation commit only |
| Remote repository | None |
| Deployments and external services | None |

## Phase progress

| Phase | State |
|---|---|
| 0 | Complete; approved 2026-12-15 |
| 1 | Approved 2026-12-15; in progress |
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
| `gh` and `uv` are not installed | None for Phase 0 | Decide in Phase 1; neither is required yet |

## Session log

| Date | Summary |
|---|---|
| 2026-12-14 | Phase 0 assessment presented and conditionally approved. Branch renamed to `main`. Sixteen documents created. No code, installations or commits. |
| 2026-12-15 | Phase 0 approved. ADR-015, ADR-018 and ADR-019 approved; ADR-016 and ADR-017 approved in principle. Provisional values registered. First local commit created. Phase 1 started. |
