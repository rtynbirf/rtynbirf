# Карта орбит репозиториев аккаунта rtynbirf

**Срез:** 2026-12-07  
**Источник состава:** GitHub repository listing владельца `rtynbirf`, 91 запись.  
**Проверка локальных правил:** запрос `AGENTS.md` завершился успешно для всех 91 репозитория.  
**Статус карты:** первичная навигационная карта, не утверждённая RACI-матрица. Роли ниже — кандидаты, если явно не указано иное.

## Как читать карту

- **OBSERVED:** факт, полученный при обходе GitHub или из содержимого `AGENTS.md`.
- **PROPOSED:** предварительная функциональная орбита по назначению/названию проекта; требует подтверждения README, кода, контрактов и зависимостей.
- **UNKNOWN:** роль, прямой вклад в Semantic Core и следующий шаг пока не установлены. Это не означает, что репозиторий не нужен.
- **ARCHIVED:** архивный репозиторий; не изменять без отдельного основания.
- Наличие репозитория в аккаунте не означает, что он должен выполнять каждую инициативу.
- INIT-S-001 (пространственная архитектура СИНГУЛЯР v2) имеет прямую орбиту только там, где это доказано в её записи. Остальные репозитории не подключаются по одному лишь факту принадлежности аккаунту.
- Локальные `AGENTS.md`, контракты ролей, задачи и ограничения всегда читаются раньше любых общих указателей. Реестр не отменяет локальные правила.

## Подтверждённые точки входа и предварительные орбиты

