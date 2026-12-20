# Account Remediation — Living Status Board
**Last update:** 2026-12-20  
**Canonical roadmap:** [ACCOUNT_STANDARDS_ROADMAP_v2026-12-20.md](../ACCOUNT_STANDARDS_ROADMAP_v2026-12-20.md)  
**Account-wide policy:** [ACCOUNT_QUALITY_OVER_QUANTITY_POLICY.md](../ACCOUNT_QUALITY_OVER_QUANTITY_POLICY.md)  
**Coordination issue:** [#26](https://github.com/rtynbirf/rtynbirf/issues/26)

---

## Governing Principle (highest level)

**Quality over Quantity** is now the account-wide operating system.  
See: [ACCOUNT_QUALITY_OVER_QUANTITY_POLICY.md](../ACCOUNT_QUALITY_OVER_QUANTITY_POLICY.md)

All agents, all repositories, all work packages are bound by it.

---

## Status Overview

| Package                  | Agent | Status      | Priority | Notes |
|--------------------------|-------|-------------|----------|-------|
| Full Inventory           | 0     | Active      | P0       | Foundation — in progress |
| Profile & Control Plane  | 1     | Waiting     | P1       | After inventory |
| CI / Supply-chain        | 3     | Waiting     | P1       | Can start carefully on critical repos |
| Repo Hygiene (batches)   | 2     | Waiting     | P2       | After priority list from inventory |
| Genesis coordination     | 4     | Linked      | —        | Follows genesis Quality + Vertical Slice protocols |
| Documentation & Maturity | 5     | Waiting     | P3       | After hygiene baseline |
| Human-Only Tracker       | 6     | Standing    | —        | Secrets, Enable Actions, some rulesets |

---

## Current Focus

**AGENT 0 is active.**  
Goal: produce a reliable inventory + classification of open PRs/issues so that all subsequent work is evidence-based and prioritized.

### Rules in force
- Account-wide Quality-over-Quantity Policy
- Read-only preferred for inventory
- No merges / closes / force-pushes without human approval
- Small batches only
- Evidence > activity
- Human is final authority

---

## How to claim work

Post in issue #26:

```
CLAIM: AGENT N
Scope: ...
Branch: ...
Depends on: ...
Expected PR / deliverable: ...
```

---

## Quick links
- [Account Quality-over-Quantity Policy](../ACCOUNT_QUALITY_OVER_QUANTITY_POLICY.md)
- [Canonical Roadmap](../ACCOUNT_STANDARDS_ROADMAP_v2026-12-20.md)
- [Issue #26](https://github.com/rtynbirf/rtynbirf/issues/26)
- [Genesis Operating Board v1.4](https://github.com/rtynbirf/genesis-v05/blob/feat/production-cycle-212-engine/GENESIS/production/full-cycle-1585/OPERATING_BOARD_v1.4.md)
- [Genesis Quality-over-Quantity Protocol](https://github.com/rtynbirf/genesis-v05/blob/feat/production-cycle-212-engine/GENESIS/production/full-cycle-1585/QUALITY_OVER_QUANTITY_PROTOCOL_v1.md)

---

## Update discipline
Update this file (or the table in #26) whenever a package changes status. Keep it short and factual.
