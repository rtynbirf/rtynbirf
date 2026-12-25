# Общий реестр инициатив аккаунта rtynbirf

**Назначение:** единая точка обнаружения работы между репозиториями. Каждый агент читает этот файл до начала своей задачи и проверяет, есть ли активная инициатива для его орбиты.

## Правила реестра

- Одна инициатива — одна каноническая точка входа; не копировать полные ТЗ во все репозитории.
- Здесь хранить краткий мандат, статус, орбиты, ссылки, зависимости и следующий шаг.
- В каждом затронутом репозитории локальный AGENTS.md указывает на этот реестр и на релевантную часть инициативы.
- Координатор инициативы поддерживает ссылки, статусы и handoff; каждый участник записывает свой результат и доказательства.
- Ни одна запись не расширяет орбиту агента и не разрешает менять чужой репозиторий.
- Статусы: PROPOSED / ACTIVE / BLOCKED / REVIEW / ACCEPTED / PAUSED / UNKNOWN.
- Доказательства: OBSERVED / INFERRED / PROPOSED / UNKNOWN. Состояние CI всегда привязывается к точному SHA.

## Активные инициативы

### INIT-S-001 — Пространственная архитектура СИНГУЛЯР v2

- **Статус:** ACTIVE — документационная волна v2 слита (singulyar#124 MERGED merge `a700019c89`, 2026-12-07); false-green дефект оракула устранён (singulyar#253 MERGED squash `4ab8d8a336`, 2026-12-15); пин синхронизирован и оракул зелёный на актуальном HEAD (OBSERVED 2026-12-15, см. ниже); штатный догон зависимостей исполнен (2026-12-15): 5 high-алертов dependabot (ws, GHSA-37g9-w4hg-h9qr) закрыты — singulyar#254 MERGED squash `43a8b62ec1`, DEP#1/#2/#3/#6/#7 state=fixed (fixed_at 17:01Z, contents/depgraph OBSERVED), открытых dep-алертов 0.
- **Пилотная партия приёмки §7 исполнена (2026-12-15):** singulyar#255 MERGED squash `cf8bc35b5e68` — карточки аудита §4: хаб `index.html` ·00 (KEEP, входящих ≥6), `СИНГУЛЯР_31_ЛАДОМ.html` ·31 (KEEP; риски: CSP connect-src третьих сторон — runtime UNKNOWN, вес 3,3 МБ), вне-реестровый `ДОКУМЕНТЫ/ЕДИНОЕ_ОКНО/EMERGENT/prototype/index.html` (KEEP, 0 входящих в дереве — трассировка вне дерева следующей партией). Живая сверка счётчиков на HEAD `d5b1d50d`: HTML 102 (+3 к снимку ТЗ: LINK-0.7.1 embed, ЛАДОМ-такт v11.82, ·32 СЦЕНА), реестр 53, маршруты 52/52 существуют, внешний ·56 учтён, вне-реестровых 50, удалённых 0. Вердикт §7: пункт «53 reconciled» ВЫПОЛНЕН; «99/99 карточек» и «47 вне-реестровых» НЕ ВЫПОЛНЕНЫ (счётчики ТЗ устарели: 102/50); трассировка/карта/ADR не начаты → инициатива остаётся ACTIVE. RUNTIME-приёмка (Chromium/SR/физическое устройство) — честный UNKNOWN, за владельцем (ТЗ-23). CI head `01fb2b0a670d`: 15/15 completed, oracle success (M-11 OBSERVED). Пин генома сведён штатно: genome-drift mode=fix run `49599725630` success — пин `cf8bc35b5e68` == живой HEAD rumu (OBSERVED).
- **Цель:** исследовать реальную пространственную архитектуру СИНГУЛЯР и аккаунтные зависимости; затем предложить рекомпозицию и провести реализацию малыми обратимыми волнами.
- **Канонический пакет:** [README и документы v2](https://github.com/rtynbirf/singulyar/tree/docs/spatial-project-v2/docs/%D0%9F%D0%A0%D0%9E%D0%A1%D0%A2%D0%A0%D0%90%D0%9D%D0%A1%D0%A2%D0%92%D0%95%D0%9D%D0%9D%D0%AB%D0%99_%D0%9F%D0%A0%D0%9E%D0%95%D0%9A%D0%A2_v2).
- **PR:** [rtynbirf/singulyar#124](https://github.com/rtynbirf/singulyar/pull/124).
- **Основная орбита:** `rtynbirf/singulyar`.
- **Связанные орбиты:** `rtynbirf` (аккаунтный мандат), `cell-swarm` (геном и пины), `repo-doctrine` (правила), `H-PE11-PHOENIX` (журнал); остальные репозитории подключаются только после доказательства фактической зависимости и чтения их AGENTS.md.
- **Срез инвентаризации:** 91 репозиторий аккаунта; 26 клеток в genome v0.2.23; 53 записи реестра СИНГУЛЯР; 99 HTML/HTM-файлов в ветке rumu. Это инвентаризация, не завершённый аудит.
- **Уже сделано:** проектное ТЗ, дорожная карта, реестр страниц, карта организма, handoff; PR #121 по предыдущей композиционной волне слит.
- **Oracle-сверка на PR #124 (OBSERVED 2026-12-07):** штатный rerun отменённого прогона «Оракулы дома зелёные (sovereign check)» id `47703461724` на head `a206636825` завершился **FAILURE** на шаге «Сверка пина тела» (живой пин из ядра `cell-swarm/swarm.json`). Пин в swarm.json приведён штатно (`genome-drift mode=fix`, run `47705560195` success, пин `98126a3c…`); красный на head #124 означает дрейф такта между тактом генома и проверкой PR. **Разрешено (OBSERVED 2026-12-15):** #124 слит штатно 2026-12-07 (`a700019c89`). Ложнозелёный класс устранён переносом зерна закрытого [singulyar#123](https://github.com/rtynbirf/singulyar/pull/123) в [singulyar#253](https://github.com/rtynbirf/singulyar/pull/253) от правильной базы `rumu` (squash `4ab8d8a336`): отменённый прогон оракула больше не публикует зелёный статус; PR-прогоны изолированы от push-оракула; zizmor code-injection (template expansion) устранён — `job.status` через `env`. #123 закрыт как superseded-перенос с разбором шва main/rumu (без force-push).
- **Открытые оговорки:** Oracle PR #121 был CANCELLED на проверенном HEAD; ручная PWA/accessibility-приёмка не подтверждена; полный аудит страниц не выполнен. Дополнительно подтверждён дрейф pin: `cell-swarm/swarm.json` singulyar=`ea4126fe…`, live `singulyar/rumu`=`a844276f…`; заведён [cell-swarm#32](https://github.com/rtynbirf/cell-swarm/issues/32). Исправлять только штатным `genome-drift` workflow (`mode=fix`), не ручной подменой SHA. **Состояние пина (OBSERVED 2026-12-15):** genome-drift `mode=fix` run `49578007195` success — пин клетки singulyar `d5b1d50d…` == живой HEAD `rumu` (contents API); перепроверка оракула dispatch run `49578311920` success, статус коммита «пин тела rumu сверен» = success.
- **Следующий шаг:** пилот §7 исполнен (2026-12-15, #255 слит; методика сверена). Далее — следующая партия по доказанным зависимостям (ДОРОЖНАЯ_КАРТА приоритет 4): трассировка 50 вне-реестровых объектов (начать с семьи ЕДИНОЕ ОКНО и трек-прототипов), поиск фактических потребителей CSP-источников ЛАДОМ (huggingface / translate.googleapis — runtime UNKNOWN), актуализация счётчиков ТЗ (102/50) при следующем срезе; RUNTIME-приёмка остаётся за владельцем.
- **Критерий закрытия:** см. раздел «Приёмка» в ТЗ v2; инициатива остаётся ACTIVE до фактической реализации и проверки, а не до слияния документации.

## Как агент определяет свою задачу

1. Сверить свой репозиторий с «Основной» и «Связанные» орбитами активных инициатив.
2. Если совпадает — открыть канонический пакет, найти ближайший незакрытый шаг для этой орбиты и проверить его зависимости.
3. Если не совпадает — не вмешиваться; сообщить UNKNOWN/NO DIRECT TASK, если инициатива обнаружила возможную связь, требующую подтверждения.
4. Не считать простое упоминание репозитория доказательством зависимости.
5. После работы обновить статус инициативы только при наличии доказательств и записать операцию в журнал.


### INIT-ORG-001 — Сквозная навигация и карта ответственности аккаунта

- **Статус:** ACCEPTED — приёмка исполнена 2026-12-15 (воля владельца делегирована агенту прямым словом сессии). Свежая верификация contents API: указатель INITIATIVES.md в корневых AGENTS.md **91/91** тел флота (волна ×84 с блоком «ПЕРЕД НАЧАЛОМ РАБОТЫ» + 7 пилотных с индивидуальными секциями указателя; не 84 — именно 91). Blob-SHA каждого тела записан в реестр приёмки (метод перепроверки: идемпотентный sweep GET /repos/rtynbirf/{repo}/contents/AGENTS.md?ref=HEAD, декод base64, поиск маркеров «INITIATIVES.md» / «ПЕРЕД-НАЧАЛОМ-РАБОТЫ:BEGIN» / «ПОДЧИНЕНИЕ-КАНОНУ-АККАУНТА»). Критерии закрытия §ниже выполнены: указатель 91/91; карта орбит — SSOT (роль-матрица polimat-hub + index/projects.json); каждое направление имеет следующий шаг в реестре.
- **Цель:** сделать так, чтобы агент в любом репозитории мог обнаружить общие инициативы, определить наличие/отсутствие прямой задачи и передать работу следующему агенту без потери контекста.
- **Карта:** [матрица ролей 91 репозитория](https://github.com/rtynbirf/polimat-hub/blob/main/REPOSITORY-ROLE-MATRIX-2026-12-05.md) и [машиночитаемый реестр](https://github.com/rtynbirf/index/blob/main/projects.json). Это существующие SSOT; новые параллельные карты не создавать.
- **Наблюдение:** на 2026-12-07 перечислены 91 репозиторий; запрос корневого `AGENTS.md` успешно вернул содержимое во всех 91 случаях. Это подтверждает наличие локальных правил на момент обхода, но не подтверждает, что все инструкции полностью изучены или что все репозитории имеют прямую зависимость от INIT-S-001.
- **Правило:** локальный `AGENTS.md`, локальный backlog и контракты ролей остаются обязательными. Общий реестр — слой обнаружения, не замена локальных правил и не разрешение на изменение репозитория.
- **Пилотные PR (финальные статусы, OBSERVED 2026-12-07):** [rtynbirf#17](https://github.com/rtynbirf/rtynbirf/pull/17) — этот PR, сливается последним с финальным реестром; [cell-swarm#31](https://github.com/rtynbirf/cell-swarm/pull/31) — **MERGED merge `df5a5c4750`** (пентад-шов решён каноническим резолвером: ledger 27 записей union-dedup по `h`, state — с main); [repo-doctrine#72](https://github.com/rtynbirf/repo-doctrine/pull/72) — **MERGED squash `ebeeec1892`**; [.github#30](https://github.com/rtynbirf/.github/pull/30) — **MERGED squash `7997f9077f`** (PR-прогоны на head отсутствовали — approvals сброшены; CI после слияния прогонов не зафиксировал: честный UNKNOWN, не клеймить зелёным); [polimat-hub#113](https://github.com/rtynbirf/polimat-hub/pull/113) — **MERGED merge `a0b5a6f261`** (CI 4/4 зелёный, наблюдено); [H-PE11-PHOENIX#14](https://github.com/rtynbirf/H-PE11-PHOENIX/pull/14) — **MERGED squash `b8d0f94f31`**; [singulyar#124](https://github.com/rtynbirf/singulyar/pull/124) — **MERGED merge `a700019c89`** (2026-12-07); oracle-следствие доведено до конца через singulyar#253 (см. INIT-S-001). Итого пилот: **7/7 слито** (на 2026-12-15).
- **Следующий шаг:** исполнено (2026-12-15): разбор #124/#123 завершён переносом зерна в #253 (слит); волна ×84 выполнена; приёмка принята (91/91 указателей, blob-SHA в реестре приёмки, срез 14 пакета непрерывности). Остаточная поддержка (постоянная): каждое НОВОЕ тело аккаунта при создании получает блок «ПЕРЕД НАЧАЛОМ РАБОТЫ» по §4-протоколу (идемпотентный маркер `ПЕРЕД-НАЧАЛОМ-РАБОТЫ:BEGIN`); повторный sweep — при каждой приёмке новой волны.
- **Критерий закрытия:** каждый активный репозиторий имеет проверенный указатель; карта орбит подтверждена содержимым проекта и ответственными контрактами; у каждого активного направления есть конкретный следующий шаг либо честная метка UNKNOWN/NO DIRECT TASK.

### INIT-GEN-001 — GENESIS: единый контур производства образовательной анимации

- **Статус:** ACTIVE — прямая производственная орбита восстановлена 2026-12-20; исполнительный слой v0.6 расширен до intent-driven durable runtime; PR #242 MERGED 2026-12-21 (merge `2e929a9461debf585ece0b73f21826cf81145c21`); его CI на head `b5e55bce117768daab60f09021f7b549c8381c9c` — оба workflow SUCCESS (runs `50676620444`, `50676623992`). Текущий main HEAD `704d99883aa5b268333e055cbeca2eb4474a707b`; pipeline v1.9, production PAUSE ACTIVE. Инженерное продолжение — PR #287, exact head и CI указаны в журнале ниже.
- **Цель:** довести существующий GENESIS от исследовательской/творческой подготовки до реальных, проверенных и выпущенных образовательных видео. Не строить параллельный движок, реестр или отдельный производственный процесс.
- **Операционный мандат:** Полимат (ChatGPT) действует как производственный руководитель / INT / прораб: самостоятельно выбирает следующий технический шаг, организует исполнение, вносит изменения в код и производственные артефакты, интегрирует, проверяет, устраняет дефекты и фиксирует доказательства. Техническую работу, аудит и координацию не перекладывать на PID1. Явные человеческие sign-off, права правообладателя и публикация с канала владельца остаются отдельными человеческими воротами; их нельзя имитировать или заменять CI.
- **Основная орбита:** `rtynbirf/genesis-v05`.
- **Связанные орбиты (ограниченная функция):** `rtynbirf/rtynbirf` — аккаунтный мандат и этот реестр; `rtynbirf/index` — машиночитаемый SSOT и актуальный ref; `rtynbirf/polimat-hub` — handoff/координация; `rtynbirf/H-PE11-PHOENIX` — append-only журнал выполненных переходов. Эти связи не разрешают побочные проекты в перечисленных телах.
- **Канонический производственный контур:** `GENESIS/production/apo-chemu/` в `genesis-v05`: `PRODUCTION_TZ_ADDENDUM_v1_1.md`, `PRODUCTION_GATES_G0_G7.md`, `PRODUCTION_PIPELINE.json`, `ROADMAP_v1.1.md`, `validate_pipeline.py`, `scripts/real_video_engine.py`. Машинный pipeline — источник текущих статусов ворот; текстовые снимки дорожной карты сверяются с ним, а не подменяют его.
- **Продуктовая линия:** «А ПОЧЕМУ?». По pipeline v1.9 на HEAD main `7f4027afd61e38ba98705ccd4b00dd9592540481`: EP001 и EP002 имеют G0–G7 PASS и зарегистрированы как выпущенные; EP003 имеет G0–G3 PASS, G4–G7 NOT_STARTED; EP004 — DRAFT, все G0–G7 NOT_STARTED. Это не заявление о публикации на YouTube.
- **Ближайший производственный шаг:** EP003 G4 остаётся ближайшим продуктовым воротом: фактические диалоги/голоса, SFX, стемы и premix; science review текста песни; QC и предусмотренный ТЗ внешний sign-off. Затем G5→G6→G7. Параллельный инженерный шаг для механизма: review/merge PR #242 по штатным правилам, затем интеграция реальных media capability adapters, binary artifact storage и независимого media QA. Не считать текущие reference workers готовыми media providers.
- **Правила исполнения:** сохранять разделение готовности математического ядра и готовности видео; G0–G7 PASS только по существующим evidence; `signoff=null` означает, что человеческая приёмка отсутствует; `engine_v0_2.py` не менять; append-only журналы не переписывать; stdlib-only для ядра; не открывать новые WP/пакеты вне очереди основного продукта и не возобновлять параллельные движки.
- **Критерий результата:** каждый следующий выпуск проходит полный G0–G7, содержит реальный видео- и аудиомастер, производные, субтитры, QC, контрольные суммы и release record; техническая проверка, независимый review и обязательные человеческие sign-off учитываются раздельно.
- **Доказательства исходного среза:** [GENESIS README](https://github.com/rtynbirf/genesis-v05/blob/main/README.md) · [PRODUCTION_PIPELINE.json](https://github.com/rtynbirf/genesis-v05/blob/main/GENESIS/production/apo-chemu/PRODUCTION_PIPELINE.json) · [production TZ](https://github.com/rtynbirf/genesis-v05/blob/main/GENESIS/production/apo-chemu/PRODUCTION_TZ_ADDENDUM_v1_1.md) · [ROADMAP](https://github.com/rtynbirf/genesis-v05/blob/main/GENESIS/production/apo-chemu/ROADMAP_v1.1.md).


---

## Журнал выполнения INIT-GEN-001 · append-only

### 2026-12-24 · fail-closed production dispatch recovery

- **Область:** только механизм исполнения и блокировки; производственный контент «А ПОЧЕМУ?» не изменялся.
- **Результат:** открыт [genesis-v05#286](https://github.com/rtynbirf/genesis-v05/pull/286), ветка `polymath/fail-closed-production-dispatch-recovery`, HEAD `790ba6c9344863c815e5808ba35add5a530a8ad3` на момент записи.
- **Реализация:** точный fingerprint плана в журнале; RUNNING после рестарта → UNKNOWN; таймаут → UNKNOWN; FAILED/BLOCKED/UNKNOWN не повторяются автоматически; POSIX-блокировка сериализует контроллеры; fsync состояния; запрет повторного использования журнала для изменённого плана; строгая проверка operational_freeze.
- **Проверки:** добавлено 18 регрессионных тестов; PR CI запущен, все пять workflow на момент записи находятся в QUEUED (run IDs: 51663158228, 51663158255, 51663158325, 51663158217, 51663158273). PASS не заявляется до завершения.
- **Ограничения:** PR открыт, не слит и не принят; production PAUSE РШ-027 остаётся ACTIVE; G0–G7, release authorization и episode artifacts не менялись; реальное производство не запускалось.
- **Следующий шаг:** получить результаты exact-HEAD CI, исправить обнаруженные дефекты, затем независимое review. Не сливать без всех обязательных проверок.

### 2026-12-24 · DAG recovery: artifact-integrity reconciliation

- **Область:** основная орбита `rtynbirf/genesis-v05`; только механизм исполнения. Производственная пауза РШ-027 сохранена.
- **Результат:** открыт [genesis-v05#287](https://github.com/rtynbirf/genesis-v05/pull/287), ветка `agent/production-dag-recovery-verified-v01`, точный HEAD `c162e581cc2035a39680d43c520d1647503fdad0`. PR #286 закрыт как superseded из-за неподходящего префикса ветки; реализация перенесена без потери и дополнена. PR #246 ранее помечен владельцем do-not-merge.
- **Исправленный дефект:** раньше узел со статусом SUCCEEDED пропускался при resume без повторной проверки его выходных файлов. Теперь сверяются список объявленных outputs, path confinement, размер и SHA-256. Удалённый/изменённый/некорректный артефакт переводит узел в UNKNOWN; зависимые задачи не используют устаревший результат.
- **Изменённые файлы:** `GENESIS/production/apo-chemu/production_orchestrator.py`, `tests/test_production_orchestrator.py`, `PRODUCTION_ORCHESTRATOR.md`, `DECISIONS_LOG.md`; добавлен workflow `.github/workflows/production-orchestrator.yml`.
- **Тесты:** 20 test methods; добавлены проверки изменения и удаления ранее подтверждённых outputs.
- **CI exact HEAD:** agent PR gate run `51663401906`; production validation `51663401916`; recovery tests `51663401997`; AAPS source drift `51663401934`; AAPS read-only integration `51663401911`. На момент записи все QUEUED; PASS не заявляется.
- **Границы:** production execution не запускалось; G0–G7, human sign-off, release authorization, episode assets и project freeze не менялись.
- **Следующий шаг:** проверить все пять workflow на точном HEAD; устранить ошибки; получить независимый review; не сливать до штатного прохождения обязательных гейтов.

### 2026-12-24 · exact-head follow-up (PR #287)

- **Обновлённый HEAD:** `4087fcad45ce75ea7567af1638ab7e404f78bd44`; PR #287 переведён в Ready for review, mergeable=true, не слит.
- **Дополнительное усиление:** каскадная инвалидация уже успешных downstream-узлов, если upstream артефакт изменён; stdout/stderr workers направлены в DEVNULL, чтобы секреты не попадали в журнал запуска.
- **Тесты:** 22 test methods, включая downstream cascade и non-persistence worker output.
- **CI на этом HEAD:** agent gate `51663651845`; production validation `51663651852`; recovery tests `51663651899`; source drift `51663651884`; AAPS read-only integration `51663651880`. Все QUEUED на момент повторного чтения; PASS не заявляется.
- **Границы без изменений:** production pause ACTIVE; episode assets, G0–G7, sign-off и release authorization не изменялись.

### 2026-12-24 · correction of canonical snapshot

- **PR #242:** verified through live PR API as MERGED at `2026-12-21T07:56:45Z`, merge commit `2e929a9461debf585ece0b73f21826cf81145c21`; the previous registry status saying OPEN was stale.
- **Current main:** `rtynbirf/genesis-v05` HEAD `704d99883aa5b268333e055cbeca2eb4474a707b` (verified by fetching `main` commit); `PRODUCTION_PIPELINE.json` v1.9 was read from current main. `project_status=PAUSED`, `operational_freeze.status=ACTIVE`, gate coverage 20/32 (62.5%); EP001/EP002 historical G0–G7 PASS, EP003 G0–G3 PASS and G4–G7 NOT_STARTED, EP004 G0–G7 NOT_STARTED. These historical PASS records do not lift the freeze.
- **Current engineering follow-up:** PR #287 on branch `agent/production-dag-recovery-verified-v01`; current exact head `4087fcad45ce75ea7567af1638ab7e404f78bd44`, 22 regression test methods. Five CI workflows are QUEUED at the time of this check: `51663651845`, `51663651852`, `51663651899`, `51663651884`, `51663651880`.
- No production execution, episode edits, sign-off or release authorization changes were made.


### 2026-12-24 · canonical snapshot reconciliation

- PR #242 was verified MERGED on 2026-12-21; merge commit `2e929a9461debf585ece0b73f21826cf81145c21`. The previous registry entry saying it remained open was stale.
- Current `genesis-v05/main` HEAD is `704d99883aa5b268333e055cbeca2eb4474a707b`. Pipeline v1.9 was read from that current main: `project_status=PAUSED`, `operational_freeze.status=ACTIVE`, 20/32 gates PASS (62.5%); EP001/002 historical G0–G7 PASS, EP003 G0–G3 PASS and G4–G7 NOT_STARTED, EP004 all NOT_STARTED.
- The pause remains binding; historical PASS records do not authorize production.


### 2026-12-25 · unified GENESIS runtime spine — exact-HEAD CI complete

- Canonical production repo main at verification: `252373989ae9cdf4ca69592f14e48d91176ba9b5`. The current `PRODUCTION_PIPELINE.json` remains `project_status=PAUSED`; operational freeze is `ACTIVE`. Its explicit resume conditions and prohibited production activities remain binding.
- Consolidated R0 derivation revision / claim-generation fencing, Intent Envelope v1, adaptive one-call replanning, measured real-video VERIFY, independent witness checks, and distributed replacement recovery into PR #291: https://github.com/rtynbirf/genesis-v05/pull/291.
- PR #291 branch `agent/genesis-r0-intent-spine-v11`, exact HEAD `3f6d5ce50452db1a4213dcf5bb56132de29a61ff`; ready for review, mergeable, not merged. Independent review is still absent; do not mark accepted or merge until it is recorded.
- Exact-HEAD `genesis-v05-watch` run `51736262116`: SUCCESS. Exact-HEAD `agent-pr-gate` and `selftest` run `51736269781`: SUCCESS.
- Distributed suite: 27 test methods; Store Schema v3 includes append-only/idempotent v2→v3 migration for `tasks.spawned_by`. Integration covers transport crash recovery, eight-process deduplication, bounded adaptive replacement, inherited acceptance rules, external seed resolution, derivation lineage, claim fencing, real ffmpeg and independent VERIFY.
- PR #289 and PR #290 are closed as superseded; their changes are carried into PR #291. Their branches remain preserved. No parallel runtime implementation is to be merged.
- No production episode assets, creative content, G0–G7, human approvals, release authorization, or production execution were changed. The production pause remains ACTIVE.
- Next: obtain independent review, resolve review findings, then integrate only through the single PR #291. Subsequent provider/storage/QA work must remain engineering-only while the production freeze is active.
