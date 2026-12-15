# Cost Estimation

These are planning estimates, not quotes. Nothing has been purchased. Prices must be verified on official pages before any commitment (RD-12). Amounts exclude taxes unless stated.

## Monthly estimate

| Item | Development | Closed pilot | Growth |
|---|---:|---:|---:|
| EU server | €0 | €10–20 | €25–50 |
| File storage | €0 | €0–2 | €2–10 |
| Email | €0 | €0 | €10–20 |
| Separate backups | €0 | €1–3 | €3–10 |
| Domain, averaged | €0 | €1–3 | €1–3 |
| **Total** | **€0** | **€12–28** | **€41–93** |

**Assumptions**

- **Pilot:** about 200 users, 10 GB of files and one server with about 4 virtual CPUs and 8 GB of memory, because malware scanning is memory-intensive.
- **Growth:** about 5,000 users and 100–300 GB of files.
- **Twelve-month pilot total:** €144–336. The growth total is €492–1,116.

## Not included

| Cost | State |
|---|---|
| Legal advice | No quote |
| Organisation registration and accounting | Depends on UQ-01 |
| Independent security review | No quote |
| Developer and moderator time | Assumed voluntary; not confirmed |
| Optional GitHub plan | Check whether branch protection for a private repository needs one |
| AI usage | Deferred (DD-03) |

Legal and registration costs could exceed a year of hosting, so obtain quotes early.

## Price evidence

Checked on 2026-12-14. "Official" means the provider's own page was read or quoted in search results. "Third party" needs extra caution.

| Service | Finding | Source type |
|---|---|---|
| Hetzner, cost-optimised servers | Marked "Currently not available" | [Official](https://www.hetzner.com/cloud/) |
| Hetzner CPX32, 4 virtual CPUs and 8 GB | €35.49, from a list dated October 2026 | [Third party](https://www.bitdoze.com/hetzner-cloud-cost-optimized-plans/) |
| netcup VPS 1000, 4 virtual CPUs and 8 GB | €10.37 including tax, July 2026 | [Third party](https://valebyte.com/en/blog/netcup-review-2026-the-price-performance-king-and-its-fine-print/) |
| Cloudflare R2 | 10 GB free, then $0.015 per GB each month; no download charge | [Official](https://developers.cloudflare.com/r2/pricing) |
| Brevo | 300 free emails a day | [Third party](https://hackceleration.com/labs/free/transactional-email) |
| Resend | 3,000 free emails a month, 100 a day | [Third party](https://hackceleration.com/labs/free/transactional-email) |

The pilot server range depends on a low-cost provider. At the Hetzner CPX32 price, the pilot would cost about €37–43 a month before any IP address charge.

## Selection criteria

1. Data location and processing agreement
2. Price after any introductory period
3. Backup and export options
4. Reliability and support
5. Ease of moving away

## Cost rules

- No paid service without a documented purpose, estimate, alternative and owner approval.
- Set spending alerts and, where possible, hard limits.
- Prefer fixed prices to usage-based prices.
- Review costs monthly once services exist.
- Keep twelve months of running costs in reserve before public launch (RD-18).
