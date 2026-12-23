# GENESIS — новый аудит GitHub governance и project hygiene
Дата: 2026-12-23
Целевой репозиторий: https://github.com/genesis-engine-project/genesis
Ветка: main

## Границы проверки
Проверены GitHub repository metadata, recursive Git tree, ruleset main-stream0-gate, .github/workflows inventory, README, SECURITY.md, LICENSE, Dependabot, CODEOWNERS, CITATION.cff, KNOWN_ISSUES.md и корневой .gitignore. Это статический аудит конфигурации и документации. Тесты проекта не запускались; полный Python AST/import graph и runtime/security review всех модулей не выполнены. Настройки, недоступные через текущий GitHub API integration, помечены как неизвестные, а не как отсутствующие.

## Новые подтверждённые результаты

### 1. Паспорт README устарел — исправить
README сообщает: 343 файла, 29 папок, 188 коммитов, обновлено 2026-12-16. Текущее recursive Git tree содержит 1 274 элемента (файлы и каталоги; tree не truncated). Следовательно, паспорт не соответствует текущему дереву. Удалить ручные volatile counters или генерировать их в CI из Git tree. Не считать 1 274 «файла»: это общее число tree entries.

### 2. Community/contribution документы не найдены в проверенных канонических местах
В корне отсутствуют CONTRIBUTING.md, CODE_OF_CONDUCT.md, SUPPORT.md; отсутствуют каталоги .github/ISSUE_TEMPLATE и .github/PULL_REQUEST_TEMPLATE. Это не дефект GitHub API: соответствующие raw file/contents запросы вернули 404. Добавить:
- CONTRIBUTING.md: локальный setup, команда полного тестового набора, стиль, PR процесс, критерии приёмки.
- CODE_OF_CONDUCT.md с выбранным и реально исполняемым кодексом.
- .github/ISSUE_TEMPLATE/bug_report.yml и feature_request.yml.
- .github/PULL_REQUEST_TEMPLATE.md с impact, tests, security/data migration checklist.
- SUPPORT.md только если есть определённый канал и ожидания поддержки.
Основание: GitHub рекомендует contributor guidelines, PR/issue templates, code of conduct для стандартизированного участия.

### 3. CODEOWNERS: два файла, фактический приоритет у .github/CODEOWNERS
Существуют /CODEOWNERS и /.github/CODEOWNERS. GitHub ищет .github/CODEOWNERS раньше корневого файла; текущий .github файл назначает catch-all @rtynbirf и отдельно /.github/. Корневой CODEOWNERS содержит только * @rtynbirf и дублирует правило. Оставить один канонический /.github/CODEOWNERS, убрать дубликат после проверки потребителей; разделить ownership по зонам (core/runtime, security, workflows, docs, tests, media), где есть реальные ответственные владельцы. Защитить сам CODEOWNERS через обязательный review/правило для main. Не добавлять фиктивные команды/владельцев.

### 4. Ruleset main-stream0-gate активен — хорошая база, но защита неполная
GitHub API подтвердил активный ruleset для refs/heads/main:
- запрещены deletion и non-fast-forward;
- требуются strict status checks: agent-pr-gate, selftest, integrity-contracts;
- bypass actors отсутствуют, current_user_can_bypass=never.
Но ruleset НЕ содержит require_pull_request, required_approving_review_count, require_code_owner_review, signed commits или linear history. Это означает, что текущий ruleset сам по себе не доказывает обязательность PR и человеческого review; не-fast-forward запрет не равен полной политике PR review.

### 5. Потенциальный блокирующий дефект: required check integrity-contracts вместе с paths filters
Ruleset требует status check context integrity-contracts. Workflow .github/workflows/integrity-contracts.yml запускается для push/pull_request только при изменениях в ограниченном списке путей; для остальных изменений workflow не запускается. Required check может остаться ожидающим/непоявившимся и блокировать merge PR, не затрагивающего integrity paths. Проверить на тестовом PR, затрагивающем, например, README или независимый модуль. Исправление: убрать paths filter из required workflow и внутри job сделать условную быструю проверку/skip с гарантированным завершением, либо разделить always-on required gate и path-scoped optional integrity workflow. Нельзя оставлять required status context без гарантированного запуска.

### 6. Citation metadata не соответствует целевому репозиторию
CITATION.cff указывает repository-code=https://github.com/rtynbirf/genesis-v05, version 0.5.0, date-released 2026-11-28 и title genesis-v05. Текущий репозиторий — genesis-engine-project/genesis; README позиционирует его как GENESIS v0.5 с более новыми подсистемами. Нужно решить, является ли это форком/продолжением с отдельной идентичностью или исходный CFF забыли обновить. Исправить repository-code/title/version/date-released и keywords только после решения о схеме релизов. Проверить citation rendering GitHub.

