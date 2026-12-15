# Decisions

This is the only register of approved decisions, proposals, assumptions, deferred decisions and unresolved questions. Other documents refer to these IDs.

| Prefix | Meaning |
|---|---|
| `ADR` | Decision, with a status |
| `AS` | Assumption not yet verified |
| `DD` | Decision deliberately deferred, with the trigger for reopening it |
| `UQ` | Unresolved question that needs an answer |

**ADR statuses**

- **Approved:** accepted by the project owner.
- **Approved (provisional):** in force, but subject to a named review.
- **Approved in principle:** direction accepted; details must pass a named review before implementation.
- **Proposed:** recommended in the documentation, not yet accepted by the project owner. Do not treat as settled.
- **Superseded:** replaced; names its replacement.

Approved ADRs are not rewritten. To change one, add a new ADR and mark the old one Superseded.

## Summary

| ID | Decision | Status |
|---|---|---|
| ADR-001 | Django modular monolith | Approved |
| ADR-002 | Server-rendered pages with HTMX and Tailwind CSS | Approved |
| ADR-003 | PostgreSQL as the only data service | Approved |
| ADR-004 | National academic model, configurable per institution | Approved |
| ADR-005 | Extensible verification, institutional email preferred | Approved |
| ADR-006 | MVP implementation order | Approved |
| ADR-007 | Resource uploads reviewed before publication | Approved |
| ADR-008 | Safety defaults: private profiles, no direct messages | Approved |
| ADR-009 | Minimum age of 16 | Approved (provisional) |
| ADR-010 | Albanian first, ready for English | Approved |
| ADR-011 | EU hosting and EU file storage | Approved (provisional) |
| ADR-012 | Django Admin for internal use only | Approved |
| ADR-013 | Three readiness gates; no real users before clearance | Approved |
| ADR-014 | Brand palette with accessible variants | Approved |
| ADR-015 | Version baseline | Approved |
| ADR-016 | Login email separate from institutional email | Approved in principle |
| ADR-017 | Account deletion keeps only anonymised contributions | Approved in principle |
| ADR-018 | Tailwind standalone CLI, no Node.js | Approved |
| ADR-019 | Phase 7 is the public launch phase | Approved |
| ADR-020 | uv with a committed lock file | Approved 2026-12-15 |
| ADR-021 | Settings per environment with production safeguards | Approved 2026-12-15 |
| ADR-022 | Security headers through a small middleware | Approved 2026-12-15, subject to continuous security testing |
| ADR-023 | `pages` module for public pages | Approved 2026-12-15 |
| ADR-024 | Restricted database role for the application | Approved 2026-12-15 |

## Approved decisions

### ADR-001: Django modular monolith

- **Status:** Approved
- **Context:** One developer will build and maintain a platform made mostly of reading, searching, forms and moderation.
- **Decision:** Build one Django application in Python, divided into modules with clear boundaries.
- **Alternatives considered:** FastAPI with Next.js; Next.js full-stack; microservices.
- **Rationale:** Django includes accounts, sessions, CSRF protection, migrations, translation and internal admin tools. The alternatives require assembling or building these, and the FastAPI option also means running two applications.
- **Consequences:** One codebase and one deployment. A public API is not available from the start (DD-04). Module boundaries need discipline, because the framework does not enforce them.

### ADR-002: Server-rendered pages with HTMX and Tailwind CSS

- **Status:** Approved
- **Context:** Students mainly use phones, and few screens need rich interactivity.
- **Decision:** Use Django Templates for pages, HTMX for partial updates and Tailwind CSS for styling.
- **Alternatives considered:** React with shadcn/ui; plain CSS.
- **Rationale:** Less JavaScript to download and maintain, with validation and permissions kept on the server.
- **Consequences:** Components are built in-house as template partials. Core journeys must work without HTMX. A future screen that needs heavy interactivity requires a new ADR.

### ADR-003: PostgreSQL as the only data service

