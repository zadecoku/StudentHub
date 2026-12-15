# Handover

This guide explains how to resume work. It does not record progress; that is in [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md).

## Resume in five steps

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
| GitHub CLI, uv | Not installed |

There is no application to run yet. Setup commands will be added to `README.md` in Phase 1.

## Closing a session

- [ ] Work is saved, and unfinished parts are described
- [ ] Checks were run, and their real results reported
- [ ] `docs/PROJECT_STATUS.md` has the new state, next step and a session log entry
- [ ] New decisions and questions are in `docs/DECISIONS.md`
- [ ] `git status` contains no unexpected files
- [ ] Nothing was pushed without approval

## If something is unclear

- **Documents disagree:** use the owner listed in the table at the end of `AGENTS.md`, then correct the other document.
- **Code and documentation disagree:** do not guess. Report it and ask which is intended.
- **A decision is missing:** add it to the unresolved questions in `docs/DECISIONS.md`.
