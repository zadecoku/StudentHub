# Handover

This guide explains how to resume work. It does not record progress; that is in [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md).

## Latest checkpoint

Authoritative state is in `docs/PROJECT_STATUS.md`. As of 2026-12-15:

- `main` on GitHub ends with the commit `docs: complete Phase 1.2 GitHub publication milestone`.
- Tags: `v0.1.0` (Phase 1) and `v0.1.1` (Phase 1.1).
- Last milestone CI run: 49551580102, all jobs passed, 93 automated tests.
- Phases 0, 1, 1.1 and 1.2 are complete.
- **Next development target:** Phase 2, authentication and academic structure (`docs/ROADMAP.md`). It is **not yet approved**. When approved, start with the deferred privacy, security and data-model review of ADR-016 and ADR-017, on a branch such as `phase-2-accounts`.

## Resume in six steps

1. **Read the state:** `docs/PROJECT_STATUS.md`, especially the next step, known issues and session log.
2. **Read the rules:** `AGENTS.md`.
3. **Read the phase:** its section in `docs/ROADMAP.md` and the requirements it lists.
4. **Check the repository:**
   ```text
   git rev-parse --show-toplevel
   git status
   git log --oneline -10
   ```
   The first command must return the StudentHub folder. If it returns `C:/`, stop: Git is using the wrong repository. Do not modify the separate repository at `C:\`.
5. **Confirm approval:** check that the phase you are about to work on has been explicitly approved.
6. **Check the branch:** phase work stays on its branch. Do not merge into `main`, push, tag or change the remote without explicit approval. The version-control rules are in `AGENTS.md`.

## Prompt for a new session

> Read AGENTS.md, HANDOVER.md and docs/PROJECT_STATUS.md. Summarise the current phase, what is approved, what is unfinished and the next step. Do not change anything until I confirm.

To authorise a phase:

> Phase [number] is approved as defined in docs/ROADMAP.md, with these changes: [changes or "none"]. Commits are [allowed or not allowed]. Stop when the phase is complete.

## Development environment

| Tool | Found on 2026-12-14 |
|---|---|
| Windows 11 | Yes |
| Python | 3.14.3 |
| Docker | 29.9.3 |
| WSL | 3.0.5.0 |
| Git | 2.43.0 |
| Node.js | 26.13.1, not needed under ADR-018 |
| GitHub CLI, uv | Not installed on the host; uv runs inside the containers |

Everything runs in Docker. Run commands are in `README.md`; checks are in `docs/TESTING_STRATEGY.md`; backup, restore and settings are in `docs/DEPLOYMENT.md`. Copy `.env.example` to `.env` before the first start.

## Publishing an approved phase

Only after the owner has approved the phase and authorised publication:

1. Run every check in `docs/TESTING_STRATEGY.md` and update `docs/PROJECT_STATUS.md`, including limitations.
2. Confirm `git status --ignored` shows `.env`, backups, `evidence/` and generated files as ignored, not staged.
3. Commit with a Conventional Commit message on the phase branch.
4. Merge into `main` (fast-forward when possible) and add an annotated tag if the phase is a milestone.
5. Push with `git push origin main` and `git push origin <tag>`. Never use `--force`.
6. Check the CI run on GitHub and record its real result.

The remote `origin` is the owner's private GitHub repository (`main` and the version tags; development branches stay local). Authentication uses Git Credential Manager; never paste tokens or passwords into a session or a file.

This repository's Git email is set locally to the owner's GitHub noreply address, because GitHub refuses pushes that would publish a private address. Check it with `git config --local user.email` before committing. Do not change the global Git configuration.

CI runs on every push to `main` and on pull requests. Every job that calls `manage.py` must use `config.settings.test`: CI has no `DJANGO_SECRET_KEY`, by design, and development settings require one. Never add a real secret to the workflow to make a run pass.

## Visual evidence

Screenshots from phase reviews are kept in `evidence/<phase>/`, for example `evidence/phase-1.1/`. The folder is excluded from Git to keep the repository small, so it exists only on the machine where it was made; copy it elsewhere if it must be kept. File names state the viewport width and what is shown, for example `mobile-390-navigation-open.png`.

## Closing a session

- [ ] Work is saved, and unfinished parts are described
- [ ] Checks were run, and their real results reported
- [ ] `docs/PROJECT_STATUS.md` has the new state, next step and a session log entry
- [ ] New decisions and questions are in `docs/DECISIONS.md`
- [ ] If a phase was completed, the landing-page timeline (`ROADMAP_STEPS` in `apps/pages/content.py`) and its test match `docs/PROJECT_STATUS.md`
- [ ] `git status` contains no unexpected files
- [ ] Nothing was pushed without approval

## If something is unclear

- **Documents disagree:** use the owner listed in the table at the end of `AGENTS.md`, then correct the other document.
- **Code and documentation disagree:** do not guess. Report it and ask which is intended.
- **A decision is missing:** add it to the unresolved questions in `docs/DECISIONS.md`.