- **Status:** Approved
- **Context:** Sessions, search, background jobs and rate limits can each bring an extra service.
- **Decision:** Use PostgreSQL for all of them. Do not add Redis or a search engine until a measured need exists (DD-01, DD-02).
- **Alternatives considered:** Redis with Celery; Elasticsearch, Meilisearch or Typesense.
- **Rationale:** Fewer services to secure, back up and pay for at pilot scale.
- **Consequences:** Albanian search relies on accent-insensitive and fuzzy matching (AS-04). Job and rate-limit load is carried by the database.

### ADR-004: National academic model, configurable per institution

- **Status:** Approved
- **Context:** The platform must support every public and private university in Albania, while the pilot starts with one.
- **Decision:** Model all institutions in the same configurable structure. The pilot is limited by data and settings, never by code.
- **Alternatives considered:** A single-university schema generalised later; separate deployments per university.
- **Rationale:** Retrofitting institution support would touch every table and permission.
- **Consequences:** No university name, domain or rule may appear in application logic. Institutions without faculties must work. Tests must use at least two differently structured institutions.

### ADR-005: Extensible verification, institutional email preferred

- **Status:** Approved
- **Context:** Institutional email is the least intrusive proof of student status, but it is not confirmed for every university (UQ-04).
- **Decision:** Support multiple verification methods through one interface, with a policy per university. Only institutional email is built in the MVP.
- **Alternatives considered:** Institutional email as a hard requirement; student card photographs; no verification.
- **Rationale:** Protects privacy without permanently excluding students.
- **Consequences:** Each new method needs separate privacy and security approval. National identification numbers, student card photographs and similar documents are prohibited. Until UQ-05 is answered, students without institutional email can read but not contribute.

### ADR-006: MVP implementation order

- **Status:** Approved
- **Context:** User content is unsafe without moderation, and community features are weak without users.
- **Decision:** Foundation; authentication and academic structure; opportunities and moderation; resource library; hardening and closed pilot; subject Q&A.
- **Alternatives considered:** The original order, with moderation after the library and community.
- **Rationale:** Opportunities are useful with few users, and the moderation core exists before any student upload.
- **Consequences:** The closed pilot does not include Q&A.

### ADR-007: Resource uploads reviewed before publication

- **Status:** Approved
- **Context:** Uploaded files bring copyright, malware and personal data risks.
- **Decision:** Every uploaded resource is scanned and then approved by a moderator before anyone else can see it. The MVP accepts PDF files and external links only.
- **Alternatives considered:** Publish first and react to reports; accept office documents.
- **Rationale:** Prevents harm instead of reacting to it. Office files add macro risks.
- **Consequences:** Publication is limited by moderator capacity (RD-11).

### ADR-008: Safety defaults

- **Status:** Approved
- **Context:** Some users may be minors, and harassment risk is highest in private channels.
- **Decision:** Private profiles by default, no direct messaging in the MVP, reporting, blocking, moderation queues, appeals, copyright takedown, staff two-factor authentication and scoped staff permissions.
- **Alternatives considered:** Open profiles; messaging with filters.
- **Rationale:** Safe defaults cost less than repairing harm.
- **Consequences:** Blocking is delivered with Q&A in Phase 6, the first feature where users interact. Any messaging feature needs a new ADR.

### ADR-009: Minimum age of 16

- **Status:** Approved (provisional, pending UQ-03)
- **Context:** Article 8(6) of Law 124/2024 accepts consent-based processing for online services from age 16, and requires parental consent below that.
- **Decision:** Users declare that they are at least 16. The date of birth is not collected.
- **Alternatives considered:** 18+, which would exclude some first-year students; parental consent, which requires collecting more data.
- **Rationale:** Matches the legal threshold with minimal data.
- **Consequences:** A declaration is not proof of age. Some users may be 16 or 17, so safety defaults apply to everyone.

### ADR-010: Albanian first, ready for English

