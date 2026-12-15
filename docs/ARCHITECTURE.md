# Architecture

This document describes the system structure. Phase 1 built the foundation: `core`, `accounts` (user model only) and `pages`; the other modules are planned. The reasons behind it are in [DECISIONS.md](DECISIONS.md) and the data model is in [DATABASE_DESIGN.md](DATABASE_DESIGN.md). Nothing here is built yet.

## System overview

```text
Browser
   │ HTTPS
Reverse proxy (TLS, request size limits)
   │
Django application ──────────── Background worker
   │                              (email, file checks,
   │                               scheduled clean-up)
   ├── PostgreSQL ────────────────────┤
   │   (data, sessions, search, jobs) │
   ├── Private object storage ────────┘
   └── Email provider

Encrypted backups → separate provider
```

The application and worker share one codebase and image. The worker is added when the first feature needs it (DD-07). Development replaces external services with local equivalents: files on disk and email in the console.

## Modules

| Module | Responsibility | May depend on |
|---|---|---|
| `core` | Security headers, health checks, error handling; later the audit log and notifications | – |
| `pages` | Public informational pages, including the landing page and the development-only design preview | `core` |
| `academics` | Universities, faculties, programmes, subjects | `core` |
| `accounts` | Users, profiles, roles, sessions, verification | `core`, `academics` |
| `moderation` | Reports, decisions, sanctions, appeals, copyright claims | `core`, `accounts`, `academics` |
| `opportunities` | Opportunities and saved opportunities | `core`, `accounts`, `academics`, `moderation` |
| `library` | Resources, files, review, search, saved resources | `core`, `accounts`, `academics`, `moderation` |
| `community` | Questions, answers, votes, blocking | `core`, `accounts`, `academics`, `moderation` |

Content modules depend on `moderation`, never the reverse. Each content module registers its reportable types and how to hide them, so `moderation` needs no knowledge of specific content. `core` must stay small and contain no product rules.

## Code structure within a module

| Part | Purpose |
|---|---|
| Models | Data and database constraints |
| Services | Business rules and every state change |
| Selectors | Queries, including visibility rules |
| Policies | Permission decisions |
| Views and forms | Input, output and calls to the parts above |
| Templates | Presentation only |

Create a part only when a module needs it. Other modules call services and selectors, and do not write to another module's tables.

## Request rules

1. Views call a policy before reading or changing a protected object.
2. Selectors return only objects the current user may see. Hidden objects give "not found".
3. State changes use POST with CSRF protection and go through a service.
4. A service that changes several records uses one database transaction.
5. Work that calls an external service runs after the transaction is committed.
6. HTMX requests follow the same rules as full pages, and core journeys work without HTMX.

## Institution independence

- University-specific behaviour comes from database configuration.
- Code must not compare against a university name, identifier or domain.
- Verification methods implement one shared interface. The rest of the application asks only whether a user is currently verified for a university.
- The pilot is limited by enabling one university (FR-ACA-04).

## File handling

```text
Upload → private storage → type and malware checks → metadata removal
       → moderator review → published → short-lived download link
```

A failure at any step leaves the file private. Files are served from a separate domain as downloads, so they cannot run in the application's context.

## Search

PostgreSQL full-text search with accent-insensitive and trigram matching. Visibility rules apply inside the search query, not after it.

## Environments

| Environment | Data | Purpose |
|---|---|---|
| Local | Synthetic | Development |
| CI | Synthetic | Automated checks |
| Staging | Synthetic | Release checks; created in Phase 5 |
| Production | Real | Only after Gate B |

Configuration comes from environment variables. Production settings refuse to start with debug mode, default secrets or missing hosts.

## Repository structure

```text
StudentHub/
├── config/              settings, root URLs
├── apps/                the modules above
├── templates/           layouts and shared components
├── static/              styles, fonts, images, scripts
├── locale/              translations
├── tests/e2e/           Playwright journeys
├── ops/                 deployment, backup and restore
├── docs/
├── .github/workflows/
├── compose.yaml
├── Dockerfile
├── pyproject.toml
└── .env.example
```

Unit and integration tests sit beside each module. Folders are created in the phase that needs them.

Additional top-level items from Phase 1:

| Path | Purpose |
|---|---|
| `assets/css/` | Stylesheet source and design tokens (built into `static/css/`) |
| `ops/postgres/init/` | Creates the restricted application database role |
| `ops/dev/start.sh` | Development start-up |
| `ops/backup.sh`, `ops/restore.sh` | Local backup and restore |
| `ops/check_translations.py` | Translation completeness check |
| `ops/install_tailwind.sh` | Pinned, checksum-verified Tailwind installation |
| `uv.lock` | Locked dependency versions with hashes (ADR-020) |

Settings are split by environment in `config/settings/` (ADR-021); see [DEPLOYMENT.md](DEPLOYMENT.md).

## Growth path

| Signal | Response |
|---|---|
| Server consistently near its limits | Larger server |
| Database competes with the application | Separate or managed database |
| Job or cache load slows requests | Reopen DD-01 |
| Search misses its target after tuning | Reopen DD-02 |
| Mobile app approved | Reopen DD-04 and reuse the service layer |
