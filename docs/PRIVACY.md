# Privacy

This document is the internal plan for handling personal data. It is **not** the public privacy notice and **not** legal advice. Every legal interpretation needs independent review (UQ-03).

The data controller is **not confirmed** (UQ-02). Until Gate B is passed, only synthetic data may be used.

## Principles

1. Collect only what a feature needs.
2. Keep profiles private by default.
3. Explain data use in clear Albanian.
4. Delete data when its purpose ends.
5. No advertising, sale of data, third-party tracking or profiling.
6. Give users control without needing to contact support.

## Data never collected

National identification numbers, student card photographs, identity documents, dates of birth, phone numbers, home addresses, grades, precise location, and information about health, religion, ethnicity, politics or sexuality.

Users might still include such details in free text or files. Forms must warn against it, and moderators remove it.

## Data inventory

Retention periods are provisional (PV-01) pending approval and legal review. The legal basis column is for the lawyer to confirm.

| Data | Purpose | Visible to | Proposed retention | Suggested legal basis |
|---|---|---|---|---|
| Login email | Login and essential notices | User; administrators when needed | Life of account | Service agreement |
| Password hash | Login | Nobody | Life of account | Service agreement |
| Display name | Attribution | Other users, on contributions | Life of account | Service agreement |
| University, programme, year | Relevant content | User, unless shared | Life of account | Service agreement |
| Institutional email hash and domain | Student verification | Nobody in the interface | Until expiry plus 12 months, or account deletion | Legitimate interest or service agreement |
| Policy and age declarations | Proof of acceptance | Administrators | Life of account plus 12 months | Legal obligation or legitimate interest |
| Saved items, votes and blocks | Requested features | User | Until removed or account deletion | Service agreement |
| Contributions | Sharing knowledge | Public after approval | Until withdrawn | Service agreement |
| Reports and decisions | Safety and fairness | In-scope staff | 24 months after closing | Legitimate interest |
| Copyright claims | Handling claims | Assigned staff | 36 months after closing | Legal obligation or legitimate interest |
| Audit log | Accountability | Administrators | 24 months | Legitimate interest |
| Security logs with network address | Abuse prevention | Administrators | 30 days | Legitimate interest |
| Session records | Keeping users logged in | User | 14 days after last use | Service agreement |
| Backups | Recovery | Administrators | 30 days | Legitimate interest |

An institutional address is used once to send the verification link. It is not stored after the message is sent (ADR-016). A keyed hash is still treated as personal data.

## User rights

| Right | How it is provided | Deadline |
|---|---|---|
| Access and portability | Self-service export (FR-ACC-07) | Immediate where possible; 30 days at most |
| Correction | Profile settings | Immediate |
| Deletion | Account settings (FR-ACC-08) | Live data within 7 days; backups expire within 30 days (provisional, PV-02) |
| Objection, restriction and questions | Contact address, to be named | 30 days |

Law 124/2024 sets 30 days for access and erasure requests. Whether backup expiry on the schedule above is acceptable must be confirmed (UQ-03).

### Account deletion

1. The user confirms with their password and chooses what happens to contributions (ADR-017).
2. Access ends immediately.
3. Profile, email, verification data, saved items, votes and blocks are erased.
4. Contributions are erased or lose their attribution.
5. Moderation and audit records are kept for their stated period without name or email, unless the lawyer confirms that a suspended account needs a limited identifier to prevent evasion.

## Younger users

The service is planned for people aged 16 and over (ADR-009, provisional). Some users may be 16 or 17, and we do not know which ones. The same protections therefore apply to everyone: private profiles, no direct messages, no public contact details and no suggestions of people to meet. If an account is found to belong to someone under 16, it is suspended and referred to the data controller.

## Service providers

No provider is approved yet. Before use, each one needs a documented purpose, data location, processing agreement, deletion terms and owner approval. EU processing is preferred (ADR-011).

## Legal findings

These were checked on 2026-12-14. Findings marked **Read** come from the [English translation of Law 124/2024](https://idp.al/wp-content/uploads/2025/04/Law-no.124-2024-DP.pdf) published by the Commissioner. Findings marked **Reported** come from secondary sources.

| Finding | Basis | Effect on StudentHub |
|---|---|---|
| Consent-based online processing is lawful from age 16; below that, parental consent is needed (Art. 8) | Read | Basis for ADR-009 |
| Breaches must be notified within 72 hours of awareness, unless a risk is unlikely (Art. 29) | Read | Incident process and RD-10 |
| High-risk processing needs an impact assessment beforehand (Art. 31) | Read | RD-05 |
| If a high risk remains, the Commissioner must be consulted; an opinion can take 60 days plus a 45-day extension (Art. 32) | Read | Start the assessment early |
| Articles 29(3), on informing affected people, 31 and 32 take effect two years after publication (Art. 101) | Read | Expected to apply before any pilot; plan to inform affected people regardless |
| The law was published on 17 January 2025, so those articles apply from about 17 January 2027 | [Reported](https://kpmg.com/al/en/insights/2025/02/new-law-on--personal-data-protection-.html) | Confirm the exact date |
| A data protection officer is required for certain large-scale monitoring or sensitive processing (Art. 33) | Read | Applicability is part of UQ-03 |
| Maximum fines are 1 or 2 billion lek, depending on the violation (Art. 94) | Read | No nonprofit exemption was found in that article |
| EU and EEA countries are recognised as adequate for transfers (Decision No. 1 of 30 April 2025) | [Reported](https://www.karanovicpartners.com/news/albania-aligns-with-gdpr-new-decision-on-adequate-countries-for-data-transfers/) | Supports ADR-011; confirm the list |

An impact assessment will be carried out even if the lawyer concludes that it is not mandatory.

## Cookies

Only essential cookies for sessions, CSRF protection and preferences. Usage measures come from our own aggregated server-side counts, without following individuals. Any analytics service needs explicit approval.