- **Status:** Approved
- **Context:** The primary audience reads Albanian, and English is the planned second language.
- **Decision:** Ship the MVP interface in Albanian, with all interface text in translation files.
- **Alternatives considered:** Both languages at launch; hardcoded Albanian.
- **Rationale:** Avoids double content work while keeping English inexpensive to add.
- **Consequences:** Hardcoded interface text is a defect. User content is not translated.

### ADR-011: EU hosting and EU file storage

- **Status:** Approved (provisional, pending legal review of transfers and UQ-08)
- **Context:** Personal data may leave Albania only under the transfer rules of Law 124/2024.
- **Decision:** Plan for one EU server and EU-located, S3-compatible storage, with backups at a different provider.
- **Alternatives considered:** Hosting in Albania; hosting in the United States; managed platforms.
- **Rationale:** The Commissioner reportedly recognises EU and EEA countries as adequate (see PRIVACY.md), and costs are predictable.
- **Consequences:** No provider is chosen and none may be configured yet. One server means brief downtime during failures.

### ADR-012: Django Admin for internal use only

- **Status:** Approved
- **Context:** StudentHub needs a distinctive identity, while Django Admin is an efficient internal tool.
- **Decision:** Platform administrators may use Django Admin for reference data. Students never see it. Moderators and editors get purpose-built screens.
- **Alternatives considered:** Django Admin for all staff; a fully custom admin.
- **Rationale:** Saves effort where appearance does not matter, and gives moderators safer workflows.
- **Consequences:** Admin access requires two-factor authentication. Sensitive changes made there must also reach the audit log.

### ADR-013: Three readiness gates

- **Status:** Approved
- **Context:** The legal entity, nonprofit status and data controller are unconfirmed.
- **Decision:** Track development, closed pilot and public launch readiness separately. Develop with synthetic data only. Real-user registration and public deployment are prohibited until the relevant gate is passed.
- **Alternatives considered:** Blocking development until legal matters are resolved; resolving them after launch.
- **Rationale:** Development can progress without exposing real people to unresolved risk.
- **Consequences:** A closed pilot involves real people, so it needs legal clearance too. Gates are defined in ROADMAP.md and tracked in PROJECT_STATUS.md.

### ADR-014: Brand palette with accessible variants

- **Status:** Approved (the exact variants are a starting point for the Phase 1 design system)
- **Context:** Some brand colours do not reach the 4.5:1 contrast that WCAG 2.2 AA requires for normal text.
- **Decision:** Keep the brand colours and add variants for text. Use Plus Jakarta Sans for headings and Inter for body text, both self-hosted.
- **Alternatives considered:** Replacing brand colours; ignoring contrast on small elements.
- **Rationale:** Preserves identity and accessibility. Self-hosted fonts avoid sending visitor data to a third party.
- **Consequences:** Templates use named design tokens, never raw colour values. Light mode ships first (DD-05).

Contrast ratios, calculated with the WCAG formula:

| Colour | Role | On white | On Off White | On Dark Navy | Text use |
|---|---|---:|---:|---:|---|
| `#4F46E5` | Primary | 6.29 | 6.01 | 2.82 | Light backgrounds |
| `#4338CA` | Primary, hover (variant) | 7.90 | 7.55 | 2.24 | Light backgrounds |
| `#818CF8` | Secondary | 2.98 | 2.85 | 5.95 | Dark backgrounds |
| `#111827` | Dark Navy | 17.74 | 16.96 | – | Light backgrounds |
| `#10B981` | Emerald | 2.54 | 2.42 | 6.99 | Dark backgrounds |
| `#047857` | Success text (variant) | 5.48 | 5.24 | 3.23 | Light backgrounds |
| `#B91C1C` | Error text (variant) | 6.47 | 6.18 | 2.74 | Light backgrounds |
| `#B45309` | Warning text (variant) | 5.02 | 4.80 | 3.53 | Light backgrounds |

## Decisions approved on 2026-12-15

