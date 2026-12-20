# Account Remediation — Living Status Board
**Last update:** 2026-12-20  
**Canonical roadmap:** [ACCOUNT_STANDARDS_ROADMAP_v2026-12-20.md](../ACCOUNT_STANDARDS_ROADMAP_v2026-12-20.md)  
**Coordination issue:** [#26](https://github.com/rtynbirf/rtynbirf/issues/26)

---

## Status Overview

| Package                  | Agent | Status      | Priority | Notes |
|--------------------------|-------|-------------|----------|-------|
| Full Inventory           | 0     | Evidence delivered | P0       | 2026-12-20 (агент Z.ai): [docs/audits/INVENTORY_2026-12-20.md](audits/INVENTORY_2026-12-20.md) — 91/91 репо + 464 PR классифицированы; ожидает human-разбора |
| Profile & Control Plane  | 1     | Waiting     | P1       | Unblocked — inventory evidence delivered |
| CI / Supply-chain        | 3     | Pin slice delivered | P1 | 2026-12-20 (агент Z.ai): 68 third-party uses запинены, 43 PR открыты, CI 43/43 зелёные (журнал — §8.3 инвентаря); остаток: permissions-харденинг пуш-пломб |
| Repo Hygiene (batches)   | 2     | Baseline PASSED | P2   | Поверхностный слой 91/91 закрыт волнами ранее; остаток — CODEOWNERS/Dependabot/pinning малыми PR |
| Genesis coordination     | 4     | Linked      | —        | Follows genesis Operating Board v1.3 |
| Documentation & Maturity | 5     | Waiting     | P3       | After hygiene baseline |
| Human-Only Tracker       | 6     | Standing    | —        | Secrets, Enable Actions, some rulesets |

---

## Current Focus

**AGENT 0 deliverable is ready (2026-12-20, агент Z.ai — продолжение клейма пакета).**  
Полный инвентарь: 91 репо (hygiene-бейзлайн PASSED 91/91) + классификация всех 464 открытых PR по канону роадмапа.  
Артефакт: [docs/audits/INVENTORY_2026-12-20.md](audits/INVENTORY_2026-12-20.md). Мутаций: 0 (только GET).  

**Ключевые числа:** READY_FOR_REVIEW 16 · CHECKS_FAILING 6 · NEEDS_UPDATE 6 · CONFLICTS_NEEDS_REBASE 276 · DRAFT_WIP 136 · STATE_UNKNOWN 24 · ⚑ SUPERSEDED_CANDIDATE 29 (state-тики-дублеты).

**Ждёт Хозяина:** (1) ревью 16 READY_FOR_REVIEW; (2) одобрение списка списания ⚑-тиков; (3) порядок разборки горы dirty-тиков.

**Следующие агенты:** AGENT 1 (control plane) разблокирован; AGENT 3 — остаток: permissions-харденинг пуш-пломб + решение по first-party `@main` в доктрине; AGENT 2 — глубокие партии гигиены (поверхностный слой и pinning закрыты).

### Rules in force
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
- [Canonical Roadmap](../ACCOUNT_STANDARDS_ROADMAP_v2026-12-20.md)
- [Issue #26](https://github.com/rtynbirf/rtynbirf/issues/26)
- [Genesis Operating Board v1.3](https://github.com/rtynbirf/genesis-v05/issues/178#issuecomment-7877080773)

---

## Update discipline
Update this file (or the table in #26) whenever a package changes status. Keep it short and factual.
