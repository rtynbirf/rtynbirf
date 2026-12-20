# Account-wide Quality-over-Quantity Policy
**Date:** 2026-12-20  
**Status:** Canonical policy for all agents working under the rtynbirf account  
**Scope:** Entire account (all repositories)

---

## 1. North Star

**Quality takes absolute precedence over quantity across the whole account.**

A smaller number of fully verified, evidence-complete, maintainable results is always more valuable than a large number of partially finished, weakly evidenced, or decorative changes.

This policy applies to every agent, every repository, and every work package.

---

## 2. Core Rules (mandatory for all agents)

1. **Integrity over coverage**  
   Never expand scope or open new fronts at the expense of the integrity of what is already in progress.

2. **Evidence is currency**  
   Work without current, verifiable evidence (tests, lineage, exact-HEAD CI where applicable, clear acceptance) is not considered progress.

3. **One primary focus at a time**  
   Agents must not optimize for the number of closed issues, merged PRs, or touched repositories. They optimize for the integrity and completeness of the currently authorized focus.

4. **No decorative work**  
   Changes that do not demonstrably serve the authorized focus are out of scope.

5. **Freeze on breakage**  
   If evidence is broken, tests fail, lineage is missing, or acceptance criteria are not met — stop and correct before starting new work on related items.

6. **Human remains final authority**  
   No agent may merge, force-push, close protected work, or override safety gates without explicit human approval.

---

## 3. Relationship to existing roadmaps

- For **genesis-v05 Full Cycle** the detailed rules are defined in:
  - `QUALITY_OVER_QUANTITY_PROTOCOL_v1.md`
  - `VERTICAL_SLICE_ROADMAP_v1.md`
  - `OPERATING_BOARD_v1.4.md`
- For **account remediation** the rules are defined in:
  - `ACCOUNT_STANDARDS_ROADMAP_v2026-12-20.md`
  - `docs/ACCOUNT_REMEDIATION_STATUS.md`

This Account Policy is the higher-level principle that all of the above must obey.

When in doubt, choose the action that increases integrity of the current authorized focus and decreases unfinished surface area.

---

## 4. Practical directives for agents

- Claim only work that serves the currently authorized focus of the relevant roadmap.
- Prefer finishing and hardening existing packages over opening new ones.
- Report evidence, not activity volume.
- If a repository or workstream has no clear authorized focus — do not invent one. Escalate or wait.
- Never measure personal or agent success by the number of repositories touched or issues closed.

---

## 5. Enforcement

- Coordinators (INT in genesis, Agent 0 / coordinator in account remediation) are responsible for enforcing focus and freezes.
- Any agent observed optimizing for quantity at the expense of integrity must be redirected or frozen on that workstream.
- Human maintainer has final override on all policy questions.

---

**End of Account-wide Quality-over-Quantity Policy**

All agents operating under this account are bound by this policy.