### ADR-015: Version baseline

- **Status:** Approved on 2026-12-15, subject to compatibility verification before installation
- **Context:** Versions must be stable, supported and mutually compatible. Checked on 2026-12-14 against PyPI, endoflife.date and the Django documentation.
- **Decision:** Python 3.14, Django 5.2 LTS and PostgreSQL 18. Pin exact versions in a lock file in Phase 1.
- **Alternatives considered:** Django 6.1, whose support ends in December 2027; PostgreSQL 19, whose latest release is still 19.0; Python 3.13, which now receives only security fixes.
- **Rationale:** Django 5.2 is supported until April 2028, declares Python 3.14 support and requires PostgreSQL 14 or later. PostgreSQL 18 is supported until November 2030.
- **Consequences:** Plan a move to the next Django LTS before April 2028.
- **Verification (2026-12-15):** Resolved and locked: Python 3.14.11 (`python:3.14.11-slim-trixie`), Django 5.2.20, psycopg 3.3.10 with Python 3.14 Linux wheels, PostgreSQL 18.7 (`postgres:18.7-trixie`), pytest 9.2.0, pytest-django 4.14.0, Playwright 1.66.0, mypy 2.4.1 with django-stubs 5.2.9, Ruff 0.17.7. No compatibility problems required an alternative. The full suite runs on this baseline.

### ADR-016: Login email separate from institutional email

- **Status:** Approved in principle on 2026-12-15. Privacy, security and data-model review required in Phase 2 before implementation.
- **Context:** Students may lose their institutional address after graduating.
- **Decision:** Users log in with any confirmed email. Institutional email is a separate verification step, stored only as a keyed hash plus its domain.
- **Alternatives considered:** Logging in with institutional email only; storing both addresses.
- **Rationale:** Prevents account loss, stores less personal data and still prevents reuse of one address across accounts.
- **Consequences:** Staff cannot look up the institutional address. Rotating the hash key needs a documented procedure.

### ADR-017: Account deletion keeps only anonymised contributions

- **Status:** Approved in principle on 2026-12-15. Privacy, security and data-model review required in Phase 2, and legal review under UQ-03.
- **Context:** Deletion rights must be respected without needlessly destroying useful shared material.
- **Decision:** Deletion erases the account and personal data. The user chooses whether contributions are deleted or kept without attribution.
- **Alternatives considered:** Always deleting; always anonymising.
- **Rationale:** Gives the user control and preserves knowledge when they agree.
- **Consequences:** Contributions can contain personal details in their text, so users must be told to check them. Limited retention exceptions are listed in PRIVACY.md.

### ADR-018: Tailwind standalone CLI, no Node.js

- **Status:** Approved on 2026-12-15
- **Context:** Tailwind needs a build step, normally through Node.js.
- **Decision:** Use the Tailwind standalone CLI, and Playwright through its Python package.
- **Alternatives considered:** npm with the Tailwind package; a hosted Tailwind script, which is unsuitable for production.
- **Rationale:** Removes a second dependency tree.
- **Consequences:** The CLI binary must be pinned and its checksum verified. Plugins that need npm are unavailable.

### ADR-019: Phase 7 is the public launch phase

- **Status:** Approved on 2026-12-15
- **Context:** The approved MVP order has six phases, while advanced modules were originally numbered from Phase 8.
- **Decision:** Use Phase 7 for public launch work after the pilot and Q&A. Phases 8–13 keep their original numbers.
- **Alternatives considered:** Renumbering all later phases.
- **Rationale:** Gives launch readiness an explicit place and avoids confusing references.
- **Consequences:** No product scope is added.

## Decisions approved with Phase 1

These were made during Phase 1 within its approved scope and approved by the owner on 2026-12-15, when Phase 1 was conditionally approved.

### ADR-020: uv with a committed lock file