| Репозиторий | Орбита / роль | Статус и основание |
|---|---|---|
| `rtynbirf/cell65-host` | Среда клетки / hosting | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/singulyar` | Человеческая среда Semantic Core / пространственный интерфейс | PROPOSED: соответствует мандату S; INIT-S-001 — основная орбита |
| `rtynbirf/singulyar-llm` | Локальная модель и обучение/инструкционный слой | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/polymath-os` | Среда/инфраструктура Полимата | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/H-PE11-PHOENIX` | Append-only журнал работы / handoff | PROPOSED: используется как журнал в текущей инициативе; проверить формат и назначение по локальному контракту |
| `rtynbirf/rtynbirf.github.io` | UNKNOWN | UNKNOWN: роль и прямой вклад не подтверждены этим обходом |
| `rtynbirf/global-video-platforms-registry` | Проверяемый реестр платформ и evidence | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/voice-atlas-llm` | Голосовой атлас / модельный контур | PROPOSED: по названию; интеграцию и данные проверить |
| `rtynbirf/ruvson-lyrics` | Текстовый корпус RUVSON | PROPOSED: по названию; проверить provenance и лицензирование |
| `rtynbirf/ruvson-rse2` | Голосовой/музыкальный производственный процесс | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/karaoke-dream` | Голосовой/песенный пользовательский контур | PROPOSED: по названию; интеграцию проверить |
| `rtynbirf/os-forge` | Сборка ОС и системная автоматизация | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/nous` | Агентная среда с тикетами и контрактами | OBSERVED: локальный AGENTS.md требует тикет и контракт роли |
| `rtynbirf/windows-chronicle` | История и исследование Windows | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/repo-doctrine` | Доктрина репозиториев и агентской гигиены | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/github-runbook` | Операционные процедуры GitHub | OBSERVED: локальный AGENTS.md описывает runbook |
| `rtynbirf/commons` | Общие спецификации и органы | OBSERVED: локальный AGENTS.md задаёт порядок чтения |
| `rtynbirf/domovoy-tweaker` | Настройка Домового | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/polymath-atlas-v107` | Evidence-audit / Lean-прототип | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/neutral-browser` | Браузерная среда | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/uace-pml` | Извлечение данных чатов / evidence-first | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/task-graph-propagator` | Граф задач и планирование | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/rent-mechanism-q43` | Механизм Q43 и его проверка | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/red-thread-debt-audit` | Исследовательский аудит данных/моделей | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/cell-swarm` | Геном, состав и связи клеток | PROPOSED: название и ссылки в локальных правилах; точные потребители проверять по genome |
| `rtynbirf/polimat-task174` | Проверка канона по строкам и пломбам | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/polymath-tools-atlas` | Каталог инструментов | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/.github` | Платформенные инструкции и гигиена GitHub | OBSERVED: локальный AGENTS.md прямо называет платформенные правила |
| `rtynbirf/agryp` | UNKNOWN | UNKNOWN: назначение не подтверждено этим обходом |
| `rtynbirf/runtime-protocol` | Runtime-протокол | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/web-evolution-1991-2026` | Историческая веб-экспозиция | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/language-through-the-ages` | Лингвистическая экспозиция / исследовательский корпус | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/universal-agent` | Универсальный агент | ARCHIVED: локальный AGENTS.md описывает ЦУА; репозиторий архивирован |
| `rtynbirf/edinyy-svod` | Канонический свод правил | PROPOSED: роль следует из названия и ссылок в локальных AGENTS; сверить точный SSOT |
| `rtynbirf/release-vault` | Хранилище выпусков | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/cell-rs` | Клеточная инфраструктура Rust | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/markitdown` | Извлечение/преобразование документов | PROPOSED: по названию; processor-контракт проверить |
| `rtynbirf/polimat-hub` | Свод аудитов, дорожных карт и pulse | OBSERVED: прямо описано в AGENTS.md |
| `rtynbirf/rumu` | Имя/мембрана и UI-плеер СИНГУЛЯР | OBSERVED: локальный AGENTS.md указывает, что тело плеера находится в ветке rumu репозитория singulyar |
| `rtynbirf/rtynbirf` | Центральный мандат, реестр инициатив, координация | OBSERVED: в AGENTS.md есть ACCOUNT-ORGANISM-MANDATE |
| `rtynbirf/polymath-gen` | Генерация/инструментарий Полимата | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/revo` | Автоматизация/оформление | PROPOSED: локальные правила описывают REVO; точный интерфейс проверить |
| `rtynbirf/polymath-stckg-core` | ST-CKG ↔ Lean bridge contract | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/uace-polymat` | Userscripts и Cookie Vault | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/combain-v2` | Комбинационная система | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/polymath-atlas` | Evidence-audit / Lean-прототип | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/domovenok` | Командный центр и задачи | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/polymat-hive` | UNKNOWN | UNKNOWN: роль и прямой вклад не подтверждены этим обходом |
| `rtynbirf/polymath-multiagent` | Оркестрация мультиагентной работы | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/POLYMATH-ATLAS-GESTALT-CANON` | Формальный аудит/Lean-канон | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/yazyk-skvoz-epohi` | Автономная экспозиция языка | OBSERVED: Project overview в AGENTS.md |
| `rtynbirf/domovoy-ritual` | Ритуалы/правила Домового | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/linguistic-code` | Лингвистический код | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/khozyain` | Хозяйский контур/управление | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/github-doctrine` | Доктрина GitHub | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/ekonomika` | Экономическая модель/материалы | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/uace` | Экспорт/структурирование данных UACE | PROPOSED: локальные правила наследуют общий клининг; конкретную роль проверить |
| `rtynbirf/lean-canon` | Формальные правила/доказательства | PROPOSED: по названию; доказательную поверхность проверить |
| `rtynbirf/domovoy` | Домовой контур | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/ekspozicii` | Экспозиции | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/ruvson` | Корпус и авторское направление RUVSON | PROPOSED: локальные правила ссылаются на корпус RUVSON; прямой интерфейс проверить |
| `rtynbirf/polymath-core` | Базовая инфраструктура/ядро Полимата | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/index` | Индекс/навигация | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/free-man` | UNKNOWN | UNKNOWN: роль и прямой вклад не подтверждены этим обходом |
| `rtynbirf/hologram` | UNKNOWN | UNKNOWN: роль и прямой вклад не подтверждены этим обходом |
| `rtynbirf/door-zero` | UNKNOWN | UNKNOWN: роль и прямой вклад не подтверждены этим обходом |
| `rtynbirf/singulyar-a0-audit` | Аудит СИНГУЛЯР | PROPOSED: следует из названия; конкретный мандат аудита проверить |
| `rtynbirf/fond-host` | Хостинг/фонд | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/lex-naturae` | Лексический/правовой корпус | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/karta` | Карта/навигация | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/kb` | База знаний | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/code` | Общий код/инструментарий | UNKNOWN: назначение и границы не подтверждены |
| `rtynbirf/invariant-manifest` | Манифест инвариантов | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/lfs-core` | LFS-инфраструктура | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/repo-seed` | Шаблон/зерно репозитория | OBSERVED: локальный AGENTS.md описывает мембрану дома |
| `rtynbirf/assembly-protocol` | Протокол сборки | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/dogovor` | UNKNOWN | UNKNOWN: роль и прямой вклад не подтверждены этим обходом |
| `rtynbirf/relomat` | Автоматизация/связи | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/global-practice-atlas` | Исследование внешних практик | PROPOSED: по названию; источники и методы проверить |
| `rtynbirf/inv-automat` | Автомат инвариантов | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/meta-layer-kit` | Набор метаслоя | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/factum` | Факты/свидетельства | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/noosetka` | Сетка/knowledge system | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/meta` | Метаслой/правила | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/nemoy-svidetel` | Происхождение, свидетельства и генеалогия | PROPOSED: следует из названия и мандата N; проверить append-only контракты |
| `rtynbirf/genesis-v05` | Genesis / базовый контур | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/lex-domus` | Лексический корпус дома | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/disciplina-myshleniya` | Discipline of Thinking / формализация мыслительных процедур | PROPOSED: локальный AGENTS.md описывает собственный thinking engine; интеграцию проверить |
| `rtynbirf/mirror-vault` | Зеркало/архив | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/svobodny-dom` | Свободный дом | PROPOSED: роль уточнить по README и коду |
| `rtynbirf/phoenix-engine` | Phoenix engine | PROPOSED: роль уточнить по README и коду |
## Порядок уточнения карты

1. Для каждой строки проверить README, локальные task board, роли/контракты, package/build/test и связи по коду.
2. Найти фактических producers/consumers и интерфейсы; ссылки и упоминания без исполняемого/документированного контракта не считать зависимостью.
3. Для прямого вклада в Semantic Core записать вход, выход, формат, provenance, проверку и владельца.
4. Назначать конкретный следующий шаг только после проверки свободных задач и текущих PR/веток.
5. Архивные и read-only репозитории не трогать без явного основания.

## Обнаружение агентом задачи

1. Прочитать локальный `AGENTS.md` полностью и выполнить его обязательный порядок чтения.
2. Открыть [общий реестр инициатив](./INITIATIVES.md) и найти совпадение по орбите.
3. Если есть совпадение — прочитать только относящийся к репозиторию пакет, проверить зависимости и состояние ветки/PR.
4. Если совпадения нет — не придумывать работу; выдать `NO DIRECT TASK / UNKNOWN` и предложить проверяемый вклад в P0 только через локальный backlog.
5. До записи — проверить разрешения, владельца задачи, активные ветки/PR, CI, манифесты и ограничения репозитория.
6. После работы — сохранить diff, commit SHA, тесты, результаты, ограничения и следующий handoff.

## Исправления и качество карты

Карта является живым артефактом. Ошибка в роли исправляется отдельным свидетельством и датой; прошлое не переписывается без следа. Не считать PROPOSED подтверждённым. Не превращать карту в массовый план правок.