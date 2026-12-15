# StudentHub

**Connect. Learn. Grow.**
*Nga studentët, për studentët.*

StudentHub is a planned nonprofit educational platform for university students in Albania. It will bring together verified opportunities, reviewed study material and subject-based help, free for students and without advertising.

> **Status:** early development. A local foundation exists; there is no public site and registration is not open. See [project status](docs/PROJECT_STATUS.md).

## What the MVP will offer

- Scholarships, internships, exchanges and other opportunities from official sources
- A library of student-contributed resources, reviewed before publication
- Questions and answers organised by subject
- Private profiles by default, reporting, appeals and human moderation

The full boundary is in [MVP scope](docs/MVP_SCOPE.md).

## Technology

Python 3.14, Django 5.2 LTS, Tailwind CSS 4, PostgreSQL 18 and Docker, tested with Pytest and Playwright. HTMX follows when the first feature needs it. The reasons are in [decisions](docs/DECISIONS.md).

## Documentation

| Topic | Document |
|---|---|
| Mission and long-term vision | [Project vision](docs/PROJECT_VISION.md) |
| MVP boundary | [MVP scope](docs/MVP_SCOPE.md) |
| Requirements | [Requirements](docs/REQUIREMENTS.md) |
| Phases and readiness gates | [Roadmap](docs/ROADMAP.md) |
| Current state | [Project status](docs/PROJECT_STATUS.md) |
| Decisions and open questions | [Decisions](docs/DECISIONS.md) |
| System structure | [Architecture](docs/ARCHITECTURE.md) |
| Data model | [Database design](docs/DATABASE_DESIGN.md) |
| Security | [Security](docs/SECURITY.md) |
| Personal data | [Privacy](docs/PRIVACY.md) |
| Content rules | [Moderation](docs/MODERATION.md) |
| Costs | [Cost estimation](docs/COST_ESTIMATION.md) |
| Design system | [Design system](docs/DESIGN_SYSTEM.md) |
| Tests and checks | [Testing strategy](docs/TESTING_STRATEGY.md) |
| Running and operating | [Deployment](docs/DEPLOYMENT.md) |

## Working on the project

Start with [HANDOVER.md](HANDOVER.md) and follow [AGENTS.md](AGENTS.md).

### Run locally

You need Docker with Compose. Nothing else is installed on your computer.

```sh
cp .env.example .env            # development-only values; never reuse them elsewhere
docker compose up -d --build    # database, web server and stylesheet watcher
```

Open <http://127.0.0.1:8000/>. The site is available only on this computer. The first build downloads images and takes several minutes.

```sh
docker compose exec web pytest                      # unit and integration tests
docker compose --profile e2e run --rm e2e           # browser and accessibility tests
docker compose down                                 # stop; add -v to delete the local database
```

All checks are listed in [Testing strategy](docs/TESTING_STRATEGY.md); backup and restore are in [Deployment](docs/DEPLOYMENT.md).

## Licence

No licence has been chosen (UQ-12). Until then, no permission to reuse this work is granted.