- **Status:** Approved 2026-12-15
- **Context:** Dependencies must be reproducible and verifiable.
- **Decision:** Declare dependencies in `pyproject.toml` and lock every package, with hashes, in `uv.lock`. The pinned uv binary is copied from its official image into the container. CI uses the same lock.
- **Alternatives considered:** pip with pip-tools; Poetry.
- **Rationale:** One fast tool for resolving, locking and installing, with hash-checked installs and no global installation needed.
- **Consequences:** Contributors use uv through the container. Updating a dependency means updating the lock and rebuilding.

### ADR-021: Settings per environment with production safeguards

- **Status:** Approved 2026-12-15
- **Context:** Development, tests and production need different settings, and production must never start in an unsafe state.
- **Decision:** One shared base module plus `dev`, `test` and `prod` modules, all read from environment variables. Production refuses to start when critical settings are missing or insecure.
- **Alternatives considered:** One settings file with conditionals; a third-party settings library.
- **Rationale:** Differences stay visible, and unsafe production configuration fails loudly instead of running.
- **Consequences:** Tests must pin `config.settings.test` with `--ds`, because the development container sets `DJANGO_SETTINGS_MODULE`. This was found and fixed during Phase 1.

### ADR-022: Security headers through a small middleware

- **Status:** Approved 2026-12-15, subject to continuous security testing: the header tests in `apps/core/tests/test_security.py` must stay in the test suite and pass
- **Context:** Django 5.2 has no built-in Content Security Policy.
- **Decision:** A twenty-line middleware in `core` adds the policy and a Permissions-Policy, defined in settings. The policy allows only same-origin scripts, styles, fonts and images, with no inline scripts.
- **Alternatives considered:** The django-csp package.
- **Rationale:** No dependency for a fixed policy without per-request nonces.
- **Consequences:** Reconsider when moving to a Django version with built-in support, or if nonces become necessary.

### ADR-023: `pages` module for public pages

- **Status:** Approved 2026-12-15
- **Context:** The landing page is product content, while `core` must stay small and free of product rules.
- **Decision:** Add a `pages` module for public informational pages. `core` keeps shared infrastructure: middleware, health checks and error handling.
- **Alternatives considered:** Placing the landing page in `core`.
- **Rationale:** Keeps `core` free of content.
- **Consequences:** ARCHITECTURE.md lists the module.

### ADR-024: Restricted database role for the application

- **Status:** Approved 2026-12-15
- **Context:** The application should not connect as a database superuser.
- **Decision:** The database container creates a separate application role that owns the application database but is not a superuser and cannot create roles. Only the database container and backup scripts receive administrator credentials.
- **Alternatives considered:** Connecting as the default superuser.
- **Rationale:** Limits the damage of a compromised application or a mistaken query.
- **Consequences:** Locally, the role has `CREATEDB` so tests can create their database. Production roles must not have it. CI uses a superuser because service containers cannot run initialisation scripts.

## Provisional policy values

These values were proposed during planning and have not been approved. Each must be confirmed or changed before the phase that implements it. Where legal review applies, that review comes first.

| ID | Values | Defined in | Confirm before |
|---|---|---|---|
| PV-01 | Data retention periods | PRIVACY.md | Phase 2, and legal review (UQ-03) |
| PV-02 | Account deletion timing: 7 days live, 30 days backups | PRIVACY.md | Phase 2, and legal review (UQ-03) |
| PV-03 | Link expiry: 24 hours for confirmation, 1 hour for reset, 5 minutes for downloads | REQUIREMENTS.md | Phase 2 (links), Phase 4 (downloads) |
| PV-04 | 12-character password minimum; 20 MB upload limit | SECURITY.md, REQUIREMENTS.md | Phase 2 (passwords), Phase 4 (uploads) |
| PV-05 | Moderation response targets | MODERATION.md | Phase 3, and moderator input (AS-06) |
| PV-06 | Sanction steps, 14-day appeal window, 7-day appeal target | MODERATION.md | Phase 3 |
| PV-07 | Upload pause limits: 50 waiting or 7 days old | MODERATION.md | Phase 4 |
| PV-08 | Backup targets: daily, 24 hours maximum loss, 8 hours recovery | SECURITY.md | Phase 5 |
| PV-09 | Performance targets | REQUIREMENTS.md | Phase 5 |
| PV-10 | Pilot success measures | PROJECT_VISION.md | Phase 5 |

