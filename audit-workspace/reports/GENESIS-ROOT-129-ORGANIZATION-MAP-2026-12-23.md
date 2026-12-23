# GENESIS — root-level repository organization map

Date: 2026-12-23
Repository inspected: `genesis-engine-project/genesis`, `main`
Tree SHA: `6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b`
Root entries mapped: **129/129** (all direct children of repository root; recursive tree not truncated).

## Scope and safety

This is a proposed disposition map, not an instruction to move or delete files immediately. Every proposed move is conditional on import/reference/workflow/path checks. No files in the target Genesis repository were changed. Directory contents and runtime behavior require separate validation before any migration.

## Summary by disposition

- **MOVE CANDIDATE → tests/: 48**
- **MOVE CANDIDATE → src/genesis/ or tools/: 41**
- **KEEP / GOVERNED DOMAIN: 13**
- **KEEP AT ROOT (or canonicalize): 7**
- **MOVE CANDIDATE → docs/status/ or docs/reports/: 6**
- **MOVE CANDIDATE → assets/ or media/: 4**
- **MOVE CANDIDATE → fixtures/ or examples/: 3**
- **MOVE CANDIDATE → docs/architecture/ or docs/governance/: 2**
- **REVIEW → docs/provenance/ or manifests/: 2**
- **KEEP AT ROOT: 1**
- **REVIEW / ARCHIVE OR REGENERATE: 1**
- **REVIEW INDIVIDUALLY: 1**

## Item-by-item map

