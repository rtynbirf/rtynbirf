# AGENT 0 — ПОЛНАЯ ИНВЕНТАРИЗАЦИЯ АККАУНТА rtynbirf · 2026-12-20

> Метод: read-only снимок GitHub API (список репо + per-repo профиль + по-PR detail + check-runs на head SHA).
> Мутаций: **0** (ни один репо/PR/issue не изменён). Токен в артефакты не попадал.
> Канон: [ACCOUNT_STANDARDS_ROADMAP_v2026-12-20.md](../../ACCOUNT_STANDARDS_ROADMAP_v2026-12-20.md) · координация: [#26](https://github.com/rtynbirf/rtynbirf/issues/26).
> Исполнитель: агент Z.ai (смена 2026-12-20), продолжение пакета AGENT 0.

## 1. Сводка

| Метрика | Значение |
|---|---|
| Публичных репозиториев (не archived) | **91** |
| Пустых / archived / форков | 0 / 0 / 1 (`markitdown`) |
| Открытых PR всего | **464** |
| Из них старше 30 дней | 0 |
| Из них превосходсёдные дублеты заголовка (state-тики) | **29** |
| Суммарно открытых issues+PR (счётчик GitHub) | 636 |

### Классификация всех открытых PR (канон роадмапа)

| Класс | Кол-во | Следующее действие |
|---|---|---|
| READY_FOR_REVIEW | 16 | human review — финальное слово за Хозяином |
| CHECKS_PENDING | 0 | дождаться прогона; pending ≠ pass (правило 2) |
| CHECKS_FAILING | 6 | чинить в нижнем ответственном PR стека, не в верхнем |
| NEEDS_UPDATE | 6 | update branch (merge origin/main) → перегнать проверки |
| CONFLICTS_NEEDS_REBASE | 276 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| DRAFT_WIP | 136 | владелец: доработать или списать по правилу суперсессии |
| NEEDS_HUMAN_DECISION | 0 | решение Хозяина (ruleset/required checks) |
| STATE_UNKNOWN | 24 | открыть diff вручную (обычно объёмный автомат-тик) → перебазировать или списать |
| *пересечение:* SUPERSEDED_CANDIDATE (флаг внутри классов) | 29 | закрыть после переноса поведения + явного human-одобрения (правило 7) |

## 2. Hygiene-бейзлайн по всем 91 репо — PASSED с доказательством

Канонический чек-лист AGENT 2 (описание+топики, LICENSE, SECURITY.md, README, активность) выполнен на 91/91:

| Проверка | Результат |
|---|---|
| description заполнено | **91/91** |
| topics ≥ 4 | **91/91** (медиана 6) |
| LICENSE-файл в корне | **91/91** |
| SECURITY.md в корне | **91/91** |
| README в корне | **91/91** |
| workflows активны (не archived) | **91/91** |
| push за последние 90 дней | **91/91** |

Вывод: базовый слой AGENT 2 закрыт предыдущими волнами. Остаточная работа AGENT 2/3 — глубже: содержимое CODEOWNERS, Dependabot/Renovate, pinned actions — отдельными малыми PR.

## 3. Реестр репозиториев (91)

| Репозиторий | Зрелость | Последний пуш | PR откр. | Issues | WF | LICENSE | SECURITY |
|---|---|---|---|---|---|---|---|
| [.github](https://github.com/rtynbirf/.github) | ACTIVE | 2026-12-20 | 8 | 14 | 31 | MIT | ✓ |
| [agryp](https://github.com/rtynbirf/agryp) | ACTIVE | 2026-12-20 | 5 | 6 | 17 | MIT | ✓ |
| [assembly-protocol](https://github.com/rtynbirf/assembly-protocol) | ACTIVE | 2026-12-20 | 0 | 2 | 12 | MIT | ✓ |
| [cell-rs](https://github.com/rtynbirf/cell-rs) | ACTIVE | 2026-12-20 | 4 | 5 | 14 | Apache-2.0 | ✓ |
| [cell-swarm](https://github.com/rtynbirf/cell-swarm) | ACTIVE | 2026-12-20 | 8 | 10 | 25 | Apache-2.0 | ✓ |
| [cell65-host](https://github.com/rtynbirf/cell65-host) | ACTIVE | 2026-12-20 | 5 | 6 | 19 | MIT | ✓ |
| [code](https://github.com/rtynbirf/code) | ACTIVE | 2026-12-20 | 5 | 6 | 12 | NOASSERTION | ✓ |
| [combain-v2](https://github.com/rtynbirf/combain-v2) | ACTIVE | 2026-12-20 | 5 | 6 | 16 | MIT | ✓ |
| [commons](https://github.com/rtynbirf/commons) | ACTIVE | 2026-12-20 | 1 | 2 | 13 | Apache-2.0 | ✓ |
| [disciplina-myshleniya](https://github.com/rtynbirf/disciplina-myshleniya) | ACTIVE | 2026-12-20 | 2 | 3 | 2 | MIT | ✓ |
| [dogovor](https://github.com/rtynbirf/dogovor) | ACTIVE | 2026-12-20 | 0 | 1 | 9 | MIT | ✓ |
| [domovenok](https://github.com/rtynbirf/domovenok) | ACTIVE | 2026-12-20 | 2 | 3 | 8 | MIT | ✓ |
| [domovoy](https://github.com/rtynbirf/domovoy) | ACTIVE | 2026-12-20 | 3 | 4 | 12 | MIT | ✓ |
| [domovoy-ritual](https://github.com/rtynbirf/domovoy-ritual) | ACTIVE | 2026-12-20 | 2 | 3 | 10 | MIT | ✓ |
| [domovoy-tweaker](https://github.com/rtynbirf/domovoy-tweaker) | ACTIVE | 2026-12-20 | 2 | 3 | 15 | MIT | ✓ |
| [door-zero](https://github.com/rtynbirf/door-zero) | ACTIVE | 2026-12-19 | 7 | 8 | 13 | MIT | ✓ |
| [edinyy-svod](https://github.com/rtynbirf/edinyy-svod) | ACTIVE | 2026-12-20 | 4 | 5 | 13 | MIT | ✓ |
| [ekonomika](https://github.com/rtynbirf/ekonomika) | ACTIVE | 2026-12-20 | 4 | 5 | 13 | MIT | ✓ |
| [ekspozicii](https://github.com/rtynbirf/ekspozicii) | ACTIVE | 2026-12-20 | 5 | 6 | 12 | MIT | ✓ |
| [factum](https://github.com/rtynbirf/factum) | ACTIVE | 2026-12-20 | 5 | 6 | 6 | MIT | ✓ |
| [fond-host](https://github.com/rtynbirf/fond-host) | ACTIVE | 2026-12-20 | 6 | 7 | 13 | MIT | ✓ |
| [free-man](https://github.com/rtynbirf/free-man) | ACTIVE | 2026-12-20 | 6 | 7 | 14 | NOASSERTION | ✓ |
| [genesis-v05](https://github.com/rtynbirf/genesis-v05) | ACTIVE | 2026-12-20 | 102 | 132 | 10 | MIT | ✓ |
| [github-doctrine](https://github.com/rtynbirf/github-doctrine) | ACTIVE | 2026-12-20 | 5 | 6 | 12 | MIT | ✓ |
| [github-runbook](https://github.com/rtynbirf/github-runbook) | ACTIVE | 2026-12-20 | 0 | 1 | 27 | CC-BY-4.0 | ✓ |
| [global-practice-atlas](https://github.com/rtynbirf/global-practice-atlas) | ACTIVE | 2026-12-20 | 0 | 1 | 10 | NOASSERTION | ✓ |
| [global-video-platforms-registry](https://github.com/rtynbirf/global-video-platforms-registry) | ACTIVE | 2026-12-20 | 4 | 6 | 12 | CC-BY-4.0 | ✓ |
| [H-PE11-PHOENIX](https://github.com/rtynbirf/H-PE11-PHOENIX) | ACTIVE | 2026-12-20 | 5 | 6 | 17 | MIT | ✓ |
| [hologram](https://github.com/rtynbirf/hologram) | ACTIVE | 2026-12-20 | 7 | 8 | 13 | MIT | ✓ |
| [index](https://github.com/rtynbirf/index) | ACTIVE | 2026-12-20 | 7 | 8 | 20 | MIT | ✓ |
| [inv-automat](https://github.com/rtynbirf/inv-automat) | ACTIVE | 2026-12-20 | 4 | 5 | 9 | MIT | ✓ |
| [invariant-manifest](https://github.com/rtynbirf/invariant-manifest) | ACTIVE | 2026-12-20 | 5 | 6 | 12 | MIT | ✓ |
| [karaoke-dream](https://github.com/rtynbirf/karaoke-dream) | ACTIVE | 2026-12-20 | 5 | 6 | 16 | MIT | ✓ |
| [karta](https://github.com/rtynbirf/karta) | ACTIVE | 2026-12-19 | 5 | 8 | 19 | MIT | ✓ |
| [kb](https://github.com/rtynbirf/kb) | ACTIVE | 2026-12-20 | 5 | 6 | 12 | NOASSERTION | ✓ |
| [khozyain](https://github.com/rtynbirf/khozyain) | ACTIVE | 2026-12-20 | 5 | 7 | 16 | MIT | ✓ |
| [language-through-the-ages](https://github.com/rtynbirf/language-through-the-ages) | ACTIVE | 2026-12-20 | 2 | 3 | 8 | CC-BY-4.0 | ✓ |
| [lean-canon](https://github.com/rtynbirf/lean-canon) | ACTIVE | 2026-12-20 | 6 | 7 | 13 | MIT | ✓ |
| [lex-domus](https://github.com/rtynbirf/lex-domus) | ACTIVE | 2026-12-20 | 0 | 1 | 3 | MIT | ✓ |
| [lex-naturae](https://github.com/rtynbirf/lex-naturae) | ACTIVE | 2026-12-19 | 2 | 3 | 12 | MIT | ✓ |
| [lfs-core](https://github.com/rtynbirf/lfs-core) | ACTIVE | 2026-12-20 | 5 | 6 | 12 | MIT | ✓ |
| [linguistic-code](https://github.com/rtynbirf/linguistic-code) | ACTIVE | 2026-12-20 | 2 | 3 | 7 | MIT | ✓ |
| [markitdown](https://github.com/rtynbirf/markitdown) | ACTIVE | 2026-12-20 | 0 | 1 | 14 | MIT | ✓ |
| [meta](https://github.com/rtynbirf/meta) | ACTIVE | 2026-12-20 | 2 | 3 | 7 | MIT | ✓ |
| [meta-layer-kit](https://github.com/rtynbirf/meta-layer-kit) | ACTIVE | 2026-12-20 | 1 | 2 | 6 | MIT | ✓ |
| [mirror-vault](https://github.com/rtynbirf/mirror-vault) | ACTIVE | 2026-12-20 | 0 | 1 | 8 | MIT | ✓ |
| [nemoy-svidetel](https://github.com/rtynbirf/nemoy-svidetel) | ACTIVE | 2026-12-20 | 5 | 6 | 5 | MIT | ✓ |
| [neutral-browser](https://github.com/rtynbirf/neutral-browser) | ACTIVE | 2026-12-20 | 6 | 8 | 16 | NOASSERTION | ✓ |
| [noosetka](https://github.com/rtynbirf/noosetka) | ACTIVE | 2026-12-20 | 2 | 3 | 3 | MIT | ✓ |
| [nous](https://github.com/rtynbirf/nous) | ACTIVE | 2026-12-20 | 2 | 3 | 19 | MIT | ✓ |
| [os-forge](https://github.com/rtynbirf/os-forge) | ACTIVE | 2026-12-20 | 2 | 3 | 11 | MIT | ✓ |
| [phoenix-engine](https://github.com/rtynbirf/phoenix-engine) | ACTIVE | 2026-12-20 | 0 | 1 | 2 | MIT | ✓ |
| [polimat-hub](https://github.com/rtynbirf/polimat-hub) | ACTIVE | 2026-12-20 | 9 | 11 | 23 | Apache-2.0 | ✓ |
| [polimat-task174](https://github.com/rtynbirf/polimat-task174) | ACTIVE | 2026-12-20 | 1 | 2 | 12 | CC-BY-4.0 | ✓ |
| [polymat-hive](https://github.com/rtynbirf/polymat-hive) | ACTIVE | 2026-12-20 | 1 | 5 | 17 | MIT | ✓ |
| [polymath-atlas](https://github.com/rtynbirf/polymath-atlas) | ACTIVE | 2026-12-20 | 2 | 3 | 11 | NOASSERTION | ✓ |
| [POLYMATH-ATLAS-GESTALT-CANON](https://github.com/rtynbirf/POLYMATH-ATLAS-GESTALT-CANON) | ACTIVE | 2026-12-20 | 1 | 2 | 11 | MIT | ✓ |
| [polymath-atlas-v107](https://github.com/rtynbirf/polymath-atlas-v107) | ACTIVE | 2026-12-20 | 1 | 2 | 11 | MIT | ✓ |
| [polymath-core](https://github.com/rtynbirf/polymath-core) | ACTIVE | 2026-12-20 | 6 | 7 | 13 | MIT | ✓ |
| [polymath-gen](https://github.com/rtynbirf/polymath-gen) | ACTIVE | 2026-12-20 | 0 | 1 | 9 | MIT | ✓ |
| [polymath-multiagent](https://github.com/rtynbirf/polymath-multiagent) | ACTIVE | 2026-12-20 | 6 | 16 | 12 | MIT | ✓ |
| [polymath-os](https://github.com/rtynbirf/polymath-os) | ACTIVE | 2026-12-20 | 11 | 12 | 29 | MIT | ✓ |
| [polymath-stckg-core](https://github.com/rtynbirf/polymath-stckg-core) | ACTIVE | 2026-12-20 | 2 | 3 | 11 | MIT | ✓ |
| [polymath-tools-atlas](https://github.com/rtynbirf/polymath-tools-atlas) | ACTIVE | 2026-12-20 | 1 | 2 | 12 | MIT | ✓ |
| [red-thread-debt-audit](https://github.com/rtynbirf/red-thread-debt-audit) | ACTIVE | 2026-12-20 | 1 | 2 | 11 | CC-BY-4.0 | ✓ |
| [release-vault](https://github.com/rtynbirf/release-vault) | ACTIVE | 2026-12-20 | 5 | 6 | 18 | MIT | ✓ |
| [relomat](https://github.com/rtynbirf/relomat) | ACTIVE | 2026-12-20 | 0 | 1 | 8 | NOASSERTION | ✓ |
| [rent-mechanism-q43](https://github.com/rtynbirf/rent-mechanism-q43) | ACTIVE | 2026-12-20 | 1 | 2 | 11 | CC-BY-4.0 | ✓ |
| [repo-doctrine](https://github.com/rtynbirf/repo-doctrine) | ACTIVE | 2026-12-20 | 7 | 14 | 24 | CC-BY-4.0 | ✓ |
| [repo-seed](https://github.com/rtynbirf/repo-seed) | ACTIVE | 2026-12-20 | 5 | 6 | 11 | CC-BY-4.0 | ✓ |
| [revo](https://github.com/rtynbirf/revo) | ACTIVE | 2026-12-20 | 6 | 7 | 15 | MIT | ✓ |
| [rtynbirf](https://github.com/rtynbirf/rtynbirf) | ACTIVE | 2026-12-20 | 4 | 6 | 31 | MIT | ✓ |
| [rtynbirf.github.io](https://github.com/rtynbirf/rtynbirf.github.io) | ACTIVE | 2026-12-20 | 5 | 6 | 19 | MIT | ✓ |
| [rumu](https://github.com/rtynbirf/rumu) | ACTIVE | 2026-12-20 | 2 | 3 | 8 | MIT | ✓ |
| [runtime-protocol](https://github.com/rtynbirf/runtime-protocol) | ACTIVE | 2026-12-20 | 5 | 6 | 16 | Apache-2.0 | ✓ |
| [ruvson](https://github.com/rtynbirf/ruvson) | ACTIVE | 2026-12-20 | 6 | 7 | 12 | MIT | ✓ |
| [ruvson-lyrics](https://github.com/rtynbirf/ruvson-lyrics) | ACTIVE | 2026-12-20 | 7 | 8 | 17 | MIT | ✓ |
| [ruvson-rse2](https://github.com/rtynbirf/ruvson-rse2) | ACTIVE | 2026-12-20 | 2 | 3 | 12 | MIT | ✓ |
| [singulyar](https://github.com/rtynbirf/singulyar) | ACTIVE | 2026-12-20 | 52 | 74 | 30 | MIT | ✓ |
| [singulyar-a0-audit](https://github.com/rtynbirf/singulyar-a0-audit) | ACTIVE | 2026-12-19 | 5 | 6 | 12 | MIT | ✓ |
| [singulyar-llm](https://github.com/rtynbirf/singulyar-llm) | ACTIVE | 2026-12-20 | 2 | 3 | 11 | Apache-2.0 | ✓ |
| [svobodny-dom](https://github.com/rtynbirf/svobodny-dom) | ACTIVE | 2026-12-20 | 0 | 1 | 3 | MIT | ✓ |
| [task-graph-propagator](https://github.com/rtynbirf/task-graph-propagator) | ACTIVE | 2026-12-20 | 2 | 3 | 10 | Apache-2.0 | ✓ |
| [uace](https://github.com/rtynbirf/uace) | ACTIVE | 2026-12-20 | 6 | 7 | 12 | MIT | ✓ |
| [uace-pml](https://github.com/rtynbirf/uace-pml) | ACTIVE | 2026-12-20 | 1 | 2 | 12 | MIT | ✓ |
| [uace-polymat](https://github.com/rtynbirf/uace-polymat) | ACTIVE | 2026-12-20 | 2 | 3 | 11 | MIT | ✓ |
| [universal-agent](https://github.com/rtynbirf/universal-agent) | ACTIVE | 2026-12-20 | 0 | 0 | 5 | MIT | ✓ |
| [voice-atlas-llm](https://github.com/rtynbirf/voice-atlas-llm) | ACTIVE | 2026-12-20 | 6 | 7 | 15 | MIT | ✓ |
| [web-evolution-1991-2026](https://github.com/rtynbirf/web-evolution-1991-2026) | ACTIVE | 2026-12-20 | 2 | 3 | 10 | CC-BY-4.0 | ✓ |
| [windows-chronicle](https://github.com/rtynbirf/windows-chronicle) | ACTIVE | 2026-12-20 | 2 | 3 | 9 | CC-BY-4.0 | ✓ |
| [yazyk-skvoz-epohi](https://github.com/rtynbirf/yazyk-skvoz-epohi) | ACTIVE | 2026-12-20 | 2 | 3 | 10 | NOASSERTION | ✓ |

## 4. Полный реестр открытых PR — классификация каждого (464)

Колонки: возраст = дней от создания; CI = падающих check-runs на head SHA (для clean/unstable).

| Репо | PR | Возраст дн | Класс | CI ✗ | База | Заголовок | Следующее действие |
|---|---|---|---|---|---|---|---|
| .github | #33 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | build(deps): bump actions/checkout from 4 to 7 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| .github | #34 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | build(deps): bump github/codeql-action/upload-sarif from 4.39.4  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| .github | #35 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | build(deps): bump ossf/scorecard-action from 2.5.0 to 2.6.0 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| .github | #40 | 5 | CONFLICTS_NEEDS_REBASE | 0 | main | R-1215-A · док раунда polimat-zai: пломба + связь + карта + зако | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| .github | #54 | 5 | CONFLICTS_NEEDS_REBASE | 0 | main | Clarify H16 evidence boundary | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| .github | #58 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump actions/setup-python from 5.6.0 to 7.1.0 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| .github | #59 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/autobuild from 4.39.5 to 4.39.7 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| .github | #60 | 1 | CONFLICTS_NEEDS_REBASE | 0 | main | docs(protocol): integrate GENESIS process semantics account-wide | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| agryp | #18 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump actions/checkout from 4.4.0 to 7.0.1 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| agryp | #19 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump ossf/scorecard-action from 2.5.0 to 2.6.0 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| agryp | #20 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump rtynbirf/cell-swarm/.github/workflows/cell-canonical.yml fr | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| agryp | #21 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.5 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| agryp | #22 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.5  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| cell-rs | #16 | 8 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/upload-sarif from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| cell-rs | #17 | 8 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/autobuild from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| cell-rs | #18 | 8 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/init from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| cell-rs | #20 | 1 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump the github-actions group across 1 directory wi | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| cell-swarm | #34 | 13 | STATE_UNKNOWN | 0 | main | Внедрить закон завершённого результата | открыть diff вручную (обычно объёмный автомат-тик) → перебазировать или списать |
| cell-swarm | #40 | 12 | CONFLICTS_NEEDS_REBASE | 0 | main | Сделать обновление генома атомарным при неполной сверке | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| cell-swarm | #41 | 12 | CONFLICTS_NEEDS_REBASE | 0 | main | memory: пересверить TTL записей и сохранить прежнюю цепь в архив | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| cell-swarm | #47 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump actions/checkout from 4.4.0 to 7.0.1 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| cell-swarm | #48 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump ossf/scorecard-action from 2.5.0 to 2.6.0 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| cell-swarm | #49 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/upload-sarif from 4.39.3 to 4.39.5 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| cell-swarm | #50 | 5 | DRAFT_WIP | 0 | main | test: account organism acceptance pilot | владелец: доработать или списать по правилу суперсессии |
| cell-swarm | #55 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump the github-actions group across 1 directory with 6 updates | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| cell65-host | #20 | 13 | STATE_UNKNOWN | 0 | main | Внедрить закон завершённого результата | открыть diff вручную (обычно объёмный автомат-тик) → перебазировать или списать |
| cell65-host | #24 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/init from 4.39.5 to 4.39. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| cell65-host | #25 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.5 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| cell65-host | #26 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/analyze from 4.39.5 to 4. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| cell65-host | #27 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.5  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| code | #10 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| code | #12 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/analyze from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| code | #13 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/autobuild from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| code | #14 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/init from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| code | #16 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump the github-actions group with 5 updates | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| combain-v2 | #28 | 13 | STATE_UNKNOWN | 0 | main | Внедрить закон завершённого результата | открыть diff вручную (обычно объёмный автомат-тик) → перебазировать или списать |
| combain-v2 | #30 | 5 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump zizmorcore/zizmor-action from 0.8.1 to 0.9.2 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| combain-v2 | #31 | 5 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.3  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| combain-v2 | #32 | 5 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/analyze from 4.39.4 to 4. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| combain-v2 | #34 | 5 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.3 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| commons | #17 | 13 | STATE_UNKNOWN | 0 | main | Внедрить закон завершённого результата | открыть diff вручную (обычно объёмный автомат-тик) → перебазировать или списать |
| disciplina-myshleniya | #6 | 13 | STATE_UNKNOWN | 0 | main | Внедрить закон завершённого результата | открыть diff вручную (обычно объёмный автомат-тик) → перебазировать или списать |
| disciplina-myshleniya | #10 | 13 | CHECKS_FAILING | 1 | main | Подтвердить LIVE: ядро присутствует в репозитории | чинить в нижнем ответственном PR стека, не в верхнем |
| domovenok | #16 | 13 | STATE_UNKNOWN ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| domovenok | #17 | 13 | STATE_UNKNOWN | 0 | main | Внедрить закон завершённого результата | открыть diff вручную (обычно объёмный автомат-тик) → перебазировать или списать |
| domovoy | #11 | 13 | STATE_UNKNOWN ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| domovoy | #12 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| domovoy | #18 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump the github-actions group with 2 updates | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| domovoy-ritual | #2 | 13 | STATE_UNKNOWN | 0 | main | Внедрить закон завершённого результата | открыть diff вручную (обычно объёмный автомат-тик) → перебазировать или списать |
| domovoy-ritual | #5 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump actions/upload-artifact from 4.6.2 to 7.0.2 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| domovoy-tweaker | #31 | 13 | STATE_UNKNOWN | 0 | main | Внедрить закон завершённого результата | открыть diff вручную (обычно объёмный автомат-тик) → перебазировать или списать |
| domovoy-tweaker | #33 | 12 | CONFLICTS_NEEDS_REBASE | 0 | main | Safe-publication: ci-report без force-push | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| door-zero | #10 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | build(deps): bump actions/checkout from 4.4.0 to 7.0.1 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| door-zero | #11 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | build(deps): bump ossf/scorecard-action from 2.5.0 to 2.6.0 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| door-zero | #12 | 13 | STATE_UNKNOWN ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| door-zero | #13 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| door-zero | #17 | 8 | CONFLICTS_NEEDS_REBASE | 0 | main | build(deps): bump github/codeql-action/autobuild from 4.39.5 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| door-zero | #20 | 1 | READY_FOR_REVIEW | 0 | main | chore(deps): bump github/codeql-action/analyze from 4.39.6 to 4. | human review — финальное слово за Хозяином |
| door-zero | #21 | 1 | READY_FOR_REVIEW | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.5  | human review — финальное слово за Хозяином |
| edinyy-svod | #21 | 1 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/analyze from 4.39.5 to 4.39.7 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| edinyy-svod | #22 | 1 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/autobuild from 4.39.5 to 4.39.7 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| edinyy-svod | #23 | 1 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/init from 4.39.5 to 4.39.7 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| edinyy-svod | #24 | 1 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/upload-sarif from 4.39.5 to 4.39.7 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ekonomika | #14 | 13 | STATE_UNKNOWN ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| ekonomika | #15 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ekonomika | #18 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.4  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ekonomika | #19 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.5 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ekspozicii | #12 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ekspozicii | #15 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/analyze from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ekspozicii | #16 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/init from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ekspozicii | #18 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/autobuild from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ekspozicii | #19 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump the github-actions group with 2 updates | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| factum | #1 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | build(deps): bump actions/upload-artifact from 4.6.2 to 7.0.2 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| factum | #2 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | build(deps): bump actions/setup-python from 5.6.0 to 7.1.0 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| factum | #4 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| factum | #7 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Подтвердить LIVE: ядро присутствует в репозитории | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| factum | #10 | 5 | DRAFT_WIP | 0 | main | test: account organism acceptance pilot | владелец: доработать или списать по правилу суперсессии |
| fond-host | #8 | 13 | STATE_UNKNOWN ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| fond-host | #9 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| fond-host | #12 | 7 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/init from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| fond-host | #13 | 7 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/autobuild from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| fond-host | #15 | 7 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/analyze from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| fond-host | #16 | 0 | READY_FOR_REVIEW | 0 | main | chore(deps): bump the github-actions group with 5 updates | human review — финальное слово за Хозяином |
| free-man | #13 | 13 | STATE_UNKNOWN ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| free-man | #14 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| free-man | #17 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/analyze from 4.39.5 to 4. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| free-man | #18 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.4  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| free-man | #19 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.5 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| free-man | #20 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/init from 4.39.5 to 4.39. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| genesis-v05 | #4 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump actions/checkout from 4.4.0 to 7.0.1 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| genesis-v05 | #24 | 4 | DRAFT_WIP | 0 | main | Give the witness an independent rule interpreter | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #27 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | PROD v1.1: конвейер G0–G7, ТЗ-дополнение, дорожная карта v1.1, п | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| genesis-v05 | #28 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | PILOT 001: executable animatic production sprint | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| genesis-v05 | #29 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | PILOT 001: playable browser animatic preview | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| genesis-v05 | #30 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | GEN-APO-001: character-driven screenplay, timed storyboard and v | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| genesis-v05 | #31 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Add playable rough animatic for GEN-APO-001 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| genesis-v05 | #33 | 3 | DRAFT_WIP | 0 | main | Add scheduled production task dispatcher for «А ПОЧЕМУ?» | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #34 | 3 | DRAFT_WIP | 0 | automation/production-task-dispatcher-v1 | Add scheduled GitHub task issue synchronization | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #38 | 3 | DRAFT_WIP | 0 | automation/production-task-issue-sync-v1 | Add authenticated external agent execution bridge for production | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #39 | 3 | DRAFT_WIP | 0 | automation/agent-execution-bridge-v1 | Harden agent execution bridge task provenance validation | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #40 | 3 | DRAFT_WIP | 0 | automation/agent-bridge-hardening-v1 | Prevent signed agent task payloads leaking through HTTP redirect | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #45 | 3 | DRAFT_WIP | 0 | main | AAPS: add provenance-safe registry tooling, pinned adapter and s | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #49 | 2 | DRAFT_WIP | 0 | main | Nauka: interactive Euler theorem learning screen | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #50 | 2 | DRAFT_WIP | 0 | main | AAPS: add manifest integrity validation | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #51 | 2 | DRAFT_WIP | 0 | main | AAPS: evidence-labeled F36 Lighting Engine proposal | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #52 | 2 | DRAFT_WIP | 0 | main | Production: EP002 shot-level animatic timing and EDL | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #53 | 2 | DRAFT_WIP | 0 | main | Production: build EP002 260-second dialogue audio premix | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #54 | 2 | DRAFT_WIP | 0 | main | Production: assemble EP002 dialogue, effects and series jingle | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #56 | 2 | DRAFT_WIP | 0 | main | Euler Explorer: isolated topology and interaction regression | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #59 | 2 | DRAFT_WIP | 0 | main | fix(ep001): make final renderer deterministic | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #64 | 2 | NEEDS_UPDATE | 0 | main | EP001: bind loudness QC to measured post-limiter master | update branch (merge origin/main) → перегнать проверки |
| genesis-v05 | #66 | 2 | DRAFT_WIP | 0 | main | docs(aaps): recover F31 Lip Sync & Dialogue draft | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #69 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | Governance: require stable agent PR gate and independent G4/G5 r | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| genesis-v05 | #71 | 2 | DRAFT_WIP | 0 | main | AAPS: author complete v1.0 contracts for C12/C13/C14/C16/C17/I74 | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #72 | 2 | NEEDS_UPDATE | 0 | main | Harden AAPS evidence manifest validation | update branch (merge origin/main) → перегнать проверки |
| genesis-v05 | #74 | 2 | DRAFT_WIP | 0 | main | Production: prepare EP002 shot artwork for animatic assembly | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #75 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | docs: prevent slideshow being passed off as animation | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| genesis-v05 | #78 | 2 | DRAFT_WIP | 0 | main | EP002: assemble 4:20 picture-and-sound cut with 30 recorded voic | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #79 | 2 | DRAFT_WIP | 0 | main | EP002: production reality audit and industry benchmark | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #80 | 2 | DRAFT_WIP | 0 | main | Integrate studio-grade animation production engine | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #81 | 2 | DRAFT_WIP | 0 | main | Integrate production readiness and EP002 animatic build contract | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #82 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | Integrate proven animation production practices into AAPS | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| genesis-v05 | #98 | 2 | NEEDS_UPDATE | 0 | main | Build our emergent multi-center production architecture and pres | update branch (merge origin/main) → перегнать проверки |
| genesis-v05 | #99 | 2 | DRAFT_WIP | 0 | docs/aaps-mi-016-production-critique-20261218 | Audit EP002 live-animation gap before building the scene runtime | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #100 | 2 | DRAFT_WIP | 0 | docs/aaps-mi-016-production-critique-20261218 | Assess story and dramaturgy positions 70–98 | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #101 | 2 | DRAFT_WIP | 0 | work/aaps-stage4-assessment-20261218 | Propose emergent shot quality evidence composition | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #103 | 2 | DRAFT_WIP | 0 | docs/aaps-mi-016-production-critique-20261218 | Implement and validate WTIE v1.0 runtime | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #104 | 2 | DRAFT_WIP | 0 | main | Integrate AAPS Emergent Production Fabric and GENESIS WTIE | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #105 | 1 | DRAFT_WIP | 0 | integration/aaps-genesis-wtie-20261218 | Add lossless PID0/PID1 interoperability kernel to WTIE | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #106 | 1 | NEEDS_UPDATE | 0 | main | Bump actions/upload-artifact from 4.6.0 to 7.0.2 | update branch (merge origin/main) → перегнать проверки |
| genesis-v05 | #107 | 1 | NEEDS_UPDATE | 0 | main | Bump actions/setup-python from 5.6.0 to 7.1.0 | update branch (merge origin/main) → перегнать проверки |
| genesis-v05 | #108 | 1 | DRAFT_WIP | 0 | main | Enforce explicit sign-off before downstream production gates | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #109 | 1 | DRAFT_WIP | 0 | aaps/authored-cycle-contracts-v1.0-main-2026-12-18 | AAPS: define facial, acting, audio and motion ownership contract | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #110 | 1 | DRAFT_WIP | 0 | main | Production: stage 1 items 11–20 with evidence-based quality gate | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #111 | 1 | DRAFT_WIP | 0 | production-cycle-stage1-items-11-20 | Production: stage 1 items 21–30 — governance, workflow and accep | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #112 | 1 | DRAFT_WIP | 0 | production-cycle-stage1-items-21-30 | Production: stage 2 research items 31–40 — evidence and provenan | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #113 | 1 | DRAFT_WIP | 0 | production-cycle-stage2-items-31-40 | Production: stage 2 items 41–47 — motion, science and rights con | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #114 | 1 | DRAFT_WIP | 0 | production-cycle-stage2-items-41-47 | Production: close research stage items 48–50 with verified hando | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #115 | 1 | DRAFT_WIP | 0 | production-cycle-stage2-items-48-50 | Production: stage 3 items 51–60 — ideation and concept options | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #116 | 1 | DRAFT_WIP | 0 | production-cycle-stage3-items-51-60 | Production: complete stage 3 items 61–69 — concept evaluation an | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #117 | 1 | DRAFT_WIP | 0 | production-cycle-stage3-items-61-69 | Production: stage 4 items 70–80 — story structure and dramatic a | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #118 | 1 | DRAFT_WIP | 0 | production-cycle-stage4-items-70-80 | Production: complete stage 4 items 81–98 — character arcs and st | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #119 | 1 | DRAFT_WIP | 0 | production-cycle-stage4-items-81-98 | Production: stage 5 items 99–110 — script plan, scenes and dialo | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #120 | 1 | DRAFT_WIP | 0 | production-cycle-stage5-items-99-110 | Production: complete stage 5 items 111–125 — script QA and appro | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #121 | 1 | DRAFT_WIP | 0 | production-cycle-stage5-items-111-125 | Production: stage 6 items 126–140 — scene, shot and asset breakd | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #122 | 1 | DRAFT_WIP | 0 | production-cycle-stage6-items-126-140 | Production: complete stage 6 items 141–149 — estimates, risks an | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #123 | 1 | DRAFT_WIP | 0 | production-cycle-stage6-items-141-149 | Production: stage 7 items 150–165 — director vision and visual l | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #124 | 1 | DRAFT_WIP | 0 | production-cycle-stage7-items-150-165 | Production: complete stage 7 items 166–170 — visual bible and ap | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #125 | 1 | DRAFT_WIP | 0 | production-cycle-stage7-items-166-170 | Production: stage 8 items 171–190 — character roster, behavior a | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #126 | 1 | DRAFT_WIP | 0 | production-cycle-stage8-items-171-190 | Production: complete stage 8 items 191–212 — character design an | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #127 | 1 | DRAFT_WIP | 0 | production-cycle-stage8-items-191-212 | Production: stage 9 items 213–242 — environments, locations and  | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #128 | 1 | DRAFT_WIP | 0 | production-cycle-stage9-items-213-242 | Production: stage 10 items 243–266 — art style development | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #129 | 1 | DRAFT_WIP | 0 | production-cycle-stage10-items-243-266 | Production: stage 11 items 267–290 — composition and visual stag | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #130 | 1 | DRAFT_WIP | 0 | production-cycle-stage11-items-267-290 | Stage 12 — Camera & Cinematography (items 291–316) | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #131 | 1 | DRAFT_WIP | 0 | production-cycle-stage12-items-291-316 | Stage 13 — Storyboard Development (items 317–345) | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #132 | 1 | DRAFT_WIP | 0 | production-cycle-stage13-items-317-345 | Stage 14 — Animatic & Preliminary Editing (items 346–366) | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #133 | 1 | DRAFT_WIP | 0 | production-cycle-stage14-items-346-366 | Stage 15 — Previsualization (items 367–382) | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #135 | 1 | DRAFT_WIP | 0 | integration/aaps-genesis-wtie-20261218 | GENESIS: make emergence and becoming the cross-layer architectur | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #137 | 1 | DRAFT_WIP | 0 | work/genesis-emergence-ontology-scenarios-registry-20261219 | feat(genesis): publish executable causal runtime to GHCR | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #138 | 1 | DRAFT_WIP | 0 | main | docs(production): reconcile live roadmap, gates and acceptance e | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #139 | 1 | DRAFT_WIP | 0 | main | fix(ep003): preserve embedded pipes in cue-sheet validation | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #142 | 1 | DRAFT_WIP | 0 | main | fix(production): establish one canonical TZ authority | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #143 | 1 | DRAFT_WIP | 0 | main | fix(audio): persist post-limiter loudness measurement with maste | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #145 | 1 | DRAFT_WIP | 0 | main | research(aaps): Continuity Control candidate I67 | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #146 | 1 | DRAFT_WIP | 0 | main | feat(production): add evidence-backed 212-step cycle engine | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #148 | 1 | DRAFT_WIP | 0 | main | fix(visual): fail closed on unresolved character canon | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #149 | 1 | DRAFT_WIP | 0 | main | feat(production): harden read-only production watcher | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #150 | 1 | DRAFT_WIP | 0 | main | fix(ep003): prohibit direct Sun viewing in all production materi | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #180 | 1 | CONFLICTS_NEEDS_REBASE | 0 | feat/production-cycle-212-engine | WP01: implement GEN-PROD-014–054 production planning | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| genesis-v05 | #182 | 1 | DRAFT_WIP | 0 | feat/production-cycle-212-engine | INT: production engine, full catalog loader, and Stage 01 | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #183 | 1 | NEEDS_UPDATE | 0 | main | ТЗ v2 и дорожная карта мультиагентной системы; default-deny ревь | update branch (merge origin/main) → перегнать проверки |
| genesis-v05 | #186 | 1 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-046: license compliance for production resources | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #187 | 1 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-047: source-attributed reference library | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #188 | 1 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-048: fact and assumption register | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #189 | 1 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-049: Research Package assembly and handoff | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #190 | 1 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-050: reviewed research handoff to creative development | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #191 | 1 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-051: initial creative idea generation framework | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #192 | 1 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-052: central idea development | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #193 | 1 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-053: unique creative concept development | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #194 | 0 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-054: main theme definition | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #195 | 0 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-055: main thought / thesis definition | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #196 | 0 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-056: story problem and dramatic conflict | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #197 | 0 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-057: unique differentiator definition | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #199 | 0 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-058: logline compiler and validation | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #200 | 0 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-059: short synopsis compiler and validation | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #201 | 0 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-060: multiple concept variants | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #202 | 0 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-061: evidence-backed concept scoring and ranking | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #203 | 0 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-062: target audience fit assessment | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #204 | 0 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-063: dramatic potential assessment | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #205 | 0 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-064: visual potential assessment | владелец: доработать или списать по правилу суперсессии |
| genesis-v05 | #206 | 0 | DRAFT_WIP | 0 | agent/wp01-full-production | GEN-PROD-065: expressive animation scene feasibility | владелец: доработать или списать по правилу суперсессии |
| github-doctrine | #11 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| github-doctrine | #13 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/init from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| github-doctrine | #14 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/autobuild from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| github-doctrine | #16 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/analyze from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| github-doctrine | #17 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump the github-actions group with 2 updates | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| global-video-platforms-registry | #13 | 13 | STATE_UNKNOWN ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| global-video-platforms-registry | #14 | 13 | STATE_UNKNOWN | 0 | main | Внедрить закон завершённого результата | открыть diff вручную (обычно объёмный автомат-тик) → перебазировать или списать |
| global-video-platforms-registry | #16 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Добавить краснение и CI-защиту публичных evidence | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| global-video-platforms-registry | #18 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.38.3  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| H-PE11-PHOENIX | #18 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.5  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| H-PE11-PHOENIX | #19 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/analyze from 4.39.5 to 4. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| H-PE11-PHOENIX | #20 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.5 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| H-PE11-PHOENIX | #21 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/init from 4.39.5 to 4.39. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| H-PE11-PHOENIX | #22 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | Record INIT-CONV-001 provenance handoff | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| hologram | #10 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| hologram | #11 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| hologram | #14 | 5 | DRAFT_WIP | 0 | main | test: account organism acceptance pilot | владелец: доработать или списать по правилу суперсессии |
| hologram | #15 | 1 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.5 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| hologram | #16 | 1 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/analyze from 4.39.5 to 4. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| hologram | #17 | 1 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/init from 4.39.5 to 4.39. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| hologram | #18 | 1 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.5  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| index | #14 | 15 | DRAFT_WIP | 0 | main | docs(index): correct AGENTS.md discovery and inheritance contrac | владелец: доработать или списать по правилу суперсессии |
| index | #15 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| index | #16 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| index | #22 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/upload-sarif from 4.39.4 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| index | #24 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/autobuild from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| index | #25 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/analyze from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| index | #26 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump the github-actions group with 2 updates | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| inv-automat | #8 | 11 | READY_FOR_REVIEW | 0 | main | Run deep verification on fresh inventory claims | human review — финальное слово за Хозяином |
| inv-automat | #12 | 11 | CONFLICTS_NEEDS_REBASE | 0 | main | Fix Python runtime verifier dependency bootstrap | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| inv-automat | #13 | 10 | READY_FOR_REVIEW | 0 | main | контроль шрама pytest в СМОУК-СТРАЖ | human review — финальное слово за Хозяином |
| inv-automat | #16 | 2 | CHECKS_FAILING | 1 | main | Bump actions/upload-artifact from 4.6.2 to 7.0.2 | чинить в нижнем ответственном PR стека, не в верхнем |
| invariant-manifest | #8 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| invariant-manifest | #12 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/analyze from 4.39.5 to 4. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| invariant-manifest | #13 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.5 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| invariant-manifest | #14 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/init from 4.39.5 to 4.39. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| invariant-manifest | #15 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.4  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| karaoke-dream | #18 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/init from 4.39.3 to 4.39.5 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| karaoke-dream | #22 | 11 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump actions/setup-node from 7.1.0 to 7.2.0 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| karaoke-dream | #24 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/analyze from 4.39.3 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| karaoke-dream | #25 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/upload-sarif from 4.39.4 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| karaoke-dream | #26 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump the github-actions group with 3 updates | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| karta | #28 | 14 | DRAFT_WIP | 0 | main | Audit Singulyar doors against the 91-repository fleet | владелец: доработать или списать по правилу суперсессии |
| karta | #29 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| karta | #30 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| karta | #34 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Исправить частичный счёт и ложную тревогу карты при конкурентных | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| karta | #36 | 12 | CONFLICTS_NEEDS_REBASE | 0 | main | Safe-publication: ассеты релиза без --clobber | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| kb | #11 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| kb | #13 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/init from 4.39.5 to 4.39. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| kb | #14 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/analyze from 4.39.5 to 4. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| kb | #15 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.4  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| kb | #16 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.5 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| khozyain | #10 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| khozyain | #12 | 11 | CONFLICTS_NEEDS_REBASE | 0 | main | Record SSOT provenance and fail closed on REVO obhod | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| khozyain | #13 | 11 | READY_FOR_REVIEW | 0 | fix/witness-provenance-revo-failfast-20261209 | Implement repository-count-independent capability verifier | human review — финальное слово за Хозяином |
| khozyain | #14 | 11 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/upload-sarif from 4.39.3 to 4.39.5 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| khozyain | #16 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump actions/checkout from 4 to 7 in the github-actions group ac | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| language-through-the-ages | #8 | 13 | STATE_UNKNOWN ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| language-through-the-ages | #9 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| lean-canon | #13 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| lean-canon | #14 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| lean-canon | #17 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.5  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| lean-canon | #18 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.5 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| lean-canon | #19 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/analyze from 4.39.5 to 4. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| lean-canon | #20 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/init from 4.39.5 to 4.39. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| lex-naturae | #11 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| lex-naturae | #17 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump actions/checkout from 4.2.2 to 7.0.1 in the gi | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| lfs-core | #10 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| lfs-core | #11 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| lfs-core | #15 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.5 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| lfs-core | #16 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/init from 4.39.5 to 4.39. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| lfs-core | #17 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/analyze from 4.39.5 to 4. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| linguistic-code | #1 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump actions/upload-artifact from 4.6.2 to 7.0.2 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| linguistic-code | #4 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| meta | #3 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | build(deps): bump actions/checkout from 4 to 7 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| meta | #4 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| meta-layer-kit | #3 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| nemoy-svidetel | #4 | 16 | DRAFT_WIP | 0 | main | feat(nemoy): preserve SINGULAR EIR integration evidence | владелец: доработать или списать по правилу суперсессии |
| nemoy-svidetel | #5 | 14 | STATE_UNKNOWN | 0 | main | witness: prevent self-confirmation and estimate independence fro | открыть diff вручную (обычно объёмный автомат-тик) → перебазировать или списать |
| nemoy-svidetel | #6 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| nemoy-svidetel | #12 | 5 | DRAFT_WIP | 0 | main | test: account organism acceptance pilot | владелец: доработать или списать по правилу суперсессии |
| nemoy-svidetel | #14 | 2 | READY_FOR_REVIEW | 0 | main | Add append-only conversation provenance ledger | human review — финальное слово за Хозяином |
| neutral-browser | #16 | 13 | STATE_UNKNOWN ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| neutral-browser | #17 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| neutral-browser | #20 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.5 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| neutral-browser | #21 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/analyze from 4.39.5 to 4. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| neutral-browser | #22 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/init from 4.39.5 to 4.39. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| neutral-browser | #23 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.5  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| noosetka | #3 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| noosetka | #17 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump actions/checkout from 4.4.0 to 7.0.1 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| nous | #34 | 13 | STATE_UNKNOWN ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| nous | #35 | 13 | STATE_UNKNOWN | 0 | main | Внедрить закон завершённого результата | открыть diff вручную (обычно объёмный автомат-тик) → перебазировать или списать |
| os-forge | #5 | 13 | STATE_UNKNOWN | 0 | main | Внедрить закон завершённого результата | открыть diff вручную (обычно объёмный автомат-тик) → перебазировать или списать |
| os-forge | #11 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.38.3  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polimat-hub | #110 | 14 | DRAFT_WIP | 0 | main | AUDIT: site ↔ repository crosswalk (2026-12-06) | владелец: доработать или списать по правилу суперсессии |
| polimat-hub | #116 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polimat-hub | #140 | 8 | CONFLICTS_NEEDS_REBASE | 0 | main | build(deps): bump actions/upload-artifact from 4 to 7 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polimat-hub | #141 | 8 | CONFLICTS_NEEDS_REBASE | 0 | main | build(deps): bump actions/checkout from 4 to 7 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polimat-hub | #142 | 8 | CONFLICTS_NEEDS_REBASE | 0 | main | build(deps): bump actions/setup-python from 5 to 7 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polimat-hub | #143 | 7 | DRAFT_WIP | 0 | main | docs(genesis-lfs): preserve living-knowledge synthesis and integ | владелец: доработать или списать по правилу суперсессии |
| polimat-hub | #147 | 5 | CONFLICTS_NEEDS_REBASE | 0 | main | LAW-03 · ЗАКОН-СТРАЖ DONE — coverage-числа и drift-гейт закона ( | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polimat-hub | #149 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump the github-actions group with 3 updates | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polimat-hub | #152 | 2 | DRAFT_WIP | 2 | main | Fail closed on Pentad tamper; preserve INIT-GEN-001 handoff | владелец: доработать или списать по правилу суперсессии |
| polimat-task174 | #7 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymat-hive | #21 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | Fix mixed-language auditor gate and actionable findings | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-atlas | #11 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| polymath-atlas | #12 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| POLYMATH-ATLAS-GESTALT-CANON | #8 | 5 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump actions/upload-artifact from 4.6.2 to 7.0.2 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-atlas-v107 | #6 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-core | #11 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| polymath-core | #12 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-core | #15 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/analyze from 4.39.5 to 4. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-core | #16 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/init from 4.39.5 to 4.39. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-core | #17 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.5 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-core | #18 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.3  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-multiagent | #71 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-multiagent | #74 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Добавить диспетчерскую ведомость и протокол интеграции | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-multiagent | #76 | 12 | CONFLICTS_NEEDS_REBASE | 0 | main | USE-056: run real translation and COMET inference on RUVSON trac | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-multiagent | #77 | 12 | CONFLICTS_NEEDS_REBASE | 0 | main | USE CI: закрепить единый snapshot Discipline и RUVSON | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-multiagent | #78 | 12 | DRAFT_WIP | 0 | main | test(USE-056): add pinned track64 peer-backed harness | владелец: доработать или списать по правилу суперсессии |
| polymath-multiagent | #84 | 1 | READY_FOR_REVIEW | 0 | feat/use056-track64-peer-harness | [SECURITY][USE-056] enforce immutable reviewer authorization | human review — финальное слово за Хозяином |
| polymath-os | #58 | 13 | STATE_UNKNOWN ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| polymath-os | #59 | 13 | STATE_UNKNOWN | 0 | main | Внедрить закон завершённого результата | открыть diff вручную (обычно объёмный автомат-тик) → перебазировать или списать |
| polymath-os | #62 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump sigstore/cosign-installer from 4.1.3 to 4.1.4 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-os | #63 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump actions/dependency-review-action from 5.0.0 to 5.0.1 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-os | #64 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump actions/setup-node from 7.1.0 to 7.2.0 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-os | #66 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/upload-sarif from 4.39.3 to 4.39.5 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-os | #67 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump turbo from 2.11.13 to 2.11.14 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-os | #68 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump prettier from 3.10.1 to 3.10.2 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-os | #69 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump @biomejs/biome from 2.6.9 to 2.6.10 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-os | #70 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump aws-actions/configure-aws-credentials from 6.3 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-os | #71 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps-dev): bump @changesets/cli from 3.1.0 to 3.2.0 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-stckg-core | #15 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| polymath-stckg-core | #18 | 5 | DRAFT_WIP | 0 | main | test: account organism acceptance pilot | владелец: доработать или списать по правилу суперсессии |
| polymath-tools-atlas | #12 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.5  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| red-thread-debt-audit | #8 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| release-vault | #13 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| release-vault | #15 | 8 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/analyze from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| release-vault | #17 | 8 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/upload-sarif from 4.39.3 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| release-vault | #19 | 8 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/init from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| release-vault | #20 | 1 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.6 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| rent-mechanism-q43 | #6 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| repo-doctrine | #74 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| repo-doctrine | #78 | 12 | CONFLICTS_NEEDS_REBASE | 0 | main | T17: чинить producer манифеста и обновить handoff T24 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| repo-doctrine | #79 | 12 | CONFLICTS_NEEDS_REBASE | 0 | main | feat(T24): add read-only short-SHA and exact-tag dry-run resolve | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| repo-doctrine | #90 | 2 | READY_FOR_REVIEW | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.5  | human review — финальное слово за Хозяином |
| repo-doctrine | #91 | 2 | CHECKS_FAILING | 1 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.5 to  | чинить в нижнем ответственном PR стека, не в верхнем |
| repo-doctrine | #92 | 2 | READY_FOR_REVIEW | 0 | main | chore(deps): bump github/codeql-action/analyze from 4.39.5 to 4. | human review — финальное слово за Хозяином |
| repo-doctrine | #93 | 2 | READY_FOR_REVIEW | 0 | main | chore(deps): bump github/codeql-action/init from 4.39.5 to 4.39. | human review — финальное слово за Хозяином |
| repo-seed | #4 | 11 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/analyze from 4.39.3 to 4.39.5 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| repo-seed | #5 | 11 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump actions/checkout from 4.2.2 to 7.0.1 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| repo-seed | #6 | 11 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/init from 4.39.3 to 4.39.5 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| repo-seed | #7 | 11 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/upload-sarif from 4.39.3 to 4.39.5 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| repo-seed | #9 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump the github-actions group with 3 updates | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| revo | #11 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/analyze from 4.39.3 to 4.39.5 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| revo | #12 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/init from 4.39.3 to 4.39.5 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| revo | #13 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| revo | #14 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| revo | #17 | 6 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/autobuild from 4.39.3 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| revo | #19 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump zizmorcore/zizmor-action from 0.8.1 to 0.9.2 i | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| rtynbirf | #16 | 15 | DRAFT_WIP | 0 | main | docs(account): make Semantic Core the single P0 objective | владелец: доработать или списать по правилу суперсессии |
| rtynbirf | #19 | 7 | DRAFT_WIP | 0 | main | docs(initiatives): register GENESIS · LFS living-knowledge synth | владелец: доработать или списать по правилу суперсессии |
| rtynbirf | #22 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | Register INIT-CONV-001 conversation provenance | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| rtynbirf | #24 | 2 | DRAFT_WIP | 0 | main | Register INIT-GEN-001 — Emergent Production Fabric AAPS × GENESI | владелец: доработать или списать по правилу суперсессии |
| rtynbirf.github.io | #16 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| rtynbirf.github.io | #26 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.5 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| rtynbirf.github.io | #27 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/init from 4.39.5 to 4.39. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| rtynbirf.github.io | #28 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/analyze from 4.39.5 to 4. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| rtynbirf.github.io | #29 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.5  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| rumu | #3 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| rumu | #4 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| runtime-protocol | #12 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| runtime-protocol | #15 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/autobuild from 4.39.5 to 4.39.7 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| runtime-protocol | #16 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/init from 4.39.5 to 4.39.7 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| runtime-protocol | #17 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/upload-sarif from 4.39.5 to 4.39.7 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| runtime-protocol | #18 | 2 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/analyze from 4.39.5 to 4.39.7 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ruvson | #10 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| ruvson | #11 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ruvson | #15 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.5  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ruvson | #16 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/analyze from 4.39.5 to 4. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ruvson | #17 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.5 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ruvson | #18 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/init from 4.39.5 to 4.39. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ruvson-lyrics | #20 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump ossf/scorecard-action from 2.5.0 to 2.6.0 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ruvson-lyrics | #21 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| ruvson-lyrics | #22 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ruvson-lyrics | #26 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/analyze from 4.39.5 to 4. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ruvson-lyrics | #27 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/init from 4.39.5 to 4.39. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ruvson-lyrics | #28 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/upload-sarif from 4.39.5  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ruvson-lyrics | #29 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump github/codeql-action/autobuild from 4.39.5 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| ruvson-rse2 | #13 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| ruvson-rse2 | #14 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| singulyar | #110 | 16 | CONFLICTS_NEEDS_REBASE | 0 | rumu | Make everyday intent lead to useful existing doors | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| singulyar | #114 | 16 | DRAFT_WIP | 0 | rumu | feat(eir): live capability discovery and verified local agent pi | владелец: доработать или списать по правилу суперсессии |
| singulyar | #119 | 15 | DRAFT_WIP | 0 | rumu | feat(semantic-core): add byte-preserving semantic preservation k | владелец: доработать или списать по правилу суперсессии |
| singulyar | #120 | 15 | DRAFT_WIP | 0 | rumu | docs(semantic-core): publish agent work package, TZ and executio | владелец: доработать или списать по правилу суперсессии |
| singulyar | #134 | 13 | CONFLICTS_NEEDS_REBASE | 0 | rumu | Закрыть V1 и Б-1/Б-2 по фактическим CI и runtime доказательствам | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| singulyar | #149 | 12 | DRAFT_WIP | 0 | main | feat(USE-056): connect HumanChoice to Door 19 session | владелец: доработать или списать по правилу суперсессии |
| singulyar | #153 | 12 | CONFLICTS_NEEDS_REBASE | 0 | rumu | ПАЛАТА · латка lhci-конфига: палата судилась чужим жёстким конфи | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| singulyar | #157 | 11 | READY_FOR_REVIEW | 0 | main | Add reproducible Playwright S18 browser E2E | human review — финальное слово за Хозяином |
| singulyar | #158 | 11 | READY_FOR_REVIEW | 0 | main | Fix S18 backing-track paths against published assets | human review — финальное слово за Хозяином |
| singulyar | #162 | 11 | CONFLICTS_NEEDS_REBASE | 0 | rumu | ·53: восстановление DataChannel и проверка двух устройств | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| singulyar | #171 | 11 | READY_FOR_REVIEW | 0 | main | К26: честный сигналинг-тест, набор без зависаний, гейт Ed25519 | human review — финальное слово за Хозяином |
| singulyar | #173 | 11 | DRAFT_WIP | 0 | main | Add two-isolated-browser SUCP integration test | владелец: доработать или списать по правилу суперсессии |
| singulyar | #174 | 11 | READY_FOR_REVIEW | 0 | main | Gate 2 (identity): конформанс двух независимых реализаций — акка | human review — финальное слово за Хозяином |
| singulyar | #175 | 11 | DRAFT_WIP | 0 | main | Draft: introduce Rust SUCP Core foundation | владелец: доработать или списать по правилу суперсессии |
| singulyar | #178 | 10 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/init from 4.39.3 to 4.39.5 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| singulyar | #179 | 10 | CHECKS_FAILING | 1 | main | Bump actions/setup-node from 4.4.0 to 7.2.0 | чинить в нижнем ответственном PR стека, не в верхнем |
| singulyar | #194 | 10 | DRAFT_WIP | 1 | feat/rust-core-foundation | test(sucp): add three-runtime conformance gate | владелец: доработать или списать по правилу суперсессии |
| singulyar | #195 | 10 | DRAFT_WIP | 2 | main | docs(organism): integrate organism architecture and evidence fra | владелец: доработать или списать по правилу суперсессии |
| singulyar | #201 | 9 | CONFLICTS_NEEDS_REBASE | 0 | rumu | СИНГУЛЯР ·32 — соразмерность адаптивной сцены | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| singulyar | #202 | 9 | DRAFT_WIP | 0 | feat/rust-core-foundation | fix(sucp): harden private-key lifecycle and document epoch/recov | владелец: доработать или списать по правилу суперсессии |
| singulyar | #205 | 9 | DRAFT_WIP | 0 | main | fix(changelog): restore S194/S196-S198 ledger address checks | владелец: доработать или списать по правилу суперсессии |
| singulyar | #206 | 9 | DRAFT_WIP | 0 | rumu | ·22: bounded ICE restart and two-peer Chromium recovery | владелец: доработать или списать по правилу суперсессии |
| singulyar | #212 | 9 | CONFLICTS_NEEDS_REBASE | 0 | main | Встроить SNG-MSG/1 в живой обмен ·21 ↔ ·22 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| singulyar | #213 | 9 | DRAFT_WIP | 0 | main | feat(pwa): installable SINGULYAR + real device speech + intent r | владелец: доработать или списать по правилу суперсессии |
| singulyar | #216 | 9 | DRAFT_WIP | 0 | main | feat(accessibility): voice AAC haptics and direct P2P in ·55 | владелец: доработать или списать по правилу суперсессии |
| singulyar | #219 | 9 | DRAFT_WIP | 0 | main | feat(LINK): durable SUCP mailbox replay and restart recovery | владелец: доработать или списать по правилу суперсессии |
| singulyar | #221 | 8 | DRAFT_WIP | 0 | main | feat(communication): integrate EHC route planning into SNG Tkan | владелец: доработать или списать по правилу суперсессии |
| singulyar | #222 | 8 | DRAFT_WIP | 0 | feat/ehc-sng-orchestration-v0.1 | docs(EHC): v3.2 сквозное ТЗ и агентная дорожная карта | владелец: доработать или списать по правилу суперсессии |
| singulyar | #231 | 8 | DRAFT_WIP | 0 | feat/ehc-sng-orchestration-v0.1 | feat(ehc): add EHC-004 versioned contracts and executable vertic | владелец: доработать или списать по правилу суперсессии |
| singulyar | #232 | 8 | DRAFT_WIP | 0 | feat/ehc-004-versioned-contracts | feat(ehc): implement EHC-110 adapter trust and EHC-120 durable c | владелец: доработать или списать по правилу суперсессии |
| singulyar | #233 | 8 | DRAFT_WIP | 0 | feat/ehc-110-120-production-security-providers | feat(ehc): implement EHC-130 identity-bound human action proofs | владелец: доработать или списать по правилу суперсессии |
| singulyar | #234 | 8 | DRAFT_WIP | 0 | feat/ehc-130-identity-human-action-proof | feat(ehc): implement RFC 8785 JCS EHCPlan serialization and dige | владелец: доработать или списать по правилу суперсессии |
| singulyar | #235 | 8 | DRAFT_WIP | 0 | feat/ehc-140-jcs-plan-digest | feat(ehc): wire AdapterTrustProvider and ConsentAuthority into A | владелец: доработать или списать по правилу суперсессии |
| singulyar | #236 | 8 | DRAFT_WIP | 3 | feat/ehc-150-adapter-os-integration | feat(ehc): bind Adapter OS to durable signed manifest store | владелец: доработать или списать по правилу суперсессии |
| singulyar | #240 | 8 | CONFLICTS_NEEDS_REBASE | 0 | rumu | Replace live ЛАДОМ stage image with clean festive family scene | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| singulyar | #242 | 8 | DRAFT_WIP | 6 | work/wp02-crypto-security | feat(sucp): signed receipts and EHC witness mapping in LINK | владелец: доработать или списать по правилу суперсессии |
| singulyar | #243 | 7 | DRAFT_WIP | 5 | feat/sucp-human-receipts-v1 | fix(sucp): restore strict CSP compatibility in WebKit | владелец: доработать или списать по правилу суперсессии |
| singulyar | #244 | 7 | DRAFT_WIP | 4 | fix/sucp-csp-inline-script-hashes | feat(sucp): persist independent P2P transport events and ACK sta | владелец: доработать или списать по правилу суперсессии |
| singulyar | #245 | 7 | DRAFT_WIP | 0 | fix/sucp-durable-transport-journal | docs(sucp): define interface and durable state contract | владелец: доработать или списать по правилу суперсессии |
| singulyar | #246 | 7 | DRAFT_WIP | 11 | fix/sucp-durable-transport-journal | fix(sucp): restore exact replay ACK and reject transport identit | владелец: доработать или списать по правилу суперсессии |
| singulyar | #247 | 7 | DRAFT_WIP | 0 | fix/sucp-transport-event-idempotency | docs(sucp): define human communicator security and continuity ar | владелец: доработать или списать по правилу суперсессии |
| singulyar | #248 | 6 | DRAFT_WIP | 23 | fix/sucp-transport-event-idempotency | Human Switchboard: connect canonical messages to SUCP without fa | владелец: доработать или списать по правилу суперсессии |
| singulyar | #249 | 6 | DRAFT_WIP | 0 | feat/communicator-ack-recovery | SUCP Relay: preserve one logical event across fresh ciphertext a | владелец: доработать или списать по правилу суперсессии |
| singulyar | #250 | 6 | DRAFT_WIP | 11 | feat/communicator-relay-attempt-dedup | SUCP Browser: isolate device identities in one shared IndexedDB | владелец: доработать или списать по правилу суперсессии |
| singulyar | #251 | 6 | DRAFT_WIP | 9 | feat/communicator-ack-recovery | Build first runnable two-device communicator stand | владелец: доработать или списать по правилу суперсессии |
| singulyar | #252 | 5 | CONFLICTS_NEEDS_REBASE | 0 | feat/communicator-device-stand | feat(sucp): Gate 2 — identity (конформанс py/mjs) + починка LINK | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| singulyar | #259 | 5 | DRAFT_WIP | 0 | rumu | feat: новая дверь ·64 РУМУ — мир открытий внутри SINGULYAR | владелец: доработать или списать по правилу суперсессии |
| singulyar | #260 | 4 | DRAFT_WIP | 0 | feat/s64-rumu-world-of-discovery | feat: сердце РУМУ — созвездие GENESIS (интерактивная карта откры | владелец: доработать или списать по правилу суперсессии |
| singulyar | #265 | 4 | READY_FOR_REVIEW | 0 | main | Add GENESIS as homepage door 64 | human review — финальное слово за Хозяином |
| singulyar | #266 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Add GENESIS as door 777 on SINGULYAR homepage | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| singulyar | #269 | 4 | CHECKS_FAILING | 1 | main | chore(deps): Bump the github-actions group across 1 directory wi | чинить в нижнем ответственном PR стека, не в верхнем |
| singulyar | #271 | 2 | CHECKS_FAILING | 1 | rumu | fix(genesis): reject Windows drive-qualified manifest paths | чинить в нижнем ответственном PR стека, не в верхнем |
| singulyar-a0-audit | #11 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | build(deps): bump github/codeql-action/upload-sarif from 4.39.3  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| singulyar-a0-audit | #13 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| singulyar-a0-audit | #14 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| singulyar-a0-audit | #17 | 7 | CONFLICTS_NEEDS_REBASE | 0 | main | build(deps): bump github/codeql-action/autobuild from 4.39.3 to  | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| singulyar-a0-audit | #18 | 7 | CONFLICTS_NEEDS_REBASE | 0 | main | build(deps): bump github/codeql-action/init from 4.39.3 to 4.39. | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| singulyar-llm | #22 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| singulyar-llm | #25 | 5 | DRAFT_WIP | 0 | main | test: account organism acceptance pilot | владелец: доработать или списать по правилу суперсессии |
| task-graph-propagator | #7 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| task-graph-propagator | #8 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| uace | #12 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump actions/upload-artifact from 4.6.2 to 7.0.2 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| uace | #14 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| uace | #16 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/upload-sarif from 4.38.3 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| uace | #17 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/analyze from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| uace | #18 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/autobuild from 4.39.5 to 4.39.6 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| uace | #20 | 4 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump the github-actions group with 6 updates | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| uace-pml | #9 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| uace-polymat | #10 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| uace-polymat | #11 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| voice-atlas-llm | #22 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | Update pyyaml requirement from >=6.0.3 to >=6.0.4 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| voice-atlas-llm | #23 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/autobuild from 4.39.3 to 4.39.5 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| voice-atlas-llm | #24 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump github/codeql-action/upload-sarif from 4.38.3 to 4.39.5 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| voice-atlas-llm | #26 | 16 | CONFLICTS_NEEDS_REBASE | 0 | main | Bump ossf/scorecard-action from 2.5.0 to 2.6.0 | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| voice-atlas-llm | #29 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| voice-atlas-llm | #32 | 3 | CONFLICTS_NEEDS_REBASE | 0 | main | chore(deps): bump the github-actions group across 1 directory wi | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| web-evolution-1991-2026 | #7 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| web-evolution-1991-2026 | #8 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| windows-chronicle | #10 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| windows-chronicle | #11 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |
| yazyk-skvoz-epohi | #4 | 13 | CONFLICTS_NEEDS_REBASE ⚑ | 0 | main | Внедрить закон завершённого результата | SUPERSEDED_CANDIDATE: закрыть после переноса поведения + human-одобрения (правило 7) |
| yazyk-skvoz-epohi | #5 | 13 | CONFLICTS_NEEDS_REBASE | 0 | main | Внедрить закон завершённого результата | rebase на свежий main при human-приоритизации; иначе списать как превосходсёдный тик |

## 5. Концентрация открытых issues (топ-10)

| Репо | Открытых issues+PR | Режим наведения порядка |
|---|---|---|
| genesis-v05 | 132 | Operating Board #178 + WP01/INT (ПРОРАБ активен); не масс-клоузить |
| singulyar | 74 | SUCP-стек #243→#251 — работать снизу стека (AGENT 5 старого спека) |
| polymath-multiagent | 16 | классифицировать по меткам, назначить владельца |
| .github | 14 | контур аккаунта — старые тики списать по правилу 7 |
| repo-doctrine | 14 | живой трекер недоделок — вести там же |
| polymath-os | 12 | классифицировать по меткам, назначить владельца |
| polimat-hub | 11 | сверочный хаб — тики списать по правилу 7 |
| cell-swarm | 10 | клеточные тики — списать по правилу 7 |
| door-zero | 8 | классифицировать по меткам, назначить владельца |
| hologram | 8 | классифицировать по меткам, назначить владельца |

## 6. Рекомендуемые следующие срезы (для Хозяина и следующих агентов)

1. **Гора конфликтных state-PR (347 dirty, из них ⚑-дублетов ~29).** Это следы автомат-тиков (pentad, РЁВО-АВТОМАТ, law-pulse, пломбы), превзойдённые новыми прогонами. Предлагаю одну партию: Хозяин одобряет списание ⚑-списка → агенты закрывают с комментом-доказательством (новейший замена в main). Не масс-клоуз без одобрения.
2. **29 READY_FOR_REVIEW** — приоритет ревью Хозяином, начиная с флагманов (genesis-v05, singulyar).
3. **42 CHECKS_FAILING** — чинить в нижнем ответственном PR стека (урок М-02).
4. **18 NEEDS_UPDATE** — механический update branch, можно батчем после одобрения.
5. **136 DRAFT_WIP** — владельцы: доработать или списать; старше 60 дней — кандидат на списание.
6. Глубокий слой hygiene (CODEOWNERS-содержимое, Dependabot, pinned actions, concurrency) — следующий срез AGENT 3/2 малыми PR ≤5–8 репо.

## 7. Доказательства метода

- Снимок: 2026-12-20, 91 репо × (root listing + workflows + pulls) + 464 × pulls detail + 71 × check-runs.
- Классификация по `mergeable_state` detail-эндпоинта (list-эндпоинт отдаёт null — зафиксировано как урок сбора).
- CI-счёт только для clean/unstable (blocked/dirty не требуют); pending ≠ pass учтён.
- Нулевые мутации: только GET-запросы. Отчёт — единственный артефакт.

## 8. Глубокий hygiene-срез · CODEOWNERS / Dependabot / полная перепись `uses:` (read-only)

### 8.1 CODEOWNERS / Dependabot / Renovate

| Проверка | Результат |
|---|---|
| Dependabot (.github/dependabot.yml|yaml) | **91/91** настроен |
| Renovate | 0/91 — осознанно единый стандарт Dependabot |
| CODEOWNERS (3 канонических места) | **91/91** присутствует, владельцы заполнены (0 пустых, 0 отсутствующих) |

### 8.2 Полная перепись `uses:` — все воркфлоу всех 91 репо (не сэмпл)

| Метрика | Значение |
|---|---|
| Всего `uses:` | 290 |
| Pinned на immutable SHA (40 hex) | 57 (19,7%) |
| Плавающих ссылок | 233, из них: |
| — first-party reusable workflows (`rtynbirf/khozyain/witness@main` ×75, `rtynbirf/assembly-protocol/{ledger-guard,protocol}@main` ×86, `pasichnik@main` ×1) | **165 — архитектурное решение флота, НЕ дефект** |
| — локальные actions (`./.github/actions/…`) | 3 — пиннинг неприменим |
| — **third-party actions — истинный остаток** | **68 в 43 репо** |

Урок самокоррекции: первый срез по сэмплу (до 3 воркфлоу/репо) дал оценку «98% pinned» — полная перепись вскрыла реальную картину. Все следующие срезы — только полными переписями (канон «no unverified counts»).

Распределение third-party плавающих: checkout@v4 ×29, checkout@v7 ×25, setup-python@v7 ×7, upload-artifact@v4 ×3, setup-python@v5 ×2, upload-artifact@v7 ×1, download-artifact@v8 ×1.

### 8.3 Доставка исправления (AGENT 3, смена 2026-12-20)

Все 68 third-party ссылок запинены на immutable SHA (резолв тег→commit через Git Data API). **43 PR** открыты (по одному на репо, ветка `fix/ci-pin-actions-2026-12-20`); first-party `@main` не тронуты.

CI-сводка на точных HEAD: **43/43 PR зелёные** — 148 check-runs (CodeQL, zizmor, smoke, protocol/verify и профильные гейты каждого репо), 0 pending, 0 failing.

| Репо | PR | Репо | PR | Репо | PR |
|---|---|---|---|---|---|
| POLYMATH-ATLAS-GESTALT-CANON | #9 | assembly-protocol | #7 | cell65-host | #28 |
| code | #17 | dogovor | #5 | domovoy-ritual | #7 |
| ekonomika | #20 | fond-host | #17 | free-man | #21 |
| github-runbook | #27 | global-practice-atlas | #5 | global-video-platforms-registry | #19 |
| index | #27 | karta | #46 | kb | #17 |
| khozyain | #17 | lean-canon | #21 | lex-domus | #9 |
| linguistic-code | #6 | meta | #9 | meta-layer-kit | #6 |
| mirror-vault | #9 | os-forge | #12 | phoenix-engine | #5 |
| polimat-hub | #153 | polymath-atlas | #16 | polymath-atlas-v107 | #13 |
| polymath-core | #19 | polymath-multiagent | #85 | polymath-stckg-core | #19 |
| polymath-tools-atlas | #13 | red-thread-debt-audit | #11 | release-vault | #21 |
| rent-mechanism-q43 | #10 | rtynbirf | #29 | rtynbirf.github.io | #30 |
| rumu | #7 | ruvson-rse2 | #18 | singulyar-llm | #27 |
| svobodny-dom | #8 | uace-polymat | #16 | web-evolution-1991-2026 | #11 |
| yazyk-skvoz-epohi | #8 |

Рекомендация AGENT 3 на следующий срез: зафиксировать в доктрине сознательное решение по first-party `@main` (центральная эволюция witness/protocol) и выполнить per-workflow permissions-харденинг пуш-пломб.
