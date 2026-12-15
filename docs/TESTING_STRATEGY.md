# Testing Strategy

This document defines how StudentHub is tested and the exact commands to run. Requirements and their acceptance criteria are in [REQUIREMENTS.md](REQUIREMENTS.md).

## Principles

- Each Must requirement has at least one test, and the test file or test names its requirement ID.
- Permission tests check refused access as well as allowed access.
- Tests use synthetic data only, with reserved domains such as `example.com`.
- Tests run against PostgreSQL, the same engine as every other environment, never SQLite.
- A bug fix starts with a test that reproduces the bug.
- Never skip or weaken a test to get a pass without reporting it.
- Automated accessibility checks find some problems; they do not prove WCAG conformance.

## Test layers

| Layer | Location | Tool | Runs |
|---|---|---|---|
| Unit and integration | `apps/<module>/tests/` | Pytest with pytest-django | Every change; default `pytest` |
| Browser (end to end) | `tests/e2e/` | Playwright with axe-core | `pytest -m e2e` |
| Settings safeguards | `apps/core/tests/test_security.py` | Subprocesses with production settings | Default `pytest` |
| Static checks | Whole repository | Ruff, mypy | Every change |
| Translations | `locale/` | `ops/check_translations.py` | Every change |
| Security scans | Dependencies, files and history | pip-audit, gitleaks | Every change in CI |

The test settings module (`config.settings.test`) is set with `--ds` in `pyproject.toml`. It deliberately overrides `DJANGO_SETTINGS_MODULE`, which the development container sets to development settings.

## Commands

Run these from the project folder while the development stack is running (`docker compose up -d`).

| Check | Command |
|---|---|
| Unit and integration tests | `docker compose exec web pytest` |
| One test file | `docker compose exec web pytest apps/core/tests/test_health.py` |
| Browser tests | `docker compose --profile e2e run --rm e2e` |
| Formatting check | `docker compose exec web ruff format --check .` |
| Apply formatting | `docker compose exec web ruff format .` |
| Lint | `docker compose exec web ruff check .` |
| Type check | `docker compose exec web mypy .` |
| Missing migrations | `docker compose exec web python manage.py makemigrations --check --dry-run --settings=config.settings.test` |
| Update translation catalogue | `docker compose exec web python manage.py makemessages -l sq --ignore=.venv --ignore=staticfiles --no-obsolete` |
| Translation completeness | `docker compose exec web python ops/check_translations.py` |
| Dependency vulnerabilities | `docker compose exec web pip-audit --progress-spinner off --path /opt/venv/lib/python3.14/site-packages` |
| Secret scan, files | `docker run --rm -v "${PWD}:/repo:ro" ghcr.io/gitleaks/gitleaks:v8.30.1 dir /repo --redact` |
| Secret scan, history | `docker run --rm -v "${PWD}:/repo:ro" ghcr.io/gitleaks/gitleaks:v8.30.1 git /repo --redact` |

**Notes**

- The browser image builds on first use and takes several minutes, because it includes Chromium.
- The browser tests need the stylesheet. It is built when `web` starts and rebuilt by the `css` service.
- In Git Bash on Windows, prefix the `docker run` scan commands with `MSYS_NO_PATHCONV=1` and use `"$(pwd -W)"` instead of `${PWD}`.

## Continuous integration

`.github/workflows/ci.yml` runs three jobs on pushes to `main` and on pull requests.

| Job | Contents |
|---|---|
| Quality | Formatting, lint, type check, translation completeness |
| Tests | Migrations check, unit and integration tests, browser tests |
| Security | Dependency audit and secret scan of the full history |

All actions are pinned to commit SHAs, and the workflow has read-only repository permission.

**The workflow has not yet run on GitHub**, because no remote repository exists. It has been checked with `actionlint`, and its commands have been run locally in the containers. CI uses a database superuser, since service containers cannot run the initialisation script; local development uses the restricted role.

## Browser test coverage

| Area | Tests |
|---|---|
| Content | Albanian headline, language attribute, title |
| Assets | Stylesheet and self-hosted fonts load; no request leaves the site; no cookies |
| Responsive layout | No horizontal scrolling at 320, 375, 768, 1024 and 1440 px |
| Navigation | Mobile menu opens and closes, closes on Escape and on link selection, and works without JavaScript; desktop shows links without a toggle |
| Keyboard | Skip link is first and moves focus; focus is visible; all controls reachable |
| Automated accessibility | axe-core with WCAG 2.0, 2.1 and 2.2 A and AA rules on the landing page (mobile and desktop), 404 page and design preview |

## Manual checks for each phase

These checks are not automated and must be recorded in PROJECT_STATUS.md when performed.

- [ ] Screen reader pass, using NVDA with Firefox or VoiceOver with Safari
- [ ] 200% browser zoom, and text spacing overrides
- [ ] Real phone check on a low-end Android device
- [ ] Albanian copy reviewed by a native speaker
- [ ] Security checklist in SECURITY.md

## Coverage gaps

- Visual regression testing is not set up. Screenshots are reviewed manually at phase review.
- Performance and load tests start in Phase 5 (NFR-PERF-01, NFR-PERF-02).
- Cross-browser tests use Chromium only. Firefox and WebKit are added before the closed pilot.
