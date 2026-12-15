# Roadmap

This document defines phases, their contents and the readiness gates. Current progress is in [PROJECT_STATUS.md](PROJECT_STATUS.md).

There is no fixed launch date. Progress is measured by accepted deliverables. Each phase starts only after explicit approval and ends with a stop for human review.

## Overview

| Phase | Name | Preliminary hours | Depends on |
|---|---|---:|---|
| 0 | Planning and requirements | – | – |
| 1 | Project foundation | 40–60 | Phase 0 |
| 1.1 | UI/UX audit and visual refinement | Not estimated | Phase 1 |
| 1.2 | GitHub publication and version control | Not estimated | Phase 1.1 |
| 2 | Authentication and academic structure | 50–80 | Phase 1.2 |
| 3 | Opportunities and moderation | 70–110 | Phase 2 |
| 4 | Academic resource library | 90–130 | Phase 3 |
| 5 | Security hardening and closed pilot | 50–80 | Phase 4 |
| 6 | Subject Q&A | 70–110 | Phase 5 |
| 7 | Public launch (ADR-019) | Not estimated | Phase 6 |
| 8–13 | Advanced modules | Not estimated | Entry conditions below |

The hours are planning estimates (AS-03), not commitments. Weekly availability is unknown (UQ-09).

## Definition of done for every phase

- All Must requirements for the phase meet their acceptance criteria.
- Automated tests have been run and pass, locally and in CI.
- Permission tests cover allowed and refused access.
- New pages pass the accessibility and mobile checks.
- Interface text is translated into Albanian.
- New personal data is recorded in PRIVACY.md.
- Documentation and PROJECT_STATUS.md are updated.
- Known limitations are reported, and the owner has approved the phase.

## MVP phases

### Phase 1: Project foundation

- **Objective:** A reproducible, tested base with the StudentHub visual identity.
- **Requirements:** FR-PUB-01, NFR-OPS-01, NFR-SEC-02, NFR-SEC-05, NFR-I18N-01 and the first application of all "1 onward" requirements.
- **Technical tasks:** Django project and settings; Docker Compose with PostgreSQL; custom user model before the first migration; CI; design tokens, base layout and core components; landing page; health check; `DESIGN_SYSTEM.md`, `TESTING_STRATEGY.md` and `DEPLOYMENT.md`.
- **Dependencies:** Approval of Phase 1, ADR-015 and ADR-018.
- **Security:** Secure settings by default, content security policy, secret and dependency scanning. Django Admin is enabled only in local development until staff two-factor authentication exists (FR-ACC-09).
- **Testing:** Health check, settings checks, landing page journey, automated accessibility check.
- **Acceptance criteria:**
  - A fresh clone runs with one documented command.
  - CI runs linting, type checks, tests and security scans in under 10 minutes.
  - The health check detects a lost database connection.
  - The landing page works from 320 px, by keyboard, with no automated WCAG AA violations.
  - A local database backup and restore succeeds.

### Phase 1.1: UI/UX audit and visual refinement

Added by the owner on 2026-12-15, after Phase 1.

- **Objective:** Improve visual identity, usability, accessibility and Albanian content without new business functionality.
- **Requirements:** FR-PUB-01, NFR-A11Y-01, NFR-UX-01, NFR-I18N-01, NFR-PRV-02.
- **Technical tasks:** Conceptual platform preview in the hero, navigation refinement (active section, scroll offset, mobile menu), refined platform, features, mission, roadmap and footer sections, Albanian language review, responsive review from 320 to 1920 px.
- **Dependencies:** Phase 1 commit.
- **Constraints:** No change to the database schema, security controls or architecture. No registration, login, new data, dependencies, frameworks, external assets or tracking. Previews are labelled as illustrations and show no invented people, partners, statistics or available features.
- **Testing:** Existing suite plus browser tests for the new navigation and layout behaviour, automated accessibility scans, manual keyboard checks.
- **Acceptance criteria:**
  - No horizontal overflow at 320, 375, 390, 768, 1024, 1440 and 1920 px.
  - No automated WCAG AA violations; keyboard and reduced-motion behaviour verified.
  - Roadmap section matches PROJECT_STATUS.md.
  - All interface text translated, with a reviewed Albanian catalogue.

### Phase 1.2: GitHub publication and version control

Added by the owner on 2026-12-15.

- **Objective:** Publish the approved foundation to the owner's private GitHub repository, with tags and permanent version-control rules.
- **Technical tasks:** Version-control rules in AGENTS.md; annotated tags `v0.1.0` (Phase 1) and `v0.1.1` (Phase 1.1); integrate into `main`; publish `main` and the tags; verify the first CI run.
- **Constraints:** No new functionality, schema changes, deployment, paid resources or visibility changes. No force push. Development branches are not published.
- **Acceptance criteria:**
  - `main` and both tags are on GitHub, and `main` tracks `origin/main`.
  - The first CI run's actual result is recorded, without weakening any check.

### Phase 2: Authentication and academic structure

- **Objective:** People can hold safe accounts linked to any configured institution.
- **Requirements:** All FR-ACC, FR-VER and FR-ACA.
- **Technical tasks:** Registration and recovery; sessions; staff roles and two-factor authentication; verification interface and institutional email method; academic structure; data export and deletion.
- **Dependencies:** ADR-016, ADR-017, DD-07, DD-08.
- **Security:** Account enumeration, brute force, session theft, lookalike domains, privilege escalation.
- **Testing:** Full permission matrix; two synthetic universities with different structures; expired and reused links; deletion completeness.
- **Acceptance criteria:** A synthetic student completes the whole account lifecycle unaided. A second university is added without a code change.

