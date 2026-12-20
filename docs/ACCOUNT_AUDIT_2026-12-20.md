# Аудит аккаунта rtynbirf — инвентаризация и классификация открытых PR (2026-12-20)

**Пакет:** AGENT 0 (Coordinator / Auditor, read-only) · **Карта:** [ACCOUNT_STANDARDS_ROADMAP_v2026-12-20.md](../ACCOUNT_STANDARDS_ROADMAP_v2026-12-20.md) · **Координация:** [Issue #26](https://github.com/rtynbirf/rtynbirf/issues/26)

**Правила соблюдены:** ничего не закрыто и не влито; CI читался по точному HEAD SHA каждого PR; все числа из живого API (кэш снапшота прилагается), ни одного непроверенного счётчика.

## 1. Резюме

| Метрика | Значение |
|---|---:|
| Публичных репозиториев | 91 (активных 91, архивных 0) |
| Открытых PR | 464 |
| Открытых issues (поиск is:issue, без PR) | 171 |
| PR с failing CI на HEAD | 55 |
| PR со статусом draft | 136 |
| PR без единой CI-проверки на HEAD | 211 |
| PR, отстающих от base > 100 коммитов | 256 |
| Репозиториев с открытыми PR | 79 |

## 2. Классификация (таксономия карты)

| Класс | PR | Что означает | Следующее действие |
|---|---:|---|---|
| READY_FOR_REVIEW | 1 | CI на HEAD зелёный, ветка актуальна, не draft | ревью; human-приёмка; exact-HEAD CI обязателен |
| NEEDS_REBASE | 367 | ветка отстала/конфликтует (dirty, mergeable=False, behind>20) | rebase/обновить ветку; для ботов — пересоздание dependabot |
| BLOCKED_CI | 55 | failing проверки на точном HEAD | чинить CI минимальным коммитом в PR; не ронять зависимые |
| DEPENDENCY_STACK | 5 | base — агентская/стековая ветка, вливание только по порядку стека | не вливать отдельно; порядок по стеку, human решает |
| POSSIBLE_DUPLICATE | 6 | пересечение файлов/одинаковые bump-серии с соседним PR | сверить уникальное поведение; рекомендация supersession human-у |
| SUPERSEDED_CANDIDATE | 0 | замещён новым PR при сохранении уникального поведения | перенести уникальное поведение; закрытие — human |
| NEEDS_HUMAN_DECISION | 30 | draft / нет CI / решение владельца | решение владельца: draft/CI/закрытие с доказательствами |

> Первичный тег один; вторичные помечены в данных (`tags2`). Сумма первичных = числу PR.

## 3. Распределение по репозиториям

| Репозиторий | Открытых PR | Открытых issues | Классы (первичные) |
|---|---:|---:|---|
| rtynbirf/genesis-v05 | 102 | 30 | NEEDS_REBASE×66, NEEDS_HUMAN_DECISION×21, BLOCKED_CI×7, DEPENDENCY_STACK×5, POSSIBLE_DUPLICATE×3 |
| rtynbirf/singulyar | 52 | 22 | NEEDS_REBASE×26, BLOCKED_CI×18, NEEDS_HUMAN_DECISION×8 |
| rtynbirf/polymath-os | 11 | 1 | NEEDS_REBASE×11 |
| rtynbirf/polimat-hub | 9 | 2 | NEEDS_REBASE×8, BLOCKED_CI×1 |
| rtynbirf/.github | 8 | 6 | NEEDS_REBASE×8 |
| rtynbirf/cell-swarm | 8 | 2 | NEEDS_REBASE×7, BLOCKED_CI×1 |
| rtynbirf/index | 7 | 1 | NEEDS_REBASE×6, BLOCKED_CI×1 |
| rtynbirf/ruvson-lyrics | 7 | 1 | NEEDS_REBASE×7 |
| rtynbirf/door-zero | 7 | 1 | NEEDS_REBASE×5, POSSIBLE_DUPLICATE×2 |
| rtynbirf/hologram | 7 | 1 | NEEDS_REBASE×7 |
| rtynbirf/repo-doctrine | 7 | 7 | NEEDS_REBASE×6, BLOCKED_CI×1 |
| rtynbirf/voice-atlas-llm | 6 | 1 | NEEDS_REBASE×5, BLOCKED_CI×1 |
| rtynbirf/revo | 6 | 1 | NEEDS_REBASE×5, BLOCKED_CI×1 |
| rtynbirf/uace | 6 | 1 | NEEDS_REBASE×4, BLOCKED_CI×2 |
| rtynbirf/fond-host | 6 | 1 | BLOCKED_CI×3, NEEDS_REBASE×2, POSSIBLE_DUPLICATE×1 |
| rtynbirf/polymath-multiagent | 6 | 10 | NEEDS_REBASE×5, NEEDS_HUMAN_DECISION×1 |
| rtynbirf/neutral-browser | 6 | 2 | NEEDS_REBASE×6 |
| rtynbirf/free-man | 6 | 1 | NEEDS_REBASE×6 |
| rtynbirf/lean-canon | 6 | 1 | NEEDS_REBASE×6 |
| rtynbirf/ruvson | 6 | 1 | NEEDS_REBASE×6 |

## 4. Контур управления (control plane) — детально

### rtynbirf/genesis-v05 — 102 PR

| PR | Заголовок | Класс | CI (HEAD) | behind | Следующий шаг |
|---|---|---|---|---:|---|
| [#183](https://github.com/rtynbirf/genesis-v05/pull/183) | ТЗ v2 и дорожная карта мультиагентной системы; default-deny  | BLOCKED_CI | 6/8 ok, FAIL 1 | 6 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#150](https://github.com/rtynbirf/genesis-v05/pull/150) | fix(ep003): prohibit direct Sun viewing in all production ma | BLOCKED_CI | 4/8 ok, FAIL 3 | 9 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#149](https://github.com/rtynbirf/genesis-v05/pull/149) | feat(production): harden read-only production watcher | BLOCKED_CI | 7/9 ok, FAIL 1 | 9 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#72](https://github.com/rtynbirf/genesis-v05/pull/72) | Harden AAPS evidence manifest validation | BLOCKED_CI | 2/4 ok, FAIL 1 | 134 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#69](https://github.com/rtynbirf/genesis-v05/pull/69) | Governance: require stable agent PR gate and independent G4/ | BLOCKED_CI | 4/5 ok, FAIL 1 | 134 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#54](https://github.com/rtynbirf/genesis-v05/pull/54) | Production: assemble EP002 dialogue, effects and series jing | BLOCKED_CI | 5/6 ok, FAIL 1 | 333 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#53](https://github.com/rtynbirf/genesis-v05/pull/53) | Production: build EP002 260-second dialogue audio premix | BLOCKED_CI | 3/4 ok, FAIL 1 | 333 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#206](https://github.com/rtynbirf/genesis-v05/pull/206) | GEN-PROD-065: expressive animation scene feasibility | DEPENDENCY_STACK | 0/0 ok | 0 | не вливать отдельно; порядок по стеку, human решает |
| [#205](https://github.com/rtynbirf/genesis-v05/pull/205) | GEN-PROD-064: visual potential assessment | DEPENDENCY_STACK | 0/0 ok | 0 | не вливать отдельно; порядок по стеку, human решает |
| [#204](https://github.com/rtynbirf/genesis-v05/pull/204) | GEN-PROD-063: dramatic potential assessment | DEPENDENCY_STACK | 0/0 ok | 0 | не вливать отдельно; порядок по стеку, human решает |
| [#203](https://github.com/rtynbirf/genesis-v05/pull/203) | GEN-PROD-062: target audience fit assessment | DEPENDENCY_STACK | 0/0 ok | 0 | не вливать отдельно; порядок по стеку, human решает |
| [#202](https://github.com/rtynbirf/genesis-v05/pull/202) | GEN-PROD-061: evidence-backed concept scoring and ranking | DEPENDENCY_STACK | 0/0 ok | 0 | не вливать отдельно; порядок по стеку, human решает |
| [#148](https://github.com/rtynbirf/genesis-v05/pull/148) | fix(visual): fail closed on unresolved character canon | NEEDS_HUMAN_DECISION | 7/8 ok | 9 | решение владельца: draft/CI/закрытие с доказательствами |
| [#146](https://github.com/rtynbirf/genesis-v05/pull/146) | feat(production): add evidence-backed 212-step cycle engine | NEEDS_HUMAN_DECISION | 0/0 ok | 11 | решение владельца: draft/CI/закрытие с доказательствами |
| [#145](https://github.com/rtynbirf/genesis-v05/pull/145) | research(aaps): Continuity Control candidate I67 | NEEDS_HUMAN_DECISION | 2/3 ok | 11 | решение владельца: draft/CI/закрытие с доказательствами |
| [#143](https://github.com/rtynbirf/genesis-v05/pull/143) | fix(audio): persist post-limiter loudness measurement with m | NEEDS_HUMAN_DECISION | 0/0 ok | 17 | решение владельца: draft/CI/закрытие с доказательствами |
| [#142](https://github.com/rtynbirf/genesis-v05/pull/142) | fix(production): establish one canonical TZ authority | NEEDS_HUMAN_DECISION | 0/0 ok | 17 | решение владельца: draft/CI/закрытие с доказательствами |
| [#137](https://github.com/rtynbirf/genesis-v05/pull/137) | feat(genesis): publish executable causal runtime to GHCR | NEEDS_HUMAN_DECISION | 4/6 ok | 2 | решение владельца: draft/CI/закрытие с доказательствами |
| [#135](https://github.com/rtynbirf/genesis-v05/pull/135) | GENESIS: make emergence and becoming the cross-layer archite | NEEDS_HUMAN_DECISION | 8/10 ok | 0 | решение владельца: draft/CI/закрытие с доказательствами |
| [#133](https://github.com/rtynbirf/genesis-v05/pull/133) | Stage 15 — Previsualization (items 367–382) | NEEDS_HUMAN_DECISION | 0/0 ok | 0 | решение владельца: draft/CI/закрытие с доказательствами |
| [#132](https://github.com/rtynbirf/genesis-v05/pull/132) | Stage 14 — Animatic & Preliminary Editing (items 346–366) | NEEDS_HUMAN_DECISION | 1/1 ok | 0 | решение владельца: draft/CI/закрытие с доказательствами |
| [#131](https://github.com/rtynbirf/genesis-v05/pull/131) | Stage 13 — Storyboard Development (items 317–345) | NEEDS_HUMAN_DECISION | 1/1 ok | 0 | решение владельца: draft/CI/закрытие с доказательствами |
| [#130](https://github.com/rtynbirf/genesis-v05/pull/130) | Stage 12 — Camera & Cinematography (items 291–316) | NEEDS_HUMAN_DECISION | 1/1 ok | 0 | решение владельца: draft/CI/закрытие с доказательствами |
| [#129](https://github.com/rtynbirf/genesis-v05/pull/129) | Production: stage 11 items 267–290 — composition and visual  | NEEDS_HUMAN_DECISION | 1/1 ok | 0 | решение владельца: draft/CI/закрытие с доказательствами |
| [#128](https://github.com/rtynbirf/genesis-v05/pull/128) | Production: stage 10 items 243–266 — art style development | NEEDS_HUMAN_DECISION | 1/1 ok | 0 | решение владельца: draft/CI/закрытие с доказательствами |

### rtynbirf/singulyar — 52 PR

| PR | Заголовок | Класс | CI (HEAD) | behind | Следующий шаг |
|---|---|---|---|---:|---|
| [#271](https://github.com/rtynbirf/singulyar/pull/271) | fix(genesis): reject Windows drive-qualified manifest paths | BLOCKED_CI | 12/16 ok, FAIL 1 | 10 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#252](https://github.com/rtynbirf/singulyar/pull/252) | feat(sucp): Gate 2 — identity (конформанс py/mjs) + починка  | BLOCKED_CI | 10/23 ok, FAIL 10 | 164 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#251](https://github.com/rtynbirf/singulyar/pull/251) | Build first runnable two-device communicator stand | BLOCKED_CI | 38/49 ok, FAIL 5 | 0 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#250](https://github.com/rtynbirf/singulyar/pull/250) | SUCP Browser: isolate device identities in one shared Indexe | BLOCKED_CI | 17/30 ok, FAIL 9 | 0 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#249](https://github.com/rtynbirf/singulyar/pull/249) | SUCP Relay: preserve one logical event across fresh cipherte | BLOCKED_CI | 17/30 ok, FAIL 9 | 151 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#248](https://github.com/rtynbirf/singulyar/pull/248) | Human Switchboard: connect canonical messages to SUCP withou | BLOCKED_CI | 8/33 ok, FAIL 9 | 0 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#246](https://github.com/rtynbirf/singulyar/pull/246) | fix(sucp): restore exact replay ACK and reject transport ide | BLOCKED_CI | 20/33 ok, FAIL 9 | 0 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#244](https://github.com/rtynbirf/singulyar/pull/244) | feat(sucp): persist independent P2P transport events and ACK | BLOCKED_CI | 23/29 ok, FAIL 4 | 0 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#243](https://github.com/rtynbirf/singulyar/pull/243) | fix(sucp): restore strict CSP compatibility in WebKit | BLOCKED_CI | 26/33 ok, FAIL 5 | 0 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#242](https://github.com/rtynbirf/singulyar/pull/242) | feat(sucp): signed receipts and EHC witness mapping in LINK | BLOCKED_CI | 25/33 ok, FAIL 6 | 0 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#240](https://github.com/rtynbirf/singulyar/pull/240) | Replace live ЛАДОМ stage image with clean festive family sce | BLOCKED_CI | 10/15 ok, FAIL 2 | 43 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#236](https://github.com/rtynbirf/singulyar/pull/236) | feat(ehc): bind Adapter OS to durable signed manifest store | BLOCKED_CI | 16/21 ok, FAIL 3 | 0 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#216](https://github.com/rtynbirf/singulyar/pull/216) | feat(accessibility): voice AAC haptics and direct P2P in ·55 | BLOCKED_CI | 9/13 ok, FAIL 2 | 93 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#206](https://github.com/rtynbirf/singulyar/pull/206) | ·22: bounded ICE restart and two-peer Chromium recovery | BLOCKED_CI | 10/15 ok, FAIL 2 | 55 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#201](https://github.com/rtynbirf/singulyar/pull/201) | СИНГУЛЯР ·32 — соразмерность адаптивной сцены | BLOCKED_CI | 11/15 ok, FAIL 1 | 55 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#195](https://github.com/rtynbirf/singulyar/pull/195) | docs(organism): integrate organism architecture and evidence | BLOCKED_CI | 7/11 ok, FAIL 2 | 105 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#194](https://github.com/rtynbirf/singulyar/pull/194) | test(sucp): add three-runtime conformance gate | BLOCKED_CI | 19/22 ok, FAIL 1 | 0 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#178](https://github.com/rtynbirf/singulyar/pull/178) | Bump github/codeql-action/init from 4.39.3 to 4.39.5 | BLOCKED_CI | 14/18 ok, FAIL 1 | 50 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#245](https://github.com/rtynbirf/singulyar/pull/245) | docs(sucp): define interface and durable state contract | NEEDS_HUMAN_DECISION | 9/11 ok | 0 | решение владельца: draft/CI/закрытие с доказательствами |
| [#235](https://github.com/rtynbirf/singulyar/pull/235) | feat(ehc): wire AdapterTrustProvider and ConsentAuthority in | NEEDS_HUMAN_DECISION | 13/15 ok | 0 | решение владельца: draft/CI/закрытие с доказательствами |
| [#234](https://github.com/rtynbirf/singulyar/pull/234) | feat(ehc): implement RFC 8785 JCS EHCPlan serialization and  | NEEDS_HUMAN_DECISION | 13/15 ok | 0 | решение владельца: draft/CI/закрытие с доказательствами |
| [#233](https://github.com/rtynbirf/singulyar/pull/233) | feat(ehc): implement EHC-130 identity-bound human action pro | NEEDS_HUMAN_DECISION | 13/15 ok | 0 | решение владельца: draft/CI/закрытие с доказательствами |
| [#232](https://github.com/rtynbirf/singulyar/pull/232) | feat(ehc): implement EHC-110 adapter trust and EHC-120 durab | NEEDS_HUMAN_DECISION | 13/15 ok | 0 | решение владельца: draft/CI/закрытие с доказательствами |
| [#231](https://github.com/rtynbirf/singulyar/pull/231) | feat(ehc): add EHC-004 versioned contracts and executable ve | NEEDS_HUMAN_DECISION | 13/15 ok | 0 | решение владельца: draft/CI/закрытие с доказательствами |
| [#222](https://github.com/rtynbirf/singulyar/pull/222) | docs(EHC): v3.2 сквозное ТЗ и агентная дорожная карта | NEEDS_HUMAN_DECISION | 11/13 ok | 0 | решение владельца: draft/CI/закрытие с доказательствами |

### rtynbirf/rtynbirf — 4 PR

| PR | Заголовок | Класс | CI (HEAD) | behind | Следующий шаг |
|---|---|---|---|---:|---|
| [#24](https://github.com/rtynbirf/rtynbirf/pull/24) | Register INIT-GEN-001 — Emergent Production Fabric AAPS × GE | NEEDS_REBASE | 0/0 ok | 80 | rebase/обновить ветку; для ботов — пересоздание dependabot |
| [#22](https://github.com/rtynbirf/rtynbirf/pull/22) | Register INIT-CONV-001 conversation provenance | NEEDS_REBASE | 0/0 ok | 85 | rebase/обновить ветку; для ботов — пересоздание dependabot |
| [#19](https://github.com/rtynbirf/rtynbirf/pull/19) | docs(initiatives): register GENESIS · LFS living-knowledge s | NEEDS_REBASE | 6/6 ok | 296 | rebase/обновить ветку; для ботов — пересоздание dependabot |
| [#16](https://github.com/rtynbirf/rtynbirf/pull/16) | docs(account): make Semantic Core the single P0 objective | NEEDS_REBASE | 6/6 ok | 444 | rebase/обновить ветку; для ботов — пересоздание dependabot |

### rtynbirf/.github — 8 PR

| PR | Заголовок | Класс | CI (HEAD) | behind | Следующий шаг |
|---|---|---|---|---:|---|
| [#60](https://github.com/rtynbirf/.github/pull/60) | docs(protocol): integrate GENESIS process semantics account- | NEEDS_REBASE | 0/0 ok | 63 | rebase/обновить ветку; для ботов — пересоздание dependabot |
| [#59](https://github.com/rtynbirf/.github/pull/59) | Bump github/codeql-action/autobuild from 4.39.5 to 4.39.7 | NEEDS_REBASE | 0/0 ok | 141 | rebase/обновить ветку; для ботов — пересоздание dependabot |
| [#58](https://github.com/rtynbirf/.github/pull/58) | Bump actions/setup-python from 5.6.0 to 7.1.0 | NEEDS_REBASE | 0/0 ok | 141 | rebase/обновить ветку; для ботов — пересоздание dependabot |
| [#54](https://github.com/rtynbirf/.github/pull/54) | Clarify H16 evidence boundary | NEEDS_REBASE | 8/8 ok | 345 | rebase/обновить ветку; для ботов — пересоздание dependabot |
| [#40](https://github.com/rtynbirf/.github/pull/40) | R-1215-A · док раунда polimat-zai: пломба + связь + карта +  | NEEDS_REBASE | 7/7 ok | 386 | rebase/обновить ветку; для ботов — пересоздание dependabot |
| [#35](https://github.com/rtynbirf/.github/pull/35) | build(deps): bump ossf/scorecard-action from 2.5.0 to 2.6.0 | NEEDS_REBASE | 7/7 ok | 247 | rebase/обновить ветку; для ботов — пересоздание dependabot |
| [#34](https://github.com/rtynbirf/.github/pull/34) | build(deps): bump github/codeql-action/upload-sarif from 4.3 | NEEDS_REBASE | 7/7 ok | 247 | rebase/обновить ветку; для ботов — пересоздание dependabot |
| [#33](https://github.com/rtynbirf/.github/pull/33) | build(deps): bump actions/checkout from 4 to 7 | NEEDS_REBASE | 7/7 ok | 247 | rebase/обновить ветку; для ботов — пересоздание dependabot |

### rtynbirf/index — 7 PR

| PR | Заголовок | Класс | CI (HEAD) | behind | Следующий шаг |
|---|---|---|---|---:|---|
| [#24](https://github.com/rtynbirf/index/pull/24) | Bump github/codeql-action/autobuild from 4.39.5 to 4.39.6 | BLOCKED_CI | 5/7 ok, FAIL 1 | 283 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#26](https://github.com/rtynbirf/index/pull/26) | chore(deps): bump the github-actions group with 2 updates | NEEDS_REBASE | 0/0 ok | 276 | rebase/обновить ветку; для ботов — пересоздание dependabot |
| [#25](https://github.com/rtynbirf/index/pull/25) | Bump github/codeql-action/analyze from 4.39.5 to 4.39.6 | NEEDS_REBASE | 0/0 ok | 283 | rebase/обновить ветку; для ботов — пересоздание dependabot |
| [#22](https://github.com/rtynbirf/index/pull/22) | Bump github/codeql-action/upload-sarif from 4.39.4 to 4.39.6 | NEEDS_REBASE | 7/7 ok | 283 | rebase/обновить ветку; для ботов — пересоздание dependabot |
| [#16](https://github.com/rtynbirf/index/pull/16) | Внедрить закон завершённого результата | NEEDS_REBASE | 7/7 ok | 479 | rebase/обновить ветку; для ботов — пересоздание dependabot |
| [#15](https://github.com/rtynbirf/index/pull/15) | Внедрить закон завершённого результата | NEEDS_REBASE | 7/7 ok | 479 | rebase/обновить ветку; для ботов — пересоздание dependabot |
| [#14](https://github.com/rtynbirf/index/pull/14) | docs(index): correct AGENTS.md discovery and inheritance con | NEEDS_REBASE | 7/7 ok | 520 | rebase/обновить ветку; для ботов — пересоздание dependabot |

### rtynbirf/khozyain — 5 PR

| PR | Заголовок | Класс | CI (HEAD) | behind | Следующий шаг |
|---|---|---|---|---:|---|
| [#14](https://github.com/rtynbirf/khozyain/pull/14) | Bump github/codeql-action/upload-sarif from 4.39.3 to 4.39.5 | BLOCKED_CI | 4/5 ok, FAIL 1 | 112 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#10](https://github.com/rtynbirf/khozyain/pull/10) | Внедрить закон завершённого результата | BLOCKED_CI | 3/4 ok, FAIL 1 | 190 | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#16](https://github.com/rtynbirf/khozyain/pull/16) | Bump actions/checkout from 4 to 7 in the github-actions grou | NEEDS_REBASE | 0/0 ok | 99 | rebase/обновить ветку; для ботов — пересоздание dependabot |
| [#12](https://github.com/rtynbirf/khozyain/pull/12) | Record SSOT provenance and fail closed on REVO obhod | NEEDS_REBASE | 8/8 ok | 180 | rebase/обновить ветку; для ботов — пересоздание dependabot |
| [#13](https://github.com/rtynbirf/khozyain/pull/13) | Implement repository-count-independent capability verifier | READY_FOR_REVIEW | 6/6 ok | 0 | ревью; human-приёмка; exact-HEAD CI обязателен |

## 5. Топ рисков

### 5.1 Failing CI (первоочередные)

| PR | CI | Проблема | Следующий шаг |
|---|---|---|---|
| [#252](https://github.com/rtynbirf/singulyar/pull/252) (singulyar) | FAIL 10 из 23 | [run](https://github.com/rtynbirf/singulyar/runs/152392362834) | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#248](https://github.com/rtynbirf/singulyar/pull/248) (singulyar) | FAIL 9 из 33 | [run](https://github.com/rtynbirf/singulyar/actions/runs/49404028973/job/152061239134) | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#250](https://github.com/rtynbirf/singulyar/pull/250) (singulyar) | FAIL 9 из 30 | [run](https://github.com/rtynbirf/singulyar/runs/152203166349) | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#249](https://github.com/rtynbirf/singulyar/pull/249) (singulyar) | FAIL 9 из 30 | [run](https://github.com/rtynbirf/singulyar/runs/152211732142) | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#246](https://github.com/rtynbirf/singulyar/pull/246) (singulyar) | FAIL 9 из 33 | [run](https://github.com/rtynbirf/singulyar/runs/151749451130) | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#242](https://github.com/rtynbirf/singulyar/pull/242) (singulyar) | FAIL 6 из 33 | [run](https://github.com/rtynbirf/singulyar/actions/runs/49128337611/job/151125267555) | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#251](https://github.com/rtynbirf/singulyar/pull/251) (singulyar) | FAIL 5 из 49 | [run](https://github.com/rtynbirf/singulyar/actions/runs/50519603688/job/156127356212) | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#243](https://github.com/rtynbirf/singulyar/pull/243) (singulyar) | FAIL 5 из 33 | [run](https://github.com/rtynbirf/singulyar/actions/runs/49158273427/job/151220851749) | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#244](https://github.com/rtynbirf/singulyar/pull/244) (singulyar) | FAIL 4 из 29 | [run](https://github.com/rtynbirf/singulyar/actions/runs/49161150649/job/151230099750) | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#150](https://github.com/rtynbirf/genesis-v05/pull/150) (genesis-v05) | FAIL 3 из 8 | [run](https://github.com/rtynbirf/genesis-v05/actions/runs/50520212710/job/155883665467) | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#236](https://github.com/rtynbirf/singulyar/pull/236) (singulyar) | FAIL 3 из 21 | [run](https://github.com/rtynbirf/singulyar/runs/150770558608) | чинить CI минимальным коммитом в PR; не ронять зависимые |
| [#152](https://github.com/rtynbirf/polimat-hub/pull/152) (polimat-hub) | FAIL 2 из 11 | [run](https://github.com/rtynbirf/polimat-hub/runs/155454081470) | чинить CI минимальным коммитом в PR; не ронять зависимые |

### 5.2 Стеки зависимостей (не вливать по отдельности)

- `rtynbirf/genesis-v05@agent/wp01-full-production`: 5 PR — #202, #203, #204, #205, #206

### 5.3 Массово устаревшие ветки (behind > 100)

Таких PR 256; типовой профиль — волны агентов/dependabot, ветки не обновлялись. Рекомендация: групповая проверка уникальности поведения, supersession-волна с human-утверждением.

## 6. Дубликаты (кандидаты, подтверждение — после сверки поведения)

Кандидатов: 6. Примеры:

- rtynbirf/fond-host#16 ↔ rtynbirf/fond-host#12, rtynbirf/fond-host#13, rtynbirf/fond-host#15 — «chore(deps): bump the github-actions group with 5 »
- rtynbirf/door-zero#20 ↔ rtynbirf/door-zero#17 — «chore(deps): bump github/codeql-action/analyze fro»
- rtynbirf/door-zero#21 ↔ rtynbirf/door-zero#11 — «chore(deps): bump github/codeql-action/upload-sari»
- rtynbirf/genesis-v05#40 ↔ rtynbirf/genesis-v05#38, rtynbirf/genesis-v05#39 — «Prevent signed agent task payloads leaking through»
- rtynbirf/genesis-v05#39 ↔ rtynbirf/genesis-v05#38, rtynbirf/genesis-v05#40 — «Harden agent execution bridge task provenance vali»
- rtynbirf/genesis-v05#38 ↔ rtynbirf/genesis-v05#39, rtynbirf/genesis-v05#40 — «Add authenticated external agent execution bridge »

## 7. Открытые issues (инвентаризация уровня репо)

| Репозиторий | Открытых issues (без PR) |
|---|---:|
| rtynbirf/genesis-v05 | 30 |
| rtynbirf/singulyar | 22 |
| rtynbirf/polymath-multiagent | 10 |
| rtynbirf/repo-doctrine | 7 |
| rtynbirf/.github | 6 |
| rtynbirf/polymat-hive | 4 |
| rtynbirf/karta | 3 |
| rtynbirf/global-video-platforms-registry | 2 |
| rtynbirf/polimat-hub | 2 |
| rtynbirf/rtynbirf | 2 |
| rtynbirf/cell-swarm | 2 |
| rtynbirf/neutral-browser | 2 |

Отдельно: `genesis-v05` ведётся Operating Board v1.3 (Issues #161–#179 — рабочие пакеты WP01–WP17/INT/QA, координация в [#26 genesis](https://github.com/rtynbirf/genesis-v05/issues/26) и PR #182/#198). Триаж остальных issues — следующая волна AGENT 0/7.

## 8. Методика и воспроизводимость

- Скрипт: `scripts/account_pr_audit.py` (stdlib-only, read-only API, кэш, ретраи rate-limit).
- Снапшот данных: `docs/data/ACCOUNT_AUDIT_2026-12-20.json` (все 464 PR с CI на точном HEAD SHA, ahead/behind, mergeable_state, файлы, классы).
- Глубокий проход: 464/464 PR (pull detail + files + check-runs + combined status + compare).
- Rate limit не превышен; запись в репозиторий ограничена этим отчётом и снапшотом.

## 9. Что требуется от человека (human-only)

1. Утверждение волны supersession для массово устаревших веток (после переноса уникального поведения).
2. Решения по 55 PR с failing CI: чинить в PR или признавать ветку устаревшей.
3. Ротация исторических секретов (вне PR, по SECURITY-процедурам).
4. Приёмка стеков: singulyar SUCP (#243→…→#251) и genesis agent-стека — только по порядку зависимостей.

## 10. Следующие шаги AGENT 0 / смежных пакетов

1. Триаж 171 issue: владельцы/следующие действия (AGENT 0, read-only, отчётом).
2. AGENT 1 — базовый контракт GENESIS #148 (сверка 20/32 vs 20/24 по факту), затем AGENT 2/3 rebase-волны.
3. AGENT 6 — CI-гигиена волнами ≤ 3 репо (первый заход: контроль-план `rtynbirf`, `.github`, `index`, `khozyain`).
4. AGENT 7 — описания/зрелость после стабилизации технического статуса.