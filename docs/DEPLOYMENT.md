# Deployment

This document covers the local development environment, which exists now, and the production plan, which does not. **Public deployment is not approved** (ADR-013). No server, domain or external service has been created.

## Local development

### Requirements

- Docker Desktop with Docker Compose v2, tested with Docker 29.9.3
- Git
- On Windows, Git Bash for the backup and restore scripts

Python, Node.js and PostgreSQL do not need to be installed on the computer; everything runs in containers.

### Services

| Service | Purpose | Reachable from |
|---|---|---|
| `db` | PostgreSQL 18.7 with a persistent `db-data` volume | Compose network only; no published port |
| `web` | Builds assets, applies migrations, runs the Django development server | `http://127.0.0.1:8000` only |
| `css` | Rebuilds the stylesheet when templates or styles change | – |
| `e2e` | Browser tests; started only on request (`e2e` profile) | – |

### Database roles

The database container creates two roles:

| Role | Used by | Rights |
|---|---|---|
| Administrator | Database container and backup scripts only | Superuser |
| Application | Django | Owns the application database; not a superuser and cannot create roles |

The application role has `CREATEDB` locally, so the test runner can create its test database. A production role must not have it.

### Commands

The first command is needed only once.

| Task | Command |
|---|---|
| Create local configuration (first time) | `cp .env.example .env` |
| Start (build if needed) | `docker compose up -d --build` |
| Open the site | http://127.0.0.1:8000 |
| Component preview | http://127.0.0.1:8000/design/ |
| Follow logs | `docker compose logs -f web` |
| Stop, keeping data | `docker compose down` |
| Stop and delete all local data | `docker compose down -v` (cannot be undone) |
| Create a migration | `docker compose exec web python manage.py makemigrations` |
| Apply migrations | `docker compose exec web python manage.py migrate` |
| Show migration state | `docker compose exec web python manage.py showmigrations` |
| Create a local admin account | `docker compose exec web python manage.py createsuperuser` |
| Back up the local database | `bash ops/backup.sh` |
| Restore a local backup | `bash ops/restore.sh backups/<file>.dump` |
| Rebuild after dependency changes | `docker compose build` |
| Update the lock file | `docker compose run --rm --no-deps web uv lock`, then rebuild |

- Migrations also run automatically each time `web` starts, in development only.
- Local admin accounts must use synthetic details, for example `admin@example.com`. Django Admin is available only in development, at `/admin/`.
- In PowerShell, use `Copy-Item .env.example .env` for the first step.

### Backup and restore

- `ops/backup.sh` writes a compressed dump to `backups/`, which is excluded from Git, and checks that the dump can be read.
- `ops/restore.sh` asks for confirmation, stops `web`, restores in one transaction so a failure changes nothing, gives ownership to the application role and restarts `web`.
- These scripts are for local data only. Production backups are planned in Phase 5 (PV-08).

### Health endpoints

| Endpoint | Meaning | Failure response |
|---|---|---|
| `/health/live/` | The process is running; does not check the database | No response |
| `/health/ready/` | Database reachable and all migrations applied | `503 {"status": "unavailable"}` |

Neither endpoint reveals internal details. Both are excluded from HTTPS redirects, so a proxy can check them internally.

## Settings modules

| Module | Used for | Key behaviour |
|---|---|---|
| `config.settings.dev` | Local development | Debug, Django Admin and design preview on |
| `config.settings.test` | Automated tests | Fast password hasher; Admin off |
| `config.settings.prod` | Future production | Refuses insecure configuration; see below |

### Production safeguards

These checks run when production settings load, and the application refuses to start if any fails.

| Setting | Requirement |
|---|---|
| `DJANGO_SECRET_KEY` | At least 50 characters, varied, and without a development or test prefix |
| `DJANGO_ALLOWED_HOSTS` | Set, with no wildcard |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Only `https://` origins |
| `POSTGRES_PASSWORD` | At least 16 characters, without a development prefix |
| `DJANGO_DEBUG` | Not true |
| `DJANGO_ADMIN_ENABLED` | Not true, until staff two-factor authentication exists |

Production settings also enforce:
- HTTPS redirects
- One-year HSTS, including subdomains
- Secure cookies
- Hashed static file names

**Optional setting:** set `DJANGO_BEHIND_TLS_PROXY=true` only behind a proxy known to set `X-Forwarded-Proto`.

**Accepted exception:** HSTS preload is off, and Django's `security.W021` warning is silenced. Preloading is a hard-to-reverse browser commitment and is reconsidered in Phase 7.

## Production plan

This section is a plan only. Nothing here is approved for implementation before Phase 5, and nothing may be created without explicit approval.

| Item | Plan | Decision |
|---|---|---|
| Hosting | One EU server; managed or separate database when needed | ADR-011, DD-12 |
| Image | A dedicated production image: no development tools, non-root user, WSGI server | DD-14 |
| TLS and proxy | Reverse proxy terminating TLS, with request size limits | Phase 5 |
| Static files | Built and collected in the image, served by the proxy | Phase 5 |
| Migrations | Run as an explicit release step, never automatically | Phase 5 |
| Secrets | Injected by the environment; never in images or the repository | SECURITY.md |
| Backups | Encrypted, at a different provider, with restore drills | PV-08 |
| Monitoring | Health checks and alerts (NFR-OPS-03) | Phase 5 |

## Releases

No release process exists yet. Until the owner approves one:
- No commit is pushed to a remote.
- No image is published.
- No environment receives real users.
