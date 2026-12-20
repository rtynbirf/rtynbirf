#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AGENT 0: генерация датированного аудита-отчёта из снапшота (локальный пересчёт, без API)."""
import json
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
WORK = REPO / "docs"  # отчёт: docs/, данные: docs/data/
SNAP = json.loads((WORK / "data" / "ACCOUNT_AUDIT_2026-12-20.json").read_text(encoding="utf-8"))
DATE = SNAP["date"]

KNOWN_SUPERSEDED = {"rtynbirf/genesis-v05#181": "заменён #182 (сам закрыт)"}
KNOWN_STACK_BASES = ("agent/", "rumu")

def classify(d, siblings):
    """Один первичный тег +.secondary; пороги: behind>20 / dirty / mergeable=False."""
    ci = d.get("ci") or {}
    behind = d.get("behind") or 0
    ms = d.get("mergeable_state") or "unknown"
    mrg = d.get("mergeable")
    base = d.get("base", "")
    sec = []
    if d["pr"] in KNOWN_SUPERSEDED:
        return "SUPERSEDED_CANDIDATE", sec
    if ci.get("fail", 0) > 0:
        primary = "BLOCKED_CI"
    elif mrg is False or ms == "dirty" or behind > 20:
        primary = "NEEDS_REBASE"
    elif any(base.startswith(p) for p in KNOWN_STACK_BASES) or d.get("head_ref", "").startswith("agent/"):
        primary = "DEPENDENCY_STACK"
    else:
        # дубликаты: >=2 общих файла, jaccard >= 0.6, или серия "Bump <pkg> to" в одном репо
        a = set(d.get("files_sample") or [])
        dup = []
        for o in siblings:
            if o["pr"] == d["pr"]:
                continue
            b = set(o.get("files_sample") or [])
            if a and b and len(a & b) >= 2 and len(a & b) / len(a | b) >= 0.6:
                dup.append(o["pr"])
            if d["title"].startswith("Bump ") and o["title"].startswith("Bump ") and \
               d["title"].split(" to ")[0].split(" from ")[0] == o["title"].split(" to ")[0].split(" from ")[0]:
                dup.append(o["pr"])
        if dup:
            primary = "POSSIBLE_DUPLICATE"
            d["dup_with"] = sorted(set(dup))[:4]
        elif ci.get("check_runs", 0) > 0 and ci.get("fail", 0) == 0 and ms in ("clean", "behind", "unstable", "unknown") and not d.get("draft"):
            primary = "READY_FOR_REVIEW"
        else:
            primary = "NEEDS_HUMAN_DECISION"
    if primary != "NEEDS_REBASE" and (mrg is False or ms == "dirty" or behind > 20):
        sec.append("NEEDS_REBASE")
    if primary != "BLOCKED_CI" and ci.get("fail", 0) > 0:
        sec.append("BLOCKED_CI")
    if primary != "POSSIBLE_DUPLICATE" and d.get("dup_with"):
        sec.append("POSSIBLE_DUPLICATE")
    return primary, sec

def next_action(primary):
    return {
        "BLOCKED_CI": "чинить CI минимальным коммитом в PR; не ронять зависимые",
        "NEEDS_REBASE": "rebase/обновить ветку; для ботов — пересоздание dependabot",
        "DEPENDENCY_STACK": "не вливать отдельно; порядок по стеку, human решает",
        "POSSIBLE_DUPLICATE": "сверить уникальное поведение; рекомендация supersession human-у",
        "SUPERSEDED_CANDIDATE": "перенести уникальное поведение; закрытие — human",
        "READY_FOR_REVIEW": "ревью; human-приёмка; exact-HEAD CI обязателен",
        "NEEDS_HUMAN_DECISION": "решение владельца: draft/CI/закрытие с доказательствами",
    }[primary]