### 7. .gitignore минимален
Сейчас только __pycache__/ и *_run.txt. Добавить осмысленные исключения для .venv/, venv/, __pycache__, *.py[cod], .pytest_cache/, .mypy_cache/, .ruff_cache/, .coverage, htmlcov/, build/, dist/, *.egg-info/, .DS_Store, editor temp files и локальных секретных env-файлов (.env, кроме шаблона .env.example). Перед добавлением проверить, не версионируются ли намеренно какие-либо fixtures/artifacts, и не скрывать нужные lockfiles.

### 8. Python project tooling/packaging metadata не обнаружено в корне
В корне нет pyproject.toml, setup.cfg, setup.py, tox.ini, pytest.ini, requirements*.txt или Makefile. При этом проект содержит сотни Python-файлов и тестов; README описывает запуск отдельных файлов и unittest. Для воспроизводимости добавить pyproject.toml с настройками Ruff (lint/format), pytest или unittest conventions, mypy/pyright поэтапно, coverage thresholds по критическим пакетам и metadata/optional dependencies только если проект должен устанавливаться как пакет. Ввести единые команды через Makefile или scripts/ci. Не объявлять упаковку обязательной, если проект сознательно остаётся stdlib-first collection of executable modules.

### 9. Уже присутствует и должно быть сохранено
- LICENSE: MIT.
- SECURITY.md: описывает private vulnerability reporting и fail-closed принцип.
- .github/dependabot.yml: weekly GitHub Actions updates с исключениями major bump для некоторых actions.
- CITATION.cff: присутствует, но требует синхронизации с identity/version.
- docs/ с архитектурой, assurance, decisions, engineering, governance, migration, principles, provenance и security.
- Активный main ruleset и обязательные статус-проверки.

## Приоритетный план изменений

P0 — защита main и CI correctness:
1. Устранить несовместимость required integrity-contracts check и path filters.
2. Добавить require PR, минимум 1 approval (если есть независимый reviewer), dismiss stale approvals, require CODEOWNERS review для критических путей, запрет force push/deletion, требовать все обязательные checks; сохранить отсутствие bypass.
3. Убедиться, что три required contexts реально публикуются для каждого PR и не остаются pending.
4. Для write workflows — минимальные permissions на job, разделение read-only и publisher jobs, persist-credentials: false для read-only checkout, явные timeout/concurrency, fail non-zero при провале публикации.

P1 — проектная дисциплина:
5. Добавить CONTRIBUTING, CODE_OF_CONDUCT, issue/PR templates.
6. Свести CODEOWNERS к одному каноническому файлу и защитить его.
7. Добавить pyproject.toml/tooling baseline, единые команды test/lint/typecheck, coverage для критических модулей.
8. Расширить .gitignore с осторожностью.
9. Синхронизировать CITATION.cff с canonical repo identity и релизом.
10. Убрать ручные счётчики README или генерировать.

P2 — зрелость проекта:
11. Ввести ADR для архитектурных решений, changelog/release policy, deprecation policy.
12. Добавить SBOM generation, dependency review на PR, CodeQL/code scanning, secret scanning/push protection — проверить доступность плана и включить; настройки безопасности, которые API не показал, остаются UNKNOWN.
13. Добавить scheduled full test suite и отдельные тестовые матрицы Python/OS, если заявлена поддержка нескольких платформ/версий.
14. Проверить релизную воспроизводимость, provenance/attestations и artifact retention policy.

## Прогресс (честная оценка по этапам, не общий «процент качества»)
- Git tree inventory: 100% (1274 tree entries; recursive tree not truncated).
- Workflow inventory: 100% (15 workflow files).
- Root/community/governance static inspection: завершён для перечисленных файлов и endpoints.
- Ruleset inspection: 100% для одного активного ruleset; classic branch protection endpoint недоступен интеграции.
- Python behavior/import graph: не завершён.
- Test execution: 0% в рамках этого аудита.
- Full security review: не завершён.
- Изменения в целевом Genesis: 0% (аудит не вносил изменений).

## Источники GitHub
- Secure use of GitHub Actions: https://docs.github.com/en/actions/reference/security/secure-use
- Workflow permissions: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- PR standardization, templates, code owners, protected branches, rulesets: https://docs.github.com/en/pull-requests/reference/managing-and-standardizing-pull-requests
- Contributor guidelines: https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/setting-guidelines-for-repository-contributors
- Code owners: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
- Rulesets: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
