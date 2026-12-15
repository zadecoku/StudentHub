# Security

This document defines security controls and roles. Personal data handling is in [PRIVACY.md](PRIVACY.md), and content rules are in [MODERATION.md](MODERATION.md). These controls are planned and not yet implemented.

## Implementation status

| Control | State after Phase 1 |
|---|---|
| CSRF protection | Enabled; custom expiry page |
| Content security policy and Permissions-Policy | Enabled on every response (ADR-022) |
| Clickjacking, MIME sniffing, referrer and opener headers | Enabled |
| Host validation | Explicit allowed hosts; production refuses wildcards |
| Cookies | `HttpOnly` and `SameSite=Lax`; `Secure` in production |
| HTTPS and HSTS | Production settings only; preload deferred (DD-15) |
| Password storage | Argon2id first; validators set (length provisional, PV-04) |
| Production safeguards | Refuses missing or insecure critical settings (DEPLOYMENT.md) |
| Secrets | Environment only; `.env` excluded from Git; scanned with gitleaks |
| Dependencies | Locked with hashes; audited with pip-audit |
| Database access | Restricted application role (ADR-024) |
| Django Admin | Development only, until two-factor authentication (FR-ACC-09) |
| Logging | Console logs without request bodies; health failures logged without connection details |
| Synthetic data | Fixtures use `example.com` addresses only |
| Rate limiting, two-factor authentication, uploads | Not yet built; Phases 2 and 4 |

## What we protect against

| Threat | Main defence |
|---|---|
| Account takeover | Strong password storage, rate limits, session control |
| Staff account compromise | Required two-factor authentication, scoped roles |
| Access to another person's data | Permission check on every object |
| Malicious uploads | PDF only, scanning, review, separate domain |
| Scripts in user content | Automatic escaping, content security policy |
| Spam and mass registration | Rate limits, email confirmation, verification |
| Data loss | Encrypted off-site backups and restore drills |
| Staff misuse | Audit log, no self-review, limited data access |
| Compromised dependency | Few dependencies, pinned versions, scanning |

## Roles and permissions

| Action | Guest | Member | Verified student | Moderator | Editor | Administrator |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Browse, search and download | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Report content, claim copyright | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Save items, mark as helpful, vote | – | ✓ | ✓ | ✓ | ✓ | ✓ |
| Submit resources, ask and answer | – | – | ✓ | If verified | If verified | If verified |
| Review resources and reports | – | – | – | In scope | – | ✓ |
| Temporarily restrict accounts | – | – | – | In scope | – | ✓ |
| Permanently suspend accounts | – | – | – | – | – | ✓ |
| Manage opportunities | – | – | – | – | In scope | ✓ |
| Manage institutions, roles and policies | – | – | – | – | – | ✓ |
| Read the audit log | – | – | – | – | – | ✓ |

- A **member** has a confirmed login email. A **verified student** also holds a current student verification.
- Verification is a status, not a role. Staff roles are added separately and can be limited to one university.
- Nobody reviews their own content or resolves an appeal against their own decision.
- Moderators do not see email addresses. Administrators see them only when needed, and that access is logged.
- Hiding a button is not a permission check.

## Controls

### Authentication and sessions

- Argon2id password hashing, a 12-character minimum (provisional, PV-04), support for long passphrases and no forced rotation.
- Breached-password check that does not send the password or its full hash to a third party.
- Server-side sessions with `Secure`, `HttpOnly` and `SameSite` cookies.
- A new session identifier after login, and other sessions end after a password change.
- Single-use, expiring links for confirmation, verification and recovery.
- Identical responses whether or not an account exists.
- Time-based one-time codes with recovery codes for all staff.

### Web application

- Django CSRF protection on every state-changing request.
- Automatic template escaping. User text is plain text or a small, sanitised subset of formatting.
- A strict content security policy with no inline scripts, and HTMX configured to work without dynamic code evaluation.
- Database access through the ORM. Raw SQL needs parameters and review.
- Redirects only to approved internal addresses.
- HTTPS only, with strict transport security and framing protection.

### Uploads

- Content check as well as extension, a 20 MB limit (provisional, PV-04) and a page limit.
- Random storage names, and the original file name is never used as a path.
- Processing runs without network access and with time and memory limits.
- Delivery as an attachment from a separate domain through short-lived links.

### External links

- Links to other sites are labelled and protected with `rel="noopener nofollow"`.
- The server does not fetch user-supplied addresses in the MVP, which avoids attacks on internal services.

### Rate limits

Applied per account and per network address to login, registration, recovery, verification, reporting, search and submission. Limits are settings. University networks share addresses, so address limits must not lock out a whole campus.

### Secrets and dependencies

- Secrets come from the environment and never from the repository.
- `.env.example` contains names and safe placeholders only.
- A leaked secret is replaced immediately. Removing it from Git history is not enough.
- CI scans for secrets and vulnerable dependencies.

### Logging

Security events are recorded: logins, failed logins, role changes, data exports, deletions and staff decisions. Logs never contain passwords, tokens, full email addresses or private text.

## Backup and recovery

Targets are provisional (PV-08).

| Item | Target |
|---|---|
| Frequency | Daily, for the database and files |
| Maximum data loss | 24 hours |
| Maximum recovery time | 8 hours |
| Encryption | Before leaving the server, with the key stored separately |
| Location | A different provider from production |
| Restore drill | Before the pilot, then every three months |

Backups follow the retention period in PRIVACY.md. Deletions made after a backup must be reapplied after a restore.

## Incident response

1. **Contain:** limit access, revoke sessions or keys, and preserve evidence.
2. **Assess:** identify what happened, whose data is involved and the level of risk.
3. **Notify:** the data controller decides on legal notifications. The deadline is in PRIVACY.md.
4. **Recover:** fix the cause, restore service and monitor.
5. **Learn:** write a blame-free review with dated actions.

Named contacts and a tested runbook are required before the closed pilot (RD-10).

## Security review checklist

Used at the end of each phase and in full during Phase 5:

- [ ] Every new view has allowed and refused permission tests
- [ ] New input is validated, and output is escaped
- [ ] New sensitive actions are rate limited and logged
- [ ] New personal data is justified and documented
- [ ] No secrets or real personal data were added
- [ ] New dependencies are justified, maintained and scanned
- [ ] Failure leaves data private