## Assumptions

| ID | Assumption | How it will be checked |
|---|---|---|
| AS-01 | Students currently share material through messaging apps and shared drives | Student interviews (RD-08) |
| AS-02 | Searchable, reviewed material is enough reason to use StudentHub | Interviews and closed pilot |
| AS-03 | Development estimates in ROADMAP.md are roughly right | Compare with actual effort after Phase 1 |
| AS-04 | PostgreSQL has no built-in Albanian stemmer, and fuzzy matching is good enough | Test with realistic queries in Phase 4 |
| AS-05 | One small server is enough for the pilot | Load test in Phase 5 |
| AS-06 | Volunteers can meet the moderation targets | Moderator recruitment (RD-11) and pilot |

## Deferred decisions

| ID | Deferred | Reopen when |
|---|---|---|
| DD-01 | Redis | Measured database load from jobs, caching or rate limits affects users |
| DD-02 | Dedicated search engine | Search quality or speed misses NFR-PERF-02 after tuning |
| DD-03 | AI assistant and provider | Phase 12 conditions are met |
| DD-04 | Public API and `docs/API_DESIGN.md` | A mobile app or external integration is approved |
| DD-05 | Dark mode | Light design system is stable |
| DD-06 | English interface | Closed pilot is complete |
| DD-07 | Background job library | First feature needs asynchronous work (expected Phase 2 or 3) |
| DD-08 | Two-factor library | Phase 2 planning |
| DD-09 | Malware scanner | Phase 4 planning |
| DD-10 | Star ratings and personalised dashboard | Enough usage data exists after the pilot |
| DD-11 | Office document uploads | Pilot shows clear demand, and a safe conversion process exists |
| DD-12 | Hosting, storage and email providers | Phase 5 planning, after price verification (RD-12) |
| DD-13 | Vendoring HTMX | The first feature needs partial page updates; Phase 1 has none |
| DD-14 | Production container image and WSGI server | Phase 5 planning |
| DD-15 | HSTS preload | Phase 7, once the domain is final |

## Unresolved questions

| ID | Question | Owner | Needed before |
|---|---|---|---|
| UQ-01 | Which legal entity operates StudentHub, and is it a registered nonprofit? | Project owner | Closed pilot |
| UQ-02 | Who is the data controller? | Project owner with a lawyer | Closed pilot |
| UQ-03 | Are the 16+ policy, legal bases, retention periods and terms valid, and is a data protection officer required? | Lawyer | Closed pilot |
| UQ-04 | Is the University of Tirana confirmed for the pilot, which faculty, and do all its students have working institutional email? | Project owner | Phase 5 |
| UQ-05 | May students without institutional email contribute, and how are they verified? | Project owner, with privacy and security review | Public launch |
| UQ-06 | How do copyright exceptions apply to notes, slides and past exams? | Lawyer | Closed pilot |
| UQ-07 | Which hosting and takedown duties apply, including under Law 50/2025 and the draft digital services law? | Lawyer | Closed pilot |
| UQ-08 | Which providers will be used, and where do they store data? | Project owner | Phase 5 |
| UQ-09 | How many hours a week can the developer work? | Project owner | Any date commitment |
| UQ-10 | Who are the moderators, and who covers emergencies? | Project owner | Closed pilot |
| UQ-11 | How are recurring costs funded? | Project owner | Closed pilot |
| UQ-12 | Will the source code be open, and under which licence? | Project owner | Any public repository |
| UQ-13 | Who can keep the platform running if the developer is unavailable? | Project owner | Public launch |