| Root item | Type / size (bytes) | Proposed disposition | Required action / guardrail |
|---|---:|---|---|
| `.dom` | tree | KEEP / GOVERNED DOMAIN | Сохранить каталог; описать назначение, владельца и границы ответственности. Не перемещать без анализа внутренних контрактов. |
| `.github` | tree | KEEP / GOVERNED DOMAIN | Сохранить каталог; описать назначение, владельца и границы ответственности. Не перемещать без анализа внутренних контрактов. |
| `.gitignore` | blob / 23 | KEEP AT ROOT (or canonicalize) | Стандартный корневой/репозиторный файл; уточнить содержание и актуальность, не переносить произвольно. |
| `AAPS` | tree | KEEP / GOVERNED DOMAIN | Сохранить каталог; описать назначение, владельца и границы ответственности. Не перемещать без анализа внутренних контрактов. |
| `AGENTS.md` | blob / 7587 | KEEP AT ROOT | Инструкции для агентных инструментов должны оставаться в ожидаемом корневом месте; проверить точность и отсутствие конфликтов. |
| `CHANGELOG.md` | blob / 18956 | KEEP AT ROOT (or canonicalize) | Стандартный корневой/репозиторный файл; уточнить содержание и актуальность, не переносить произвольно. |
| `CITATION.cff` | blob / 911 | KEEP AT ROOT (or canonicalize) | Стандартный корневой/репозиторный файл; уточнить содержание и актуальность, не переносить произвольно. |
| `CODEOWNERS` | blob / 12 | KEEP AT ROOT (or canonicalize) | Стандартный корневой/репозиторный файл; уточнить содержание и актуальность, не переносить произвольно. |
| `GENESIS` | tree | KEEP / GOVERNED DOMAIN | Сохранить каталог; описать назначение, владельца и границы ответственности. Не перемещать без анализа внутренних контрактов. |
| `GENESIS_3_1_EVALUATION_2026-12-21.md` | blob / 18332 | MOVE CANDIDATE → docs/status/ or docs/reports/ | Сохранить историю и ссылки; определить один canonical status register и архивировать датированные отчёты. |
| `GENESIS_CONSTITUTION.md` | blob / 8046 | MOVE CANDIDATE → docs/architecture/ or docs/governance/ | Сохранить как нормативные документы с версиями; проверить ссылки из README и кода. |
| `GENESIS_ENGINE_ARCHITECTURE_TARGET_v1.md` | blob / 10692 | MOVE CANDIDATE → docs/architecture/ or docs/governance/ | Сохранить как нормативные документы с версиями; проверить ссылки из README и кода. |
| `INV_LEDGER.jsonl` | blob / 149 | REVIEW → docs/provenance/ or manifests/ | Проверить, являются ли файлы входами/выходами автоматизации; обновить workflow paths до перемещения. |
| `KNOWN_ISSUES.md` | blob / 3687 | MOVE CANDIDATE → docs/status/ or docs/reports/ | Сохранить историю и ссылки; определить один canonical status register и архивировать датированные отчёты. |
| `LICENSE` | blob / 1101 | KEEP AT ROOT (or canonicalize) | Стандартный корневой/репозиторный файл; уточнить содержание и актуальность, не переносить произвольно. |
| `README.md` | blob / 25930 | KEEP AT ROOT (or canonicalize) | Стандартный корневой/репозиторный файл; уточнить содержание и актуальность, не переносить произвольно. |
| `REPO.txt` | blob / 860816 | REVIEW / ARCHIVE OR REGENERATE | 860 KB opaque artifact: определить источник истины, воспроизводимость, формат и потребителей; не удалять до проверки. |
| `REPORT.md` | blob / 8512 | MOVE CANDIDATE → docs/status/ or docs/reports/ | Сохранить историю и ссылки; определить один canonical status register и архивировать датированные отчёты. |
| `SECURITY.md` | blob / 1499 | KEEP AT ROOT (or canonicalize) | Стандартный корневой/репозиторный файл; уточнить содержание и актуальность, не переносить произвольно. |
| `SHA256SUMS.txt` | blob / 641 | REVIEW → docs/provenance/ or manifests/ | Проверить, являются ли файлы входами/выходами автоматизации; обновить workflow paths до перемещения. |
| `TODO.md` | blob / 10249 | MOVE CANDIDATE → docs/status/ or docs/reports/ | Сохранить историю и ссылки; определить один canonical status register и архивировать датированные отчёты. |
| `WORK_REPORT.md` | blob / 24951 | MOVE CANDIDATE → docs/status/ or docs/reports/ | Сохранить историю и ссылки; определить один canonical status register и архивировать датированные отчёты. |
| `admitted_worker_registry_v01.py` | blob / 7300 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `banner.png` | blob / 68673 | MOVE CANDIDATE → assets/ or media/ | Разделить брендовые изображения, документационные иллюстрации и тестовые media fixtures; оценить Git LFS только по фактической частоте/истории. |
| `capability_gap_v01.py` | blob / 7857 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `creative_discovery_v10.py` | blob / 25130 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `data` | tree | KEEP / GOVERNED DOMAIN | Сохранить каталог; описать назначение, владельца и границы ответственности. Не перемещать без анализа внутренних контрактов. |
| `decree_verification_v01.py` | blob / 5592 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `demo` | tree | KEEP / GOVERNED DOMAIN | Сохранить каталог; описать назначение, владельца и границы ответственности. Не перемещать без анализа внутренних контрактов. |
| `distributed_fixtures_v09.py` | blob / 3095 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `distributed_v09.py` | blob / 40902 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `dm` | tree | KEEP / GOVERNED DOMAIN | Сохранить каталог; описать назначение, владельца и границы ответственности. Не перемещать без анализа внутренних контрактов. |
| `docs` | tree | KEEP / GOVERNED DOMAIN | Сохранить каталог; описать назначение, владельца и границы ответственности. Не перемещать без анализа внутренних контрактов. |
| `engine_v0_2.py` | blob / 12998 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `event_witness_v01.py` | blob / 6163 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `execution_claim_ledger_v01.py` | blob / 8859 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `execution_supervisor_v01.py` | blob / 5957 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `fixed_point_run.json` | blob / 2626 | MOVE CANDIDATE → fixtures/ or examples/ | Проверить, является ли файл тестовой фикстурой, примером, runtime output или source-of-truth; не складывать всё в одну папку. |
| `forge-divider.svg` | blob / 2653 | MOVE CANDIDATE → assets/ or media/ | Разделить брендовые изображения, документационные иллюстрации и тестовые media fixtures; оценить Git LFS только по фактической частоте/истории. |
| `genesis_contracts_v01.py` | blob / 27097 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `genesis_core_v09.py` | blob / 45262 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `genesis_loop_v01.py` | blob / 12221 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `genesis_pipeline_v07.py` | blob / 17876 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `genesis_recovery_v01.py` | blob / 16975 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `hologram.json` | blob / 11162 | MOVE CANDIDATE → fixtures/ or examples/ | Проверить, является ли файл тестовой фикстурой, примером, runtime output или source-of-truth; не складывать всё в одну папку. |
| `independent_witness_v01.py` | blob / 27527 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `integrity_criteria_registry_v01.py` | blob / 10006 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `integrity_model_v01.py` | blob / 13456 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `intent_runtime_v08.py` | blob / 6609 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `lattice.py` | blob / 16504 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `llm_anthropic_v01.py` | blob / 705 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `llms.txt` | blob / 2571 | REVIEW INDIVIDUALLY | Определить владельца, назначение, потребителей, lifecycle и каноническое место до изменения. |
| `media_adapters_v07.py` | blob / 16251 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `meta_operator.py` | blob / 14401 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `noo` | tree | KEEP / GOVERNED DOMAIN | Сохранить каталог; описать назначение, владельца и границы ответственности. Не перемещать без анализа внутренних контрактов. |
| `operator_genesis_run.json` | blob / 4477 | MOVE CANDIDATE → fixtures/ or examples/ | Проверить, является ли файл тестовой фикстурой, примером, runtime output или source-of-truth; не складывать всё в одну папку. |
| `operator_space_v06.py` | blob / 7109 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `pentad` | tree | KEEP / GOVERNED DOMAIN | Сохранить каталог; описать назначение, владельца и границы ответственности. Не перемещать без анализа внутренних контрактов. |
| `planner_v06.py` | blob / 22234 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `production` | tree | KEEP / GOVERNED DOMAIN | Сохранить каталог; описать назначение, владельца и границы ответственности. Не перемещать без анализа внутренних контрактов. |
| `real_video_runtime_v08.py` | blob / 20999 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `reconcile.py` | blob / 7614 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `repo-muse.svg` | blob / 2152 | MOVE CANDIDATE → assets/ or media/ | Разделить брендовые изображения, документационные иллюстрации и тестовые media fixtures; оценить Git LFS только по фактической частоте/истории. |
| `revo-page.svg` | blob / 2697 | MOVE CANDIDATE → assets/ or media/ | Разделить брендовые изображения, документационные иллюстрации и тестовые media fixtures; оценить Git LFS только по фактической частоте/истории. |
| `run_operator_genesis.py` | blob / 7259 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `runtime_v06.py` | blob / 26540 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `sandbox_execution_v01.py` | blob / 12580 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `sandbox_worker_adapter_v01.py` | blob / 8550 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `scripts` | tree | KEEP / GOVERNED DOMAIN | Сохранить каталог; описать назначение, владельца и границы ответственности. Не перемещать без анализа внутренних контрактов. |
| `semantic_core_v01.py` | blob / 14575 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `source_event_import_v01.py` | blob / 2577 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `state_reconstruction_v01.py` | blob / 16165 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `test_admitted_worker_registry_v01.py` | blob / 5028 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_capability_gap_v01.py` | blob / 7272 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_capability_registry.py` | blob / 2480 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_constitutional_review_register.py` | blob / 2652 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_creative_discovery_v10.py` | blob / 14366 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_decree_verification_v01.py` | blob / 3537 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_distributed_v09.py` | blob / 27566 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_event_witness_v01.py` | blob / 2544 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_execution_claim_ledger_v01.py` | blob / 4202 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_execution_supervisor_v01.py` | blob / 4381 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_final_artifact_gate_v07.py` | blob / 8716 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_genesis_contracts_v01.py` | blob / 15097 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_genesis_core_media_v09.py` | blob / 8095 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_genesis_core_v09.py` | blob / 19603 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_genesis_loop_v01.py` | blob / 3551 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_genesis_pipeline_v07.py` | blob / 6129 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_genesis_recovery_v01.py` | blob / 10117 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_identifier_ledger.py` | blob / 1745 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_independent_witness_v01.py` | blob / 8476 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_integrity_criteria_registry_v01.py` | blob / 7714 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_integrity_law_document.py` | blob / 2625 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_integrity_model_v01.py` | blob / 12591 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_intent_runtime_v08.py` | blob / 8225 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_mcr_counterexample_register.py` | blob / 2862 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_mcr_v030.py` | blob / 1592 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_media_adapters_v07.py` | blob / 5681 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_media_runtime_bridge_v07.py` | blob / 9469 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_one_run_real_media_v07.py` | blob / 7702 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_planner_v06.py` | blob / 10189 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_real_video_runtime_v08.py` | blob / 13825 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_refresh_review_package_digests.py` | blob / 1095 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_review_package_manifest.py` | blob / 581 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_runtime_v06.py` | blob / 22032 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_sandbox_execution_v01.py` | blob / 9539 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_sandbox_worker_adapter_v01.py` | blob / 10964 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_semantic_core_v01.py` | blob / 6576 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_source_account_audit.py` | blob / 8330 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_source_baseline_validator.py` | blob / 2639 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_source_capability_discovery.py` | blob / 5776 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_source_capability_evidence.py` | blob / 3100 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_source_overlap_audit.py` | blob / 2731 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_state_reconstruction_v01.py` | blob / 7473 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_stream0_closeout_status.py` | blob / 2197 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_v05.py` | blob / 16859 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_v06.py` | blob / 2944 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_visual_qa_v09.py` | blob / 3534 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_worker_admission_v01.py` | blob / 6497 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `test_worker_evolution_v01.py` | blob / 3919 | MOVE CANDIDATE → tests/ | Перенести после проверки импортов, pytest discovery, workflow paths и относительных файловых ссылок. |
| `tools` | tree | KEEP / GOVERNED DOMAIN | Сохранить каталог; описать назначение, владельца и границы ответственности. Не перемещать без анализа внутренних контрактов. |
| `validate_capability_registry.py` | blob / 4053 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `validate_source_baseline.py` | blob / 4641 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `validate_source_capability_evidence.py` | blob / 6945 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `visual_qa_v09.py` | blob / 13333 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `witness_v05.py` | blob / 12804 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `worker_admission_v01.py` | blob / 10952 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `worker_evolution_v01.py` | blob / 6366 | MOVE CANDIDATE → src/genesis/ or tools/ | Разделить runtime/library modules и executable tooling; перед переносом проверить import graph, entrypoints и workflow references. |
| `ДОРОЖНАЯ-КАРТА.md` | blob / 2145 | MOVE CANDIDATE → docs/status/ or docs/reports/ | Сохранить историю и ссылки; определить один canonical status register и архивировать датированные отчёты. |