### Phase 3: Opportunities and moderation

- **Objective:** Trusted opportunities and a working moderation system before student uploads exist.
- **Requirements:** FR-PUB-03, all FR-OPP, and FR-MOD-01 to 06 and 08.
- **Technical tasks:** Editor screens; search and filters; closing by deadline; reports, queue, actions, sanctions and appeals; notices; audit log.
- **Dependencies:** Phase 2 roles and scopes.
- **Security:** Malicious links, report flooding, staff misuse, reporter confidentiality.
- **Testing:** Report-to-appeal journey; scope and self-review refusal; deadline and time zone edges.
- **Acceptance criteria:** No expired opportunity appears open. Every staff decision is found in the audit log.

### Phase 4: Academic resource library

- **Objective:** Students can share and find lawful study material.
- **Requirements:** All FR-LIB and FR-MOD-07.
- **Technical tasks:** Storage interface with local storage for development; upload checks; metadata removal; review screens; search; private delivery; copyright claims.
- **Dependencies:** Phase 3 moderation; DD-09. Final policy text waits for UQ-06 and UQ-07 and does not block development.
- **Security:** Malware, disguised files, private file exposure, personal data inside files.
- **Testing:** Malicious and malformed files; access in every resource state; Albanian search cases; scanner failure.
- **Acceptance criteria:** No file is accessible to others before it is scanned and approved.

### Phase 5: Security hardening and closed pilot

- **Objective:** Show that StudentHub is safe and useful with a small invited group.
- **Requirements:** FR-PUB-02, NFR-PERF-01 and 02, NFR-OPS-02 and 03.
- **Technical tasks:** Security review; load tests; provider selection; deployment; monitoring; encrypted backups; incident runbook. The closed pilot starts only after Gate B.
- **Dependencies:** Phase 4, DD-12 and UQ-04. Hardening can begin without Gate B, but inviting real users cannot.
- **Security:** Full review of the checklist in SECURITY.md, with an external reviewer if possible.
- **Testing:** Restore drill, end-to-end journeys, manual accessibility review.
- **Acceptance criteria:** No open critical or high security findings. The restore drill meets its targets. Pilot results are compared with the measures in PROJECT_VISION.md.

### Phase 6: Subject Q&A

- **Objective:** Students can get useful answers within their subjects.
- **Requirements:** All FR-COM and FR-MOD-09.
- **Technical tasks:** Questions, answers, accepted answers, votes, blocking, limits for new accounts.
- **Dependencies:** Pilot review and confirmed moderator capacity.
- **Security:** Harassment, spam, vote manipulation, exposure of private profiles.
- **Testing:** Blocking in every place content appears; abuse limits; deletion.
- **Acceptance criteria:** Blocking and reporting work across every Q&A journey.

### Phase 7: Public launch

- **Objective:** Open registration responsibly.
- **Requirements:** No new product requirements. All Must requirements remain satisfied.
- **Technical tasks:** Fix pilot findings; repeat security, load and accessibility checks; prepare support and gradual opening.
- **Dependencies:** Gate C.
- **Security:** Review of changes since the pilot; updated incident contacts.
- **Testing:** Full regression and restore drill.
- **Acceptance criteria:** Gate C is passed and recorded by the owner.

## Advanced modules

These stay on the product roadmap. Before one starts, it needs full requirements, a privacy and safety review, and the same phase structure as above.

| Phase | Module | Objective | Main risks | Entry condition |
|---|---|---|---|---|
| 8 | Study groups | Subject-based collaboration and study sessions | Unmoderated private spaces | Q&A is active weekly; moderation model for private groups approved |
| 9 | Mentorship | Voluntary academic guidance between peers | Grooming, unequal power | Safeguarding policy, age rule and named responsible person |
| 10 | Student exchange | Free exchange or donation of books and equipment | Unsafe meetings, fraud | Safety guidance and legal advice; no payments |
| 11 | Student planner | Calendar, exams, tasks and reminders | Sensitive routine data | Pilot users request it; may move earlier if approved |
| 12 | AI student assistant | Study support with academic integrity safeguards | Cost, accuracy, privacy | Dedicated funding, hard spending cap, provider review |
| 13 | Improvements and scaling | Analytics, dark mode, performance, expansion | Unneeded complexity | A measured need |

## Readiness gates

Readiness items (`RD`) and their current state are listed in [PROJECT_STATUS.md](PROJECT_STATUS.md). Only the project owner can declare a gate passed.

| Gate | Allows | Requires |
|---|---|---|
| **A: Development** | Local development with synthetic data | Phase 0 documentation approved; proposed decisions needed for the phase approved |
| **B: Closed pilot** | Invited real users at one institution | Phases 1–4 and the Phase 5 hardening work done; RD-01 to RD-14 complete |
| **C: Public launch** | Open registration | Gate B; Phases 5 and 6 done; pilot findings resolved; RD-15 to RD-18 complete |

Legal and operational items do not block Gate A. A closed pilot processes real personal data, so it needs legal clearance even though it is small.
