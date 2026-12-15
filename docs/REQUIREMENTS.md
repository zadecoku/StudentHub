# Requirements

This document defines what the MVP must do and how each requirement is accepted. Scope boundaries are in [MVP_SCOPE.md](MVP_SCOPE.md), and phase content is in [ROADMAP.md](ROADMAP.md).

**Priority:** Must = required for its phase to be accepted. Should = expected, and may be postponed with the owner's approval. Could = only if time allows.

Time limits, sizes and performance targets in acceptance criteria are provisional where DECISIONS.md lists them as PV items.

**Phase** is the phase that delivers the requirement. **Depends on** lists requirements or questions that must be settled first. No requirement is implemented yet.

## Public pages

| ID | Requirement | Priority | Phase | Depends on | Acceptance criteria |
|---|---|---|---|---|---|
| FR-PUB-01 | Landing page presents the mission, main features and motto | Must | 1 | – | Page works from 320 px wide; meets NFR-A11Y-01; makes no claim of registered nonprofit status while UQ-01 is open |
| FR-PUB-02 | Terms, privacy notice, community rules and copyright policy are public | Must | 5 | UQ-03, UQ-06 | Each page shows a version and date; text has recorded legal approval |
| FR-PUB-03 | Signed-in home page shows saved items and upcoming deadlines | Should | 3 | FR-OPP-05 | A new user sees a helpful empty state; saved items appear in deadline order |

## Accounts

| ID | Requirement | Priority | Phase | Depends on | Acceptance criteria |
|---|---|---|---|---|---|
| FR-ACC-01 | Register with email and password | Must | 2 | – | Weak and known-breached passwords are refused; duplicate email gives no disclosure |
| FR-ACC-02 | Confirm email before using member features | Must | 2 | FR-ACC-01 | Link works once and expires after 24 hours |
| FR-ACC-03 | Log in, log out and end all sessions | Must | 2 | FR-ACC-02 | Password change ends all other sessions |
| FR-ACC-04 | Reset a forgotten password | Must | 2 | FR-ACC-02 | Response is identical for known and unknown emails; link works once and expires within 1 hour |
| FR-ACC-05 | Declare minimum age and accept current policies | Must | 2 | UQ-03 for final text | Registration fails without both; accepted version and time are stored; date of birth is not requested |
| FR-ACC-06 | Manage a minimal profile, private by default | Must | 2 | FR-ACA-01 | Another member cannot see programme or university unless the user shares them |
| FR-ACC-07 | Export personal data | Must | 2 | FR-ACC-03 | User receives a machine-readable file containing every category listed in PRIVACY.md |
| FR-ACC-08 | Delete the account | Must | 2 | ADR-017 | Requires password; personal data is removed within the period in PRIVACY.md; test proves no identifying field remains outside the exceptions listed there |
| FR-ACC-09 | Staff must use two-factor authentication | Must | 2 | FR-ACC-03 | A staff account without it cannot open any staff page, including Django Admin |
| FR-ACC-10 | Staff roles can be limited to one university | Must | 2 | FR-ACA-01 | Tests show a scoped moderator is refused outside their university |

## Student verification

| ID | Requirement | Priority | Phase | Depends on | Acceptance criteria |
|---|---|---|---|---|---|
| FR-VER-01 | Verify student status through institutional email | Must | 2 | FR-ACC-02, ADR-016 | Only configured domains are accepted; lookalike domains fail; link works once |
| FR-VER-02 | Configure verification policy per university | Must | 2 | FR-ACA-01 | An administrator adds a university and its domains without a code change |
| FR-VER-03 | Support additional methods later | Must | 2 | ADR-005 | A test-only method can be added without changing code that checks verified status |
| FR-VER-04 | Verification expires and can be renewed | Should | 2 | FR-VER-01 | Expired users keep member access but cannot contribute until renewal |
| FR-VER-05 | Prevent reuse of one institutional address | Must | 2 | ADR-016 | A second account using the same address is refused without naming the first |
| FR-VER-06 | Unverified members keep full read access | Must | 2 | FR-ACC-02 | They can browse, search, download, save and report; checked again as each feature is delivered |

## Academic structure