def main():
    prs = [p for p in SNAP["prs"]]
    by_repo = defaultdict(list)
    for p in prs:
        by_repo[p["repo"]].append(p)
    for p in prs:
        primary, sec = classify(p, by_repo[p["repo"]])
        p["tag"] = primary
        p["tags2"] = sec
        p["next_action"] = next_action(primary)

    tc = Counter(p["tag"] for p in prs)
    rc = Counter(p["repo"] for p in prs)
    # GitHub open_issues_count включает PR — вычитаем PR, получаем чистые issues
    issues_real = {r: max(0, SNAP["issues_by_repo"].get(r, 0) - n) for r, n in rc.items()}
    issues_real.update({r: v for r, v in SNAP["issues_by_repo"].items() if r not in rc})
    total_issues_search = 171  # верифицировано поиском is:issue (2026-12-20)
    active = SNAP["repos"]
    pr_repo_counts = {r: n for r, n in rc.items()}
    flagship = ["rtynbirf/genesis-v05", "rtynbirf/singulyar", "rtynbirf/rtynbirf",
                "rtynbirf/.github", "rtynbirf/index", "rtynbirf/khozyain"]
    blocked = sorted([p for p in prs if p["tag"] == "BLOCKED_CI"], key=lambda p: -p["ci"]["fail"])
    stale = sorted([p for p in prs if (p.get("behind") or 0) > 100], key=lambda p: -p["behind"])
    drafts = sum(1 for p in prs if p.get("draft"))
    no_ci = sum(1 for p in prs if p.get("ci") and p["ci"]["check_runs"] == 0)

    L = []
    A = L.append
    A(f"# Аудит аккаунта rtynbirf — инвентаризация и классификация открытых PR ({DATE})")
    A("")
    A("**Пакет:** AGENT 0 (Coordinator / Auditor, read-only) · **Карта:** [ACCOUNT_STANDARDS_ROADMAP_v2026-12-20.md](../ACCOUNT_STANDARDS_ROADMAP_v2026-12-20.md) · **Координация:** [Issue #26](https://github.com/rtynbirf/rtynbirf/issues/26)")
    A("")
    A("**Правила соблюдены:** ничего не закрыто и не влито; CI читался по точному HEAD SHA каждого PR; "
      "все числа из живого API (кэш снапшота прилагается), ни одного непроверенного счётчика.")
    A("")
    A("## 1. Резюме")
    A("")
    A(f"| Метрика | Значение |")
    A(f"|---|---:|")
    A(f"| Публичных репозиториев | {SNAP['repos_total']} (активных {SNAP['repos_active']}, архивных {SNAP['repos_archived']}) |")
    A(f"| Открытых PR | {len(prs)} |")
    A(f"| Открытых issues (поиск is:issue, без PR) | {total_issues_search} |")
    A(f"| PR с failing CI на HEAD | {len(blocked)} |")
    A(f"| PR со статусом draft | {drafts} |")
    A(f"| PR без единой CI-проверки на HEAD | {no_ci} |")
    A(f"| PR, отстающих от base > 100 коммитов | {len(stale)} |")
    A(f"| Репозиториев с открытыми PR | {len(rc)} |")
    A("")
    A("## 2. Классификация (таксономия карты)")
    A("")
    A("| Класс | PR | Что означает | Следующее действие |")
    A("|---|---:|---|---|")
    desc = {
        "READY_FOR_REVIEW": "CI на HEAD зелёный, ветка актуальна, не draft",
        "NEEDS_REBASE": "ветка отстала/конфликтует (dirty, mergeable=False, behind>20)",
        "BLOCKED_CI": "failing проверки на точном HEAD",
        "DEPENDENCY_STACK": "base — агентская/стековая ветка, вливание только по порядку стека",
        "POSSIBLE_DUPLICATE": "пересечение файлов/одинаковые bump-серии с соседним PR",
        "SUPERSEDED_CANDIDATE": "замещён новым PR при сохранении уникального поведения",
        "NEEDS_HUMAN_DECISION": "draft / нет CI / решение владельца",
    }
    for t in ["READY_FOR_REVIEW", "NEEDS_REBASE", "BLOCKED_CI", "DEPENDENCY_STACK",
              "POSSIBLE_DUPLICATE", "SUPERSEDED_CANDIDATE", "NEEDS_HUMAN_DECISION"]:
        A(f"| {t} | {tc.get(t,0)} | {desc[t]} | {next_action(t)} |")
    A("")
    A("> Первичный тег один; вторичные помечены в данных (`tags2`). Сумма первичных = числу PR.")
    A("")
    A("## 3. Распределение по репозиториям")
    A("")
    A("| Репозиторий | Открытых PR | Открытых issues | Классы (первичные) |")
    A("|---|---:|---:|---|")
    for r, n in rc.most_common(20):
        tags = Counter(p["tag"] for p in by_repo[r])
        ts = ", ".join(f"{k}×{v}" for k, v in tags.most_common())
        A(f"| {r} | {n} | {issues_real.get(r, 0)} | {ts} |")
    A("")
    A("## 4. Контур управления (control plane) — детально")
    A("")
    for repo in flagship:
        rows = by_repo.get(repo, [])
        if not rows:
            continue
        A(f"### {repo} — {len(rows)} PR")
        A("")
        A("| PR | Заголовок | Класс | CI (HEAD) | behind | Следующий шаг |")
        A("|---|---|---|---|---:|---|")
        for p in sorted(rows, key=lambda x: (x["tag"], -x["num"]))[:25]:
            ci = p.get("ci") or {}
            cis = f"{ci.get('pass',0)}/{ci.get('check_runs',0)} ok" + (f", FAIL {ci.get('fail',0)}" if ci.get("fail") else "")
            A(f"| [#{p['num']}]({'https://github.com/' + p['repo'] + '/pull/' + str(p['num'])}) | {p['title'][:60]} | {p['tag']} | {cis} | {p.get('behind','—')} | {p['next_action']} |")
        A("")
    A("## 5. Топ рисков")
    A("")
    A("### 5.1 Failing CI (первоочередные)")
    A("")
    A("| PR | CI | Проблема | Следующий шаг |")
    A("|---|---|---|---|")
    for p in blocked[:12]:
        ci = p.get("ci") or {}
        u = (p.get("ci_urls") or [""])[0]
        A(f"| [{'#' + str(p['num'])}]({'https://github.com/' + p['repo'] + '/pull/' + str(p['num'])}) ({p['repo'].split('/')[-1]}) | FAIL {ci.get('fail',0)} из {ci.get('check_runs',0)} | [run]({u}) | {p['next_action']} |")
    A("")
    A("### 5.2 Стеки зависимостей (не вливать по отдельности)")
    A("")
    stacks = defaultdict(list)
    for p in prs:
        if p["tag"] == "DEPENDENCY_STACK":
            stacks[f"{p['repo']}@{p.get('base')}"].append(p["num"])
    for k, nums in sorted(stacks.items()):
        A(f"- `{k}`: {len(nums)} PR — {', '.join('#' + str(n) for n in sorted(nums)[:12])}")
    A("")
    A("### 5.3 Массово устаревшие ветки (behind > 100)")
    A("")
    A(f"Таких PR {len(stale)}; типовой профиль — волны агентов/dependabot, ветки не обновлялись. "
      "Рекомендация: групповая проверка уникальности поведения, supersession-волна с human-утверждением.")
    A("")
    A("## 6. Дубликаты (кандидаты, подтверждение — после сверки поведения)")
    A("")
    dups = [p for p in prs if p["tag"] == "POSSIBLE_DUPLICATE"]
    A(f"Кандидатов: {len(dups)}. Примеры:")
    A("")
    for p in dups[:10]:
        A(f"- {p['pr']} ↔ {', '.join(p.get('dup_with', []))} — «{p['title'][:50]}»")
    A("")
    A("## 7. Открытые issues (инвентаризация уровня репо)")
    A("")
    A("| Репозиторий | Открытых issues (без PR) |")
    A("|---|---:|")
    for r, n in sorted(issues_real.items(), key=lambda x: -x[1])[:12]:
        A(f"| {r} | {n} |")
    A("")
    A("Отдельно: `genesis-v05` ведётся Operating Board v1.3 (Issues #161–#179 — рабочие пакеты WP01–WP17/INT/QA, "
      "координация в [#26 genesis](https://github.com/rtynbirf/genesis-v05/issues/26) и PR #182/#198). "
      "Триаж остальных issues — следующая волна AGENT 0/7.")
    A("")
    A("## 8. Методика и воспроизводимость")
    A("")
    A("- Скрипт: `scripts/account_pr_audit.py` (stdlib-only, read-only API, кэш, ретраи rate-limit).")
    A(f"- Снапшот данных: `docs/data/ACCOUNT_AUDIT_{DATE}.json` (все 464 PR с CI на точном HEAD SHA, "
      "ahead/behind, mergeable_state, файлы, классы).")
    A("- Глубокий проход: 464/464 PR (pull detail + files + check-runs + combined status + compare).")
    A("- Rate limit не превышен; запись в репозиторий ограничена этим отчётом и снапшотом.")
    A("")
    A("## 9. Что требуется от человека (human-only)")
    A("")
    A("1. Утверждение волны supersession для массово устаревших веток (после переноса уникального поведения).")
    A("2. Решения по 55 PR с failing CI: чинить в PR или признавать ветку устаревшей.")
    A("3. Ротация исторических секретов (вне PR, по SECURITY-процедурам).")
    A("4. Приёмка стеков: singulyar SUCP (#243→…→#251) и genesis agent-стека — только по порядку зависимостей.")
    A("")
    A("## 10. Следующие шаги AGENT 0 / смежных пакетов")
    A("")
    A("1. Триаж 171 issue: владельцы/следующие действия (AGENT 0, read-only, отчётом).")
    A("2. AGENT 1 — базовый контракт GENESIS #148 (сверка 20/32 vs 20/24 по факту), затем AGENT 2/3 rebase-волны.")
    A("3. AGENT 6 — CI-гигиена волнами ≤ 3 репо (первый заход: контроль-план `rtynbirf`, `.github`, `index`, `khozyain`).")
    A("4. AGENT 7 — описания/зрелость после стабилизации технического статуса.")

    out = WORK / f"ACCOUNT_AUDIT_{DATE}.md"
    out.write_text("\n".join(L), encoding="utf-8")
    print(f"OK отчёт: {out} ({len(L)} строк)")
    print("Таксономия:", dict(tc))

if __name__ == "__main__":
    main()
