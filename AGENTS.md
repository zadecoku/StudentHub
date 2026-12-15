# Engineering Instructions

These instructions apply to every person and AI agent working on StudentHub. This is the central source. If another document conflicts with it on working practice, this one applies.

## Before starting

1. Read [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md) for the current phase and what is approved.
2. Read the current phase in [docs/ROADMAP.md](docs/ROADMAP.md) and its requirements in [docs/REQUIREMENTS.md](docs/REQUIREMENTS.md).
3. Check [docs/DECISIONS.md](docs/DECISIONS.md). Follow Approved decisions. Do not treat Proposed ones as settled.
4. Inspect existing files before modifying them.
5. Run `git status` and protect any work you did not create.

## Working rules

- Work on one approved phase at a time.
- Do not silently expand scope. Propose additions separately.
- Stop at the end of each approved phase and wait for approval.
- Do not introduce unnecessary dependencies. For each new one, state its purpose, maintenance state and alternative.
- Ask when a missing decision would change the result. Otherwise make a reasonable choice and report it.
- Update documentation after each completed phase.
- Report incomplete work and known limitations explicitly.
- Never claim that tests passed unless they were executed successfully. Report the command and its result.

## Actions that need explicit approval

- Starting a phase
- Committing
- Pushing to any remote repository, every time
- Creating or configuring external services, or spending money
- Deploying, or allowing real users to register
- Adding a verification method, tracking, analytics or a new type of personal data
- Destructive actions on data or Git history
- Changing an Approved decision

Approval for one action does not extend to the next.

## Data and security

- Never hardcode secrets, or print them in logs, output or documentation.
- Never use real personal information in development fixtures, tests or examples. Use invented names and reserved domains such as `example.com`.
- Never collect national identification numbers, student card photographs or similar documents.
- Check permissions on the server for every protected object.
- When a check fails or is uncertain, keep the data private.
- Record every new personal data field in [docs/PRIVACY.md](docs/PRIVACY.md).
- Follow the controls and phase checklist in [docs/SECURITY.md](docs/SECURITY.md).

## Architecture

- Follow the module boundaries in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).
- Put business rules in services, queries in selectors and permission decisions in policies. Keep views thin and templates free of rules.
- Never put a university name, domain or rule in application logic.
- Prefer Django's built-in features to new code or packages.
- Add an abstraction only when a current requirement needs it.

## Code

- Use English for code, comments, documentation and commit messages.
- Use type hints for functions shared between modules.
- Choose clear names over comments. Use comments to explain why.
- Keep changes small and focused. Do not mix unrelated clean-up with a feature.
- Review generated migrations before applying them. Never edit a migration that others have applied.

## Interface

- Student-facing pages never use the default Django Admin appearance.
- Design for small screens first.
- Use named design tokens, never raw colour values. Accessible values are in ADR-014.
- Target WCAG 2.2 AA: semantic HTML, visible focus, keyboard access, labels and sufficient contrast.
- Provide loading, empty, error and success states.
- Mark all interface text for translation and provide natural Albanian, with correct ë and ç.
- Load no fonts, scripts or images from third parties.

## Testing

- Include appropriate automated tests for implemented functionality.
- Name the requirement ID in the related tests.
- Test refused access as well as allowed access.
- For a bug, first add a test that reproduces it.
- Never weaken or skip a test to obtain a pass without reporting it.

Exact commands for tests, linting, type checks and scans are in [docs/TESTING_STRATEGY.md](docs/TESTING_STRATEGY.md).

## Git

- `main` holds only approved, tested and stable checkpoints. Nothing reaches it before its phase or subphase has been reviewed, tested and approved.
- Do development on a descriptive branch when appropriate, for example `phase-2-accounts`.
- Use [Conventional Commits](https://www.conventionalcommits.org/): `feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:` or `ci:`, then what changed and why.
- Publish each approved phase or subphase to GitHub only after the owner explicitly authorises that publication. Development branches are not published unless the owner asks.
- Mark significant milestones with annotated, semantic version tags such as `v0.1.0`. Check the target commit first, and never move or overwrite an existing tag.
- Never force push, and never rewrite published history.
- Never commit secrets, personal data, `.env` files, local configuration, user uploads, database backups or dumps, or screenshots of real people.
- Never publish unfinished or unapproved functionality.
- Record known limitations and unresolved requirements in `docs/PROJECT_STATUS.md` before each publication.

## Ending a session

1. Run the relevant checks and report the actual results.
2. Update PROJECT_STATUS.md: state, unfinished work, limitations and session log.
3. Record new decisions and questions in DECISIONS.md.
4. Follow the closing steps in [HANDOVER.md](HANDOVER.md).
5. Stop if the phase is complete.

## Where information belongs

Each fact has one home. Link to it instead of copying it.

| Information | Document |
|---|---|
| Mission and commitments | `docs/PROJECT_VISION.md` |
| What is in or out of the MVP | `docs/MVP_SCOPE.md` |
| Requirements and acceptance | `docs/REQUIREMENTS.md` |
| Phases and gate definitions | `docs/ROADMAP.md` |
| Current state and readiness items | `docs/PROJECT_STATUS.md` |
| Decisions, assumptions and questions | `docs/DECISIONS.md` |
| System structure | `docs/ARCHITECTURE.md` |
| Data model and states | `docs/DATABASE_DESIGN.md` |
| Controls and role permissions | `docs/SECURITY.md` |
| Personal data and legal findings | `docs/PRIVACY.md` |
| Content rules and process | `docs/MODERATION.md` |
| Costs | `docs/COST_ESTIMATION.md` |
