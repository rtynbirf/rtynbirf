#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AGENT 0 (Account Remediation, Issue #26): полный read-only инвентаризационный аудит.

Уровень 1: все репозитории аккаунта (архивные отдельно).
Уровень 2: все открытые PR (поиск) — базовые данные.
Уровень 3: глубокий проход по каждому PR — mergeable/ahead/behind, файлы,
           CI-проверки на точном HEAD SHA (check-runs + combined status).
Уровень 4: классификация по таксономии карты:
           READY_FOR_REVIEW / NEEDS_REBASE / BLOCKED_CI / DEPENDENCY_STACK /
           POSSIBLE_DUPLICATE / SUPERSEDED_CANDIDATE / NEEDS_HUMAN_DECISION.
Уровень 5: открытые issues по репо + отслеживающие.

Кэш: audit_cache/*.json (перепрогон дозаполняет, не дублирует звонки).
Вывод: docs/ACCOUNT_AUDIT_<date>.md + docs/data/ACCOUNT_AUDIT_<date>.json
Запуск: python3 scripts/account_pr_audit.py [--deep N]
"""
import json
import sys
import time
import urllib.request
import urllib.error
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

TOKEN = None  # задаётся через env GITHUB_TOKEN
API = "https://api.github.com"
CACHE = Path(__file__).resolve().parent.parent / ".audit_cache"  # рантайм-кэш API, не коммитится
CACHE.mkdir(parents=True, exist_ok=True)

def api(url, retries=5):
    """GET с токеном, ретраями на rate-limit и кэшем по URL."""
    key = CACHE / (url.replace(API, "").replace("/", "_").replace("?", "Q").replace(":", "")[:180] + ".json")
    if key.exists() and key.stat().st_size > 2:
        try:
            return json.loads(key.read_text(encoding="utf-8")), None
        except Exception:
            pass
    for i in range(retries):
        req = urllib.request.Request(url)
        req.add_header("Authorization", f"Bearer {TOKEN}")
        req.add_header("Accept", "application/vnd.github+json")
        req.add_header("User-Agent", "account-remediation-audit")
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                data = json.loads(r.read().decode("utf-8"))
                key.write_text(json.dumps(data), encoding="utf-8")
                return data, None
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                reset = e.headers.get("X-RateLimit-Reset")
                wait = min(60, int(reset) - int(time.time()) + 2) if reset else 30 * (i + 1)
                print(f"  rate-limit, пауза {wait} c", file=sys.stderr)
                time.sleep(max(wait, 2))
                continue
            if e.code == 404:
                return None, "404"
            if e.code in (422, 409):
                return None, str(e.code)
            time.sleep(5 * (i + 1))
        except Exception as e:
            time.sleep(5 * (i + 1))
    return None, "fail"

def paged(url, pages=6):
    out = []
    for p in range(1, pages + 1):
        sep = "&" if "?" in url else "?"
        d, err = api(f"{url}{sep}page={p}&per_page=100")
        if not d:
            break
        out.extend(d)
        if len(d) < 100:
            break
    return out

# ----------------------------------------------------------- уровни 1–2
def level_repos():
    repos, _ = api(f"{API}/users/rtynbirf/repos?per_page=100&sort=full_name", retries=2)
    repos2, _ = api(f"{API}/users/rtynbirf/repos?per_page=100&sort=full_name&page=2", retries=2)
    if repos2:
        seen = {r["full_name"] for r in repos}
        repos += [r for r in repos2 if r["full_name"] not in seen]
    return repos

def level_prs():
    prs = []
    for p in range(1, 8):
        d, _ = api(f"{API}/search/issues?q=user%3Artynbirf+is%3Apr+state%3Aopen&per_page=100&page={p}")
        if not d or not d.get("items"):
            break
        prs.extend(d["items"])
        if len(d["items"]) < 100:
            break
    return prs

# ----------------------------------------------------------- уровень 3
def pr_deep(job):
    owner_repo, num = job
    rep = f"{API}/repos/{owner_repo}"
    pr, _ = api(f"{rep}/pulls/{num}")
    if not pr:
        return {"pr": f"{owner_repo}#{num}", "error": "fetch"}
    head_sha = pr["head"]["sha"]
    base_ref = pr["base"]["ref"]
    files, _ = api(f"{rep}/pulls/{num}/files?per_page=100")
    files = files or []
    changed = [f["filename"] for f in files[:100]]
    truncated = len(files) == 100
    checks, _ = api(f"{rep}/commits/{head_sha}/check-runs?per_page=100")
    checks = (checks or {}).get("check_runs", [])
    status, _ = api(f"{rep}/commits/{head_sha}/status")
    ahead = behind = None
    cmp_, _ = api(f"{rep}/compare/{base_ref}...{pr['head']['ref']}" if False else
                  f"{rep}/compare/{base_ref}...{pr['head']['sha']}")
    if cmp_ and "ahead_by" in cmp_:
        ahead, behind = cmp_.get("ahead_by"), cmp_.get("behind_by")
    concl = [c["conclusion"] for c in checks]
    ci = {
        "check_runs": len(concl),
        "pass": concl.count("success"),
        "fail": concl.count("failure") + concl.count("timed_out") + concl.count("startup_failure"),
        "pending": concl.count("pending") + concl.count("queued") + concl.count("in_progress") + concl.count("neutral"),
        "status_state": (status or {}).get("state", "none"),
    }
    urls = [c.get("html_url") for c in checks[:3] if c.get("html_url")]
    return {
        "pr": f"{owner_repo}#{num}", "repo": owner_repo, "num": num,
        "title": pr["title"], "draft": pr.get("draft", False),
        "author": (pr.get("user") or {}).get("login"),
        "created": pr["created_at"][:10], "updated": pr["updated_at"][:10],
        "base": pr["base"]["ref"], "head_ref": pr["head"]["ref"],
        "head_sha": head_sha[:12], "mergeable": pr.get("mergeable"),
        "mergeable_state": pr.get("mergeable_state"),
        "files_n": len(changed) + (0 if not truncated else 100),
        "files_truncated": truncated, "files_sample": changed[:12],
        "additions": sum(f.get("additions", 0) for f in files),
        "deletions": sum(f.get("deletions", 0) for f in files),
        "ci": ci, "ci_urls": urls, "ahead": ahead, "behind": behind,
    }

# ----------------------------------------------------------- уровень 4
KNOWN_STACKS = {
    "singulyar": ["243", "244", "246", "248", "249", "250", "251"],  # SUCP (по карте AGENT 5)
}
KNOWN_SUPERSEDED = {"genesis-v05#181": "заменён #182 (сам закрыт)"}

def classify(d, all_in_repo):
    tags, next_action = [], ""
    ci = d.get("ci") or {}
    if d["pr"] in KNOWN_SUPERSEDED:
        tags.append("SUPERSEDED_CANDIDATE")
    base_ref = d.get("base", "")
    if any(base_ref.startswith(f"agent/") and base_ref != "main" for _ in [0]) and d.get("base") not in ("main", "master"):
        if d.get("base", "").startswith("agent/"):
            tags.append("DEPENDENCY_STACK")
    if ci.get("fail", 0) > 0:
        tags.append("BLOCKED_CI")
    if (d.get("behind") or 0) > 0 or d.get("mergeable_state") == "dirty":
        tags.append("NEEDS_REBASE")
    if d.get("mergeable") is False:
        tags.append("NEEDS_REBASE")
    if d.get("draft"):
        tags.append("NEEDS_HUMAN_DECISION")
    # дубликаты: тот же репо, пересечение файлов
    dup = []
    for other in all_in_repo:
        if other["pr"] == d["pr"]:
            continue
        a, b = set(d.get("files_sample", [])), set(other.get("files_sample", []))
        if a and b and len(a & b) / len(a | b) >= 0.6:
            dup.append(other["pr"])
    if dup:
        tags.append("POSSIBLE_DUPLICATE")
        d["dup_with"] = dup[:4]
    if not tags and ci.get("check_runs", 0) == 0:
        tags = ["NEEDS_HUMAN_DECISION"]
        next_action = "нет CI-проверок на HEAD — запустить/назначить"
    if not tags:
        tags = ["READY_FOR_REVIEW"]
        next_action = "ревью и human-приёмка"
    return tags, next_action

def next_action_for(tags, d):
    if "BLOCKED_CI" in tags:
        return "чинить CI в минимальном PR, не ронять зависимые"
    if "NEEDS_REBASE" in tags:
        return "rebase на текущий base после settling зависимостей"
    if "DEPENDENCY_STACK" in tags:
        return "ждать закрытия базовой ветки стека, не вливать отдельно"
    if "POSSIBLE_DUPLICATE" in tags:
        return "сверить уникальное поведение, рекомендовать supersession human-у"
    if "SUPERSEDED_CANDIDATE" in tags:
        return "перенести уникальное поведение, human закрывает"
    if "NEEDS_HUMAN_DECISION" in tags:
        return "решение владельца (draft/статус/архив)"
    return "ревью и human-приёмка"

def main():
    global TOKEN
    import os
    TOKEN = os.environ.get("GITHUB_TOKEN")
    deep_n = int(sys.argv[sys.argv.index("--deep") + 1]) if "--deep" in sys.argv else 10 ** 9
    date = "2026-12-20"

    repos = level_repos()
    active = [r for r in repos if not r.get("archived")]
    archived = [r for r in repos if r.get("archived")]
    print(f"репозиториев: {len(repos)} (активных {len(active)}, архивных {len(archived)})", file=sys.stderr)

    prs_search = level_prs()
    print(f"открытых PR: {len(prs_search)}", file=sys.stderr)

    jobs = []
    for p in prs_search:
        repo_url = p.get("repository_url", "")
        owner_repo = "/".join(repo_url.split("/repos/")[-1].split("/")) if repo_url else None
        if not owner_repo or "pull_request" not in p:
            continue
        jobs.append((owner_repo, p["number"], p))
    jobs.sort(key=lambda j: j[2]["updated_at"], reverse=True)
    deep = jobs[:deep_n]

    results = {}
    with ThreadPoolExecutor(max_workers=8) as ex:
        for i, d in enumerate(ex.map(lambda k: pr_deep(k[:2]), deep), 1):
            if "error" not in d:
                results[d["pr"]] = d
            if i % 25 == 0:
                print(f"  deep {i}/{len(deep)}", file=sys.stderr)

    # группировка по репо для детекции дубликатов
    by_repo = {}
    for d in results.values():
        by_repo.setdefault(d["repo"], []).append(d)
    for d in results.values():
        tags, _ = classify(d, by_repo.get(d["repo"], []))
        d["tags"] = tags
        d["next_action"] = next_action_for(tags, d)

    # репо с базовыми PR (без deep)
    for j in jobs:
        key = f"{j[0]}#{j[1]}"
        if key not in results:
            p = j[2]
            results[key] = {
                "pr": key, "repo": j[0], "num": j[1], "title": p["title"],
                "draft": p.get("draft", False), "author": (p.get("user") or {}).get("login"),
                "created": p["created_at"][:10], "updated": p["updated_at"][:10],
                "tags": ["NEEDS_HUMAN_DECISION"], "next_action": "глубокий проход очередью (уровень 3)",
                "deep": False,
            }

    issues_by_repo = {}
    for r in active:
        n = r.get("open_issues_count", 0)
        if n:
            issues_by_repo[r["full_name"]] = n

    snapshot = {
        "date": date, "repos_total": len(repos), "repos_active": len(active),
        "repos_archived": len(archived), "prs_open": len(results),
        "prs_deep": len(deep), "issues_by_repo": issues_by_repo,
        "repos": [{k: r.get(k) for k in ("name", "description", "default_branch", "archived",
                                          "pushed_at", "open_issues_count", "license", "fork", "language")}
                  for r in repos],
        "prs": list(results.values()),
    }
    out_json = Path(__file__).resolve().parent.parent / "docs" / "data" / f"ACCOUNT_AUDIT_{date}.json"
    out_json.write_text(json.dumps(snapshot, ensure_ascii=False), encoding="utf-8")
    print(f"OK: {len(results)} PR ({len(deep)} deep) -> {out_json}", file=sys.stderr)

if __name__ == "__main__":
    main()