| ID | Requirement | Priority | Phase | Depends on | Acceptance criteria |
|---|---|---|---|---|---|
| FR-ACA-01 | Administrators manage universities, faculties, programmes and subjects | Must | 2 | – | All four can be created, edited and deactivated; items in use cannot be deleted |
| FR-ACA-02 | Institutions without faculties are supported | Must | 2 | FR-ACA-01 | A programme can belong directly to a university |
| FR-ACA-03 | A subject can belong to several programmes | Must | 2 | FR-ACA-01 | Each link has its own study year |
| FR-ACA-04 | Universities can be enabled individually | Must | 2 | FR-ACA-01 | Disabled universities do not appear in registration or filters; no code change is needed to enable one |

## Opportunities

| ID | Requirement | Priority | Phase | Depends on | Acceptance criteria |
|---|---|---|---|---|---|
| FR-OPP-01 | Editors create and edit opportunities | Must | 3 | FR-ACC-10 | Type, title, summary, official link and deadline (or "no deadline") are required |
| FR-OPP-02 | Opportunities are verified before publication | Must | 3 | FR-OPP-01 | Publishing records who checked the official source and when |
| FR-OPP-03 | Visitors browse, search and filter | Must | 3 | FR-OPP-01 | Filters by type, deadline and eligible university work together |
| FR-OPP-04 | Expired opportunities are shown as closed | Must | 3 | FR-OPP-01 | An item is closed from the first moment after its deadline in Albanian time |
| FR-OPP-05 | Members save opportunities | Should | 3 | FR-ACC-02 | Saving twice creates one entry; saved items are visible only to their owner |

## Moderation

| ID | Requirement | Priority | Phase | Depends on | Acceptance criteria |
|---|---|---|---|---|---|
| FR-MOD-01 | Anyone can report public content | Must | 3 | – | Guests and members can report; reporter identity is never shown to the reported user |
| FR-MOD-02 | Moderators work through a prioritised queue | Must | 3 | FR-ACC-10 | Queue shows only items in scope, ordered by priority and age |
| FR-MOD-03 | Every decision is recorded with a reason | Must | 3 | FR-MOD-02 | Actor, action, reason, target and time are stored and cannot be edited in the application |
| FR-MOD-04 | Affected users are told about decisions | Must | 3 | FR-MOD-03 | Notice names the rule, the action and how to appeal |
| FR-MOD-05 | Users can appeal | Must | 3 | FR-MOD-04 | The original decision-maker cannot resolve the appeal |
| FR-MOD-06 | Accounts can be warned, restricted or suspended | Must | 3 | FR-MOD-03 | Temporary sanctions end automatically; only administrators can suspend permanently |
| FR-MOD-07 | Copyright owners can request removal without an account | Must | 4 | UQ-06, UQ-07 for final text | Claim produces a reference and a queue entry; outcome is sent to both sides |
| FR-MOD-08 | Staff cannot review their own content | Must | 3 | FR-MOD-02 | Attempt is refused on the server |
| FR-MOD-09 | Members can block other members | Must | 6 | FR-COM-01 | Blocked user's posts are hidden from the blocker and they cannot answer the blocker's questions; no notice is sent |

## Resource library

| ID | Requirement | Priority | Phase | Depends on | Acceptance criteria |
|---|---|---|---|---|---|
| FR-LIB-01 | Verified students submit PDF resources | Must | 4 | FR-VER-01, FR-MOD-02 | Subject, title, type, licence and rights declaration are required; non-PDF and files over 20 MB are refused |
| FR-LIB-02 | Verified students submit links to external resources | Should | 4 | FR-LIB-01 | Only HTTPS links are accepted; links follow the same review |
| FR-LIB-03 | Files are checked automatically | Must | 4 | DD-09 | Infected test file is blocked; a scanner failure keeps the file private |
| FR-LIB-04 | A moderator approves each resource before publication | Must | 4 | FR-LIB-03 | Unapproved resources return "not found" to everyone except the uploader and in-scope staff |
| FR-LIB-05 | Visitors search and filter resources | Must | 4 | FR-LIB-04 | Filters by university, faculty, programme, year and subject; searching "gjeometri" and "matematike" also finds titles with ë or ç variants |
| FR-LIB-06 | Files are delivered privately | Must | 4 | FR-LIB-04 | Direct storage access fails; download link expires within 5 minutes |
| FR-LIB-07 | Members save resources | Should | 4 | FR-LIB-04 | Same rules as FR-OPP-05 |
| FR-LIB-08 | Members mark resources as helpful | Should | 4 | FR-LIB-04 | One mark per member; uploaders cannot mark their own |
| FR-LIB-09 | Identical files are detected | Should | 4 | FR-LIB-01 | Reviewer sees a warning and a link to the existing resource |
| FR-LIB-10 | Uploaders can withdraw their resources | Must | 4 | FR-LIB-01 | Public access ends immediately |
| FR-LIB-11 | File metadata is removed | Must | 4 | FR-LIB-03 | Published test file contains no author name or software metadata |

