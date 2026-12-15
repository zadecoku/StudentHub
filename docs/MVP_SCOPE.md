# MVP Scope

This document sets the boundary of the MVP. Detailed requirements are in [REQUIREMENTS.md](REQUIREMENTS.md), and delivery order is in [ROADMAP.md](ROADMAP.md).

## Goal

Show that students at one institution will use and contribute to a safe, reviewed source of opportunities and study material, on a platform ready for every Albanian university.

## Included

| Area | Included | Requirements |
|---|---|---|
| Public pages | Landing page, policies, simple home page | FR-PUB |
| Accounts | Registration, recovery, private profile, export, deletion | FR-ACC |
| Verification | Institutional email, configurable per university | FR-VER |
| Academic structure | Universities, optional faculties, programmes, subjects | FR-ACA |
| Opportunities | Editor-managed listings, search, saving | FR-OPP |
| Moderation | Reports, queue, decisions, sanctions, appeals, copyright claims, blocking | FR-MOD |
| Library | Reviewed PDFs and links, search, saving, helpful marks | FR-LIB |
| Q&A | Questions and answers within subjects | FR-COM |

## Releases

| Release | Contents | Audience |
|---|---|---|
| Closed pilot | Everything above except Q&A and blocking | Invited students at one institution |
| Public launch | The complete MVP | Students at enabled universities |

## Not included

| Excluded | Reason | Reference |
|---|---|---|
| Direct messages | Safety risk | ADR-008 |
| Social login | Third-party dependency and data sharing | Needs a new decision |
| General discussion forums | High moderation effort; Q&A comes first | After the MVP |
| Star ratings, personalised dashboard | Need real usage data | DD-10 |
| Office document uploads | Security risk | DD-11 |
| Dark mode | Tokens are prepared; design comes later | DD-05 |
| English interface | Text is prepared; translation comes later | DD-06 |
| Public API and mobile apps | No approved need | DD-04 |
| AI features | Cost and privacy | DD-03 |
| Study groups, mentorship, exchange, planner | Later modules | Phases 8–11 |
| Payments | Outside the mission of the first versions | – |

Excluded does not mean rejected. The long-term vision is unchanged.

## Scope change rule

A change to the MVP needs:

1. The problem it solves and the evidence for it.
2. Its effect on safety, privacy, cost and moderation.
3. What will be removed or delayed.
4. The owner's approval, recorded in DECISIONS.md.

Until then, the idea stays outside the MVP.