## Migration order

1. Freeze a baseline: commit SHA, tree manifest, current workflow paths, tests and docs links.
2. Resolve canonical governance files: keep one effective CODEOWNERS (prefer `.github/CODEOWNERS`), assign ownership to the file itself, verify owners have write access.
3. Create community-health files and GitHub issue/PR templates; these are recommended project-governance practices, not universal mandatory GitHub requirements.
4. Establish `tests/` and `src/genesis/` only after import graph and CI path references are mapped; move in small batches with compatibility shims where needed.
5. Separate `tools/`, `examples/`, `fixtures/`, `assets/`, `docs/architecture/`, `docs/status/`, `docs/reports/`, and `docs/provenance/` by lifecycle and ownership.
6. Add CI gates for tests, lint/type checks appropriate to the codebase, workflow YAML validation, link/path checks, secret scanning and dependency review where available.
7. Protect `main` with PR review, required status checks, conversation resolution, no force-push/deletion, and explicit bypass policy. Verify live settings before claiming enabled.
8. Only after migration passes: archive superseded artifacts and consider binary history/LFS strategy; do not rewrite Git history without explicit approval and contributor coordination.

## Important interpretation

- `KEEP` does not mean the file is correct; it means its location is structurally appropriate or expected.
- `MOVE CANDIDATE` does not mean safe to move now; validate all consumers first.
- `REVIEW` means insufficient evidence to classify safely from the path and tree metadata alone.
- A clean repository is not achieved by minimizing root entries at any cost. Preserve domain boundaries and discoverability; avoid a large destructive reorganization.

## GitHub references

- CODEOWNERS location precedence and ownership behavior: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
- Rulesets: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository
- Protected branches: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
- Community health files: https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file
- Security controls: https://docs.github.com/en/code-security/tutorials/secure-your-organization/protect-against-threats