## Subject Q&A

| ID | Requirement | Priority | Phase | Depends on | Acceptance criteria |
|---|---|---|---|---|---|
| FR-COM-01 | Verified students ask questions within a subject | Must | 6 | FR-VER-01, FR-MOD-02 | Title, body and subject are required; similar questions are suggested |
| FR-COM-02 | Verified students answer | Must | 6 | FR-COM-01 | Answers appear without exposing private profile data |
| FR-COM-03 | The asker accepts one answer | Should | 6 | FR-COM-02 | Accepting another replaces the first |
| FR-COM-04 | Members vote on answers | Should | 6 | FR-COM-02 | One vote each; no self-votes |
| FR-COM-05 | Authors edit and delete their posts | Must | 6 | FR-COM-01 | Edited posts are labelled; deletion does not expose removed text |
| FR-COM-06 | New accounts have stricter limits | Must | 6 | NFR-SEC-04 | Limits are configurable and tested |

## Security and privacy

How these are met is described in [SECURITY.md](SECURITY.md) and [PRIVACY.md](PRIVACY.md).

| ID | Requirement | Priority | Phase | Depends on | Acceptance criteria |
|---|---|---|---|---|---|
| NFR-SEC-01 | Permissions are enforced on the server for every object | Must | 1 onward | – | Tests cover allowed and refused access for each role on each protected view |
| NFR-SEC-02 | No secrets in the repository | Must | 1 onward | – | Secret scan passes in CI; production refuses to start with missing or default secrets |
| NFR-SEC-03 | User content cannot run scripts | Must | 1 onward | – | Content security policy blocks inline scripts; injection tests pass for every user text field |
| NFR-SEC-04 | Sensitive actions are rate limited | Must | 2 onward | – | Login, registration, reset, verification, reporting and uploads return a clear limit response |
| NFR-SEC-05 | Dependencies are checked for known vulnerabilities | Must | 1 onward | – | CI fails on a high or critical issue without a recorded exception |
| NFR-PRV-01 | Only documented personal data is stored | Must | 2 onward | – | Every personal field appears in the PRIVACY.md inventory |
| NFR-PRV-02 | No third-party tracking, advertising or remote assets | Must | 1 onward | – | Browser test finds no requests to unapproved domains |
| NFR-PRV-03 | Development and tests use synthetic data only | Must | 1 onward | – | Fixtures use reserved domains such as `example.com`; review confirms no real person |

## Quality

| ID | Requirement | Priority | Phase | Depends on | Acceptance criteria |
|---|---|---|---|---|---|
| NFR-A11Y-01 | Interface targets WCAG 2.2 AA | Must | 1 onward | – | No automated violations on key pages; manual keyboard and screen reader check per phase |
| NFR-UX-01 | Mobile-first with complete states | Must | 1 onward | – | Key pages work from 320 px; loading, empty, error and success states exist where relevant |
| NFR-I18N-01 | Interface text is translatable and Albanian is complete | Must | 1 onward | – | CI fails on missing Albanian translations |
| NFR-PERF-01 | Pages are fast at pilot scale | Should | 5 | AS-05 | 95% of page responses take under 500 ms with 50 simultaneous simulated users |
| NFR-PERF-02 | Search is fast at pilot scale | Should | 5 | AS-04 | 95% of searches take under 800 ms with 10,000 synthetic resources |
| NFR-OPS-01 | Development setup is reproducible | Must | 1 | – | Fresh clone runs with one documented command in under 15 minutes, excluding the Docker image download |
| NFR-OPS-02 | Data can be recovered | Must | 5 | DD-12 | Restore drill meets the targets in SECURITY.md |
| NFR-OPS-03 | Failures are visible | Must | 5 | DD-12 | Test failure triggers an alert; logs contain no passwords, tokens or message bodies |
| NFR-TEST-01 | Behaviour is covered by automated tests | Must | 1 onward | – | Each Must requirement has at least one test naming its ID |
