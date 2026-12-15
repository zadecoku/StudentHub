# Database Design

This is the preliminary logical model. Field names and types are finalised with each phase's migrations. Personal data rules are in [PRIVACY.md](PRIVACY.md).

## Conventions

- Primary keys are internal. Public URLs use a non-sequential public identifier.
- Times are stored in UTC and shown in Albanian time.
- Fixed rules are enforced by database constraints as well as code.
- Reference data in use is deactivated, not deleted.
- The custom user model exists before the first migration.

## Relationship overview

```text
University ──< Faculty (optional)
    │             │
    └──────< Programme ──< ProgrammeSubject >── Subject >── University
    │
    ├── VerificationPolicy
    ├──< InstitutionEmailDomain
    └──< StudentVerification >── User ── Profile
                                  │
                                  ├──< RoleAssignment (optional University scope)
                                  ├──< Resource >── Subject
                                  ├──< Question >── Subject
                                  └──< Report

Report ──< ModerationAction ──< Appeal
User   ──< Sanction
```

## Academics

| Entity | Main fields | Rules |
|---|---|---|
| `University` | Name, short name, slug, public or private, city, enabled | Unique slug; enabled flag controls availability |
| `Faculty` | University, name, active | Unique name within a university |
| `Programme` | University, optional faculty, name, degree level, active | If a faculty is set, it belongs to the same university |
| `Subject` | University, name, optional code, active | Subjects are specific to a university |
| `ProgrammeSubject` | Programme, subject, study year | Unique pair; both belong to the same university |

Optional faculties support institutions that do not use them (FR-ACA-02). Degree levels are a configurable list.

## Accounts and verification

**Implemented in Phase 1:** `User` only, in migration `accounts.0001_initial`. Fields: internal ID, `public_id` (UUID), `email`, `password` (hash), `last_login`, `is_active`, `is_staff`, `is_superuser`, `date_joined`, plus Django's group and permission links. Email is unique, and a second constraint makes it unique regardless of case. Email confirmation, profiles, roles and verification are Phase 2.

| Entity | Main fields | Rules |
|---|---|---|
| `User` | Login email, password hash, email confirmed, active | Case-insensitive unique email |
| `Profile` | User, display name, optional university, programme and study year, visibility settings | One per user; private by default |
| `RoleAssignment` | User, role, optional university, granted by, dates | No university means platform-wide; moderators and editors only may be scoped |
| `PolicyAcceptance` | User, policy, version, time | Includes the age declaration |
| `VerificationPolicy` | University, enabled methods, validity period | One per university |
| `InstitutionEmailDomain` | University, domain, active | Exact domain match; unique |
| `StudentVerification` | User, university, method, status, address hash, domain, verified and expiry times | One active verification per address hash (ADR-016) |

**Verification states:** pending → verified → expired. A verification can also be revoked. `method` is an identifier for a registered method, so adding one does not require new columns on `User`.

## Opportunities

| Entity | Main fields | Rules |
|---|---|---|
| `Opportunity` | Type, title, summary, organiser, official link, deadline, eligible universities, status, checked by, checked at | Publishing requires a link and a check; no eligible university means open to all |
| `SavedOpportunity` | User, opportunity | Unique pair |

**States:** draft → published → archived. "Closed" is calculated from the deadline rather than stored.

## Library

| Entity | Main fields | Rules |
|---|---|---|
| `Resource` | Subject, uploader, title, description, type, licence, rights declaration, status, optional external link | Has a file or a link, never both; uploader may be empty after account deletion |
| `ResourceFile` | Resource, storage key, size, content hash, scan result | Storage key is random; hash supports duplicate detection |
| `SavedResource` | User, resource | Unique pair |
| `HelpfulMark` | User, resource | Unique pair; not the uploader |

**States**

| From | To | Trigger |
|---|---|---|
| Draft | Checking | Student submits |
| Checking | Pending review | Checks pass |
| Checking | Rejected | Checks find a problem |
| Pending review | Published or Rejected | Moderator decides |
| Published | Removed | Moderation or copyright decision |
| Any state before Removed | Withdrawn | Uploader withdraws |
| Removed or Rejected | Published | Appeal succeeds and checks have passed |

Links skip the file scan but follow the same review.

## Community

| Entity | Main fields | Rules |
|---|---|---|
| `Question` | Subject, author, title, body, status, accepted answer | Accepted answer belongs to the question |
| `Answer` | Question, author, body, status | – |
| `AnswerVote` | User, answer | Unique pair; not the author |
| `UserBlock` | Blocker, blocked | Unique pair; not oneself |

## Moderation and system

| Entity | Main fields | Rules |
|---|---|---|
| `Report` | Target, category, details, optional reporter, priority, status, scope university | Target type must be registered; guests have no reporter |
| `ModerationAction` | Report or target, actor, action, rule, reason, time | Append-only |
| `Sanction` | User, type, start, end, related action | End is required for temporary sanctions |
| `Appeal` | Action, appellant, text, status, reviewer, outcome | One per action; reviewer differs from the original actor |
| `CopyrightClaim` | Reference, claimant contact, work, target, declaration, status | No account required |
| `Notification` | User, type, target, read time | No sensitive content in the text |
| `AuditLog` | Actor, event, target, time, limited details | Append-only in the application; kept for the period in PRIVACY.md |

**Report states:** open → in review → resolved or dismissed.

## Index plan

Index foreign keys, filter columns and common sort orders. Add text-search and trigram indexes for resources and opportunities, and a partial index for open reports. Confirm with realistic synthetic data before adding more.

## Open points

- Whether subjects ever need sharing between universities. The current model keeps them separate, because curricula differ.
- How many historical verifications to keep after expiry. This depends on the retention review (UQ-03).
