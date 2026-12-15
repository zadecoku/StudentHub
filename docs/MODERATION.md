# Moderation

This document defines content rules and how moderators apply them. Role permissions are in [SECURITY.md](SECURITY.md), and stored records are in [DATABASE_DESIGN.md](DATABASE_DESIGN.md). The public community rules will be written from this plan in Phase 5, after legal review.

## Principles

- Safety comes before growth.
- Every decision follows a written rule and gives a reason.
- Every affected user can appeal.
- Moderators see only what they need.
- If moderators cannot keep up, submissions slow down or pause.

## Content rules

| Allowed | Not allowed |
|---|---|
| Your own notes, summaries and exercises | Scanned textbooks or copied publications |
| Openly licensed material, with credit | Lecturers' slides, exams or recordings without permission |
| Links to lawful, freely available sources | Links to pirated material |
| Help that explains a method | Answers to assessments in progress, or offers to do someone's work |
| Respectful disagreement | Harassment, hate, threats or sexual content |
| Official opportunities | Fees, scams or misleading offers |
| | Other people's personal data |

The treatment of past exams and other lecturer material is provisional (UQ-06). Until it is resolved, refuse it unless permission is clear.

## Review model

| Content | Review |
|---|---|
| Opportunities | An editor checks the official source before publication |
| Resources | Automatic checks, then moderator approval before publication |
| Questions and answers | Published immediately, with limits for new accounts and review after reports |

### Resource review checklist

1. The subject and title match the content.
2. The rights declaration is believable, and there are no signs of copying.
3. No personal data, such as student names, grades or signatures, is visible.
4. No assessment in progress is included.
5. The content is readable and useful.
6. No similar resource makes it redundant.

## Priorities

Targets are provisional (PV-05) until approved and tested with real moderators (AS-06). They start when the report is received.

| Priority | Examples | Target |
|---|---|---|
| Critical | Threat to life, sexual content involving a minor, exposed private data | Hide and escalate within 4 hours |
| High | Harassment, hate, scams, copyright claims | 24 hours |
| Normal | Spam, wrong category, low quality | 72 hours |

Reports never hide content automatically, because that could be used to silence people. Critical reports alert all available moderators.

## Report process

```text
Report → priority → moderator review → decision with reason
       → notice to the user → optional appeal → different reviewer
```

**Possible decisions:** no action, correct the category, hide, remove, warn, restrict or suspend.

Reporter identity is confidential. Reporters with an account are told when a decision is made, without private details.

## Sanctions

Steps and durations are provisional (PV-06).

| Step | Typical use | Who decides |
|---|---|---|
| Warning | First minor violation | Moderator |
| Restriction on contributing, 7 days | Repeated minor violations | Moderator |
| Restriction on contributing, 30 days | Serious or continued violations | Moderator |
| Permanent suspension | Severe harm or repeated serious violations | Administrator |

Steps may be skipped when there is a serious risk. Repeated valid copyright claims count as serious violations.

## Appeals

- A user can appeal each decision once, within 14 days (provisional, PV-06).
- A different moderator or administrator reviews it. The target is 7 days.
- The outcome and its reason are final within StudentHub and do not limit legal rights.
- A successful appeal restores the content and removes the related sanction.

## Copyright claims

1. The claimant identifies themselves, the work and the disputed content, and declares good faith. No account is needed.
2. The claim receives a reference number and high priority.
3. A moderator hides the content while reviewing a complete and credible claim.
4. The uploader is told and may respond.
5. An administrator decides, and both sides receive the result.

The legal requirements for claims, responses and deadlines must be confirmed (UQ-07).

## Escalation

Moderators do not investigate crimes or give crisis counselling. Before the pilot, the owner must document contacts for police, child protection, crisis support, the pilot university and the lawyer.

For suspected sexual content involving a minor: restrict access at once, do not download, copy or share it, and contact an administrator. The administrator follows the procedure agreed with the lawyer.

## Staffing

- At least two active moderators besides the developer are required before the pilot (RD-11).
- Moderators receive training, sign a confidentiality agreement and use two-factor authentication.
- Uploads pause when more than 50 resources are waiting or the oldest has waited more than 7 days. Both limits are settings and provisional (PV-07).
- Moderators may step away from distressing cases without giving a reason.

## Measures

Reported monthly without personal data: reports by category, median and 95th percentile response time, queue size, resource approval rate, appeal rate and successful appeals.
