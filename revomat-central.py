#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""РЁВО-АВТОМАТ ЦЕНТРАЛЬНЫЙ · revomat-central.py · конечный автомат НАД ФЛОТОМ.
Пролёт всех 75 реп через API: каждая получает состояние конечного автомата:
  МУЗЕЙ (архив: только СВЕРКА, чтение) · ЗДРАВИЕ (гейты чисты) · ДРЕЙФ→КУЗНЯ
  (дефекты канона: паспорт/движок без маркера — перековка на месте, без self-healing
  выдумок: одно лекарство — движок канона).
Пишет доказательство работы: automaton-state.json (флот) + блок ФОРЖ:АВТОМАТ в README
профиля. Лекарство требует токен с write (env GH_TOKEN); без него — только СВЕРКА.
Только stdlib."""
import base64, json, os, re, subprocess, sys, time
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))

CANON = "ORNAMENTAL MYTHO-REALISM"
FACE_VERSION = "UNIVERSUM-FACE-2027.01"
REVO_PAT = os.environ.get("REVO_PAT", "")
TOK = REVO_PAT or os.environ.get("GH_TOKEN", "")
A = "https://api.github.com"
PROFILE = "rtynbirf/rtynbirf"
# release-canon 2026-11-29: инвентарь грузится в load_fleet() ниже — прежде здесь был
# жёсткий путь песочницы, и в Actions цикл падал FileNotFoundError до СВЕРКИ.


def api(method, url, payload=None, timeout=180):
    cmd = ["curl", "-sS", "--max-time", "60", "-X", method, url, "-H", "Accept: application/vnd.github+json"]
    if TOK:
        cmd += ["-H", f"Authorization: Bearer {TOK}"]
    data = None
    if payload is not None:
        cmd += ["-H", "Content-Type: application/json", "--data-binary", "@-"]
        data = json.dumps(payload, ensure_ascii=False)
    r = subprocess.run(cmd, input=data, capture_output=True, text=True, timeout=timeout)
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"_raw": r.stdout[:150]}


def raw_text(name, path, br):
    r = subprocess.run(["curl", "-f", "-sS", "-L", "--max-time", "45",
                        f"https://raw.githubusercontent.com/rtynbirf/{name}/{br}/{path}"],
                       capture_output=True, text=True, timeout=60)
    return r.stdout if r.returncode == 0 else ""


def raw_ok(name, path, br):
    r = subprocess.run(["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}", "-L", "--max-time", "45",
                        f"https://raw.githubusercontent.com/rtynbirf/{name}/{br}/{path}"],
                       capture_output=True, text=True, timeout=60)
    return r.stdout.strip() == "200"


def load_fleet():
    """release-canon 2026-11-29: инвентарь из файлов песочницы, при их отсутствии — GitHub API
    ( прежде цикл падал FileNotFoundError в Actions: файлы r19/r15 не входят в checkout)."""
    def load_json(p):
        try:
            return json.load(open(p))
        except Exception:
            return None
    inv = load_json("./r19_inventory.json") or {}
    man_l = load_json("./r15_manifest.json") or []
    if not inv.get("live"):
        live, arch, page = [], [], 1
        while page <= 10:
            rows = api("GET", f"{A}/user/repos?per_page=100&page={page}") or []
            if not isinstance(rows, list):
                break
            for r in rows:
                (arch if r.get("archived") else live).append(r["name"])
            if len(rows) < 100:
                break
            page += 1
        inv = {"live": live, "archived": arch}
    man = {it["n"]: it for it in man_l if isinstance(it, dict) and "n" in it}
    names = sorted(set(inv["live"] + inv["archived"]))
    num_of = {n: (man.get(n, {}).get("num") or 100 + names.index(n)) for n in names}
    return inv, man, names, num_of


def count_releases(name):
    """release-canon 2026-11-29: РЕЛИЗОВ = измерение, не константа CFG."""
    n, page = 0, 1
    while page <= 10:
        rows = api("GET", f"{A}/repos/rtynbirf/{name}/releases?per_page=100&page={page}") or []
        if not isinstance(rows, list):
            break
        n += len(rows)
        if len(rows) < 100:
            break
        page += 1
    return n


INV, MAN, NAMES, NUM_OF = load_fleet()


def check_repo(name):
    """СВЕРКА одного тела флота → dict состояния. Только чтение."""
    g = api("GET", f"{A}/repos/rtynbirf/{name}")
    if "default_branch" not in g:
        return {"репа": name, "состояние": "ПЕПЕЛ", "дефекты": ["репа недоступна"], "номер": NUM_OF[name]}
    br = g["default_branch"]
    archived = g.get("archived", False)
    rd = api("GET", f"{A}/repos/rtynbirf/{name}/readme?ref={br}")
    md = base64.b64decode(rd["content"]).decode("utf-8", "ignore") if rd.get("content") else ""
    links = sorted({p.split("#")[0].split("?")[0] for p in re.findall(r'(?:src|href)="([^"]+)"', md)
                    if not p.startswith(("http", "data:", "#", "mailto:")) and p.split("#")[0].strip()})
    passport = raw_text(name, "revo-page.svg", br)
    engine = raw_text(name, "revo_autopilot.py", br)
    with ThreadPoolExecutor(6) as ex:
        link_ok = list(ex.map(lambda p: raw_ok(name, p, br), links[:14]))
    g1 = CANON in passport and FACE_VERSION in passport
    g2 = raw_ok(name, "banner.png", br) or raw_ok(name, "revo-page.svg", br)
    g3 = all(link_ok)
    g4 = bool(engine) and CANON in engine and FACE_VERSION in engine
    defects = []
    if not g1: defects.append("G1_паспорт_без_канона")
    if not g2: defects.append("G2_баннер_недоступен")
    if not g3: defects.append("G3_ссылки:" + ",".join(p for p, ok in zip(links[:14], link_ok) if not ok)[:120])
    if not g4: defects.append("G4_движок_без_канона")
    state = "МУЗЕЙ" if archived else ("ЗДРАВИЕ" if not defects else "ДРЕЙФ")
    return {"репа": name, "номер": NUM_OF[name], "ветка": br, "состояние": state,
            "дефекты": defects, "ссылок_проверено": len(links[:14]),
            "архив": archived}


def canonize_newborn(name):
    """Авто-канонизация новорождённых (класс Н-15): тело без релиза получает тег v0.1.0
    на HEAD и GitHub-release. Не чинит музей: архивные и недоступные — пропуск."""
    if not REVO_PAT:
        return "нет REVO_PAT — канонизация не применена"
    if count_releases(name) > 0:
        return "канон есть"
    g = api("GET", f"{A}/repos/rtynbirf/{name}")
    if "default_branch" not in g or g.get("archived"):
        return "пропуск (музей/недоступно)"
    br = g["default_branch"]
    ref = api("GET", f"{A}/repos/rtynbirf/{name}/git/ref/heads/{br}")
    head = (ref.get("object") or {}).get("sha")
    if not head:
        return "HEAD не получен"
    tag = api("POST", f"{A}/repos/rtynbirf/{name}/git/refs",
              {"ref": "refs/tags/v0.1.0", "sha": head})
    if "ref" not in tag and "already exists" not in str(tag):
        return f"тег не создан: {str(tag)[:100]}"
    rel = api("POST", f"{A}/repos/rtynbirf/{name}/releases",
              {"tag_name": "v0.1.0", "name": "v0.1.0 — newborn canon",
               "body": f"Авто-канонизация новорождённого (класс Н-15). Тело: {name}.",
               "draft": False, "prerelease": False})
    return "канонизировано ✓" if "id" in rel else f"релиз не создан: {str(rel)[:100]}"


def heal_repo(name, defect_report):
    """КУЗНЯ: одно предопределённое лекарство — перековка паспорта движком канона.
    Только живые репы и только дефекты G1/G4 (контент паспорта)."""
    if not REVO_PAT:
        return "нет REVO_PAT — межрепозиторная запись не применена"
    if not any(d.startswith(("G1", "G4")) for d in defect_report["дефекты"]):
        return "лекарство не показано (дефекты не паспортные)"
    eng_src = raw_text(name, "revo_autopilot.py", defect_report["ветка"])
    m = re.search(r"json[.]loads[(]r'''(.*?)'''[)]", eng_src, re.S)
    g = api("GET", f"{A}/repos/rtynbirf/{name}")
    br = g.get("default_branch") or defect_report.get("ветка")
    if not br:
        return "ветка по умолчанию не найдена"
    if m:
        try:
            cfg = json.loads(m.group(1))
        except Exception as ex:
            return f"CFG бит: {ex}"
    elif eng_src.strip():
        return "CFG локального движка не распознан — локальные наработки сохранены"
    else:
        cfg = {"name": name, "num": NUM_OF.get(name, 0), "school": "САМОСТОЯТЕЛЬНЫЙ МИР",
               "desc": g.get("description") or f"{name} · самостоятельный мир Универсума",
               "topics": g.get("topics") or [], "releases": 0,
               "palette": {"bg": "#EFE6CF", "bg2": "#F6EFDC", "ink": "#241C10",
                           "gold": "#9A7B23", "gold2": "#C9A227", "dim": "#6E6249",
                           "accent": "#C43B27"}}
    template_path = os.path.join(os.path.dirname(os.path.realpath(__file__)), "revo_autopilot.py")
    try:
        engine_out = eng_src if eng_src.strip() else open(template_path, encoding="utf-8").read()
        if not eng_src.strip():
            engine_out = re.sub(
                r"CFG = json[.]loads[(]r'''(.*?)'''[)]",
                "CFG = json.loads(r'''" + json.dumps(cfg, ensure_ascii=False) + "''')",
                engine_out, count=1, flags=re.S)
        if FACE_VERSION not in engine_out:
            canon_line = 'CANON = "ORNAMENTAL MYTHO-REALISM"'
            if canon_line not in engine_out:
                return "канон в локальном движке не распознан — сохранён без перезаписи"
            engine_out = engine_out.replace(canon_line, canon_line + '\nFACE_VERSION = "' + FACE_VERSION + '"', 1)
            svg_anchor = """    e = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']"""
            if svg_anchor not in engine_out:
                return "SVG-точка расширения не найдена — локальный движок сохранён"
            metadata_line = """    e.append(f'<metadata>{CANON} · {FACE_VERSION} · REVE=РЕВО</metadata>')"""
            engine_out = engine_out.replace(svg_anchor, svg_anchor + "\n" + metadata_line, 1)
            orbit_anchor = """    # медальон-человек=миф
    e.append(myth_figure(pal, 738, 234, 100))"""
            orbit_block = """    # Общее смысловое ядро: орбиты связывают, но не унифицируют самостоятельные миры.
    e.append(f'<g transform="translate(738,234)" fill="none" stroke="{gold2}" opacity="0.62">')
    e.append('<ellipse rx="128" ry="48" transform="rotate(-28)" stroke-width="1.0"/>')
    e.append('<ellipse rx="128" ry="48" transform="rotate(32)" stroke-width="0.8"/>')
    e.append('<ellipse rx="112" ry="78" transform="rotate(90)" stroke-width="0.55" stroke-dasharray="3 5"/>')
    e.append('</g>')
    e.append(f'<text x="738" y="112" text-anchor="middle" font-family="{MONO}" font-size="8.5" fill="{gold}" letter-spacing="2">ЕДИНОЕ СМЫСЛОВОЕ ЯДРО</text>')
    # медальон-человек=миф
    e.append(myth_figure(pal, 738, 234, 100))"""
            if orbit_anchor not in engine_out:
                return "орбитальная точка расширения не найдена — локальный движок сохранён"
            engine_out = engine_out.replace(orbit_anchor, orbit_block, 1)
        namespace = {"__name__": "__revo_template__"}
        exec(compile(engine_out, f"{name}/revo_autopilot.py", "exec"), namespace)
        namespace["CFG"] = cfg
    except Exception as ex:
        return f"канонический движок не загружен: {ex}"
    tree = api("GET", f"{A}/repos/rtynbirf/{name}/git/trees/{br}?recursive=1")
    paths = [e["path"] for e in tree.get("tree", []) if e.get("type") == "blob"]
    rr = subprocess.run(["curl", "-sS", "-H", f"Authorization: Bearer {TOK}",
                         f"{A}/repos/rtynbirf/{name}/commits?per_page=1"], capture_output=True, text=True)
    mm = re.search(r'[?&]page=([0-9]+)>; rel="last"', rr.stdout or "")
    n_commits = int(mm.group(1)) if mm else 1
    rd = api("GET", f"{A}/repos/rtynbirf/{name}/readme?ref={br}")
    readme = base64.b64decode(rd["content"]).decode("utf-8", "ignore") if rd.get("content") else ""
    facts = namespace["facts_from_paths"](paths, n_commits, (g.get("pushed_at") or "")[:10],
                                  int(g.get("size") or 0), readme, cfg.get("topics") or [],
                                  cfg.get("desc") or "", count_releases(name))
    page_svg = namespace["build_svg"](facts)
    was_arch = g.get("archived", False)
    if was_arch:
        api("PATCH", f"{A}/repos/rtynbirf/{name}", {"archived": False}); time.sleep(1.2)
    try:
        ref = api("GET", f"{A}/repos/rtynbirf/{name}/git/ref/heads/{br}")
        head = ref["object"]["sha"]
        cm = api("GET", f"{A}/repos/rtynbirf/{name}/git/commits/{head}")
        items = [{"path": "revo-page.svg", "mode": "100644", "type": "blob", "content": page_svg},
                 {"path": "revo_autopilot.py", "mode": "100644", "type": "blob", "content": engine_out}]
        tr = api("POST", f"{A}/repos/rtynbirf/{name}/git/trees", {"base_tree": cm["tree"]["sha"], "tree": items})
        if "sha" not in tr or tr["sha"] == cm["tree"]["sha"]:
            return "дерево без изменений"
        nc = api("POST", f"{A}/repos/rtynbirf/{name}/git/commits",
                 {"message": f"РЁВО-АВТОМАТ ЦЕНТРАЛЬНЫЙ: ДРЕЙФ→КУЗНЯ→ЗДРАВИЕ — паспорт перекован движком канона · ИЗДАНИЕ r20 · UNIVERSUM-FACE-2027.01 · {CANON}",
                  "tree": tr["sha"], "parents": [head]})
        pr = api("PATCH", f"{A}/repos/rtynbirf/{name}/git/refs/heads/{br}", {"sha": nc["sha"], "force": False})
        return "вылечено ✓" if "object" in pr else "пуш не прошёл"
    finally:
        if was_arch:
            time.sleep(1.2)
            api("PATCH", f"{A}/repos/rtynbirf/{name}", {"archived": True})


print("== ЦЕНТРАЛЬНЫЙ ПРОЛЁТ ФЛОТА:", len(NAMES), "реп ==")
with ThreadPoolExecutor(6) as ex:
    reports = list(ex.map(check_repo, NAMES))
for r in reports:
    if r["состояние"] == "ДРЕЙФ":
        res = heal_repo(r["репа"], r)
        r["кузня"] = res
        print(f"  ДРЕЙФ {r['репа']} → {res} · {r['дефекты']}")
canonized = 0
for r in reports:
    if r["состояние"] in ("ЗДРАВИЕ", "ДРЕЙФ") and not r.get("архив"):
        res = canonize_newborn(r["репа"])
        if res == "канонизировано ✓":
            canonized += 1
            r["канон"] = res
            print(f"  NEWBORN {r['репа']} → {res}")
counts = {}
for r in reports:
    counts[r["состояние"]] = counts.get(r["состояние"], 0) + 1
healed = sum(1 for r in reports if r.get("кузня") == "вылечено ✓")
doc = {"автомат": "РЁВО-АВТОМАТ ЦЕНТРАЛЬНЫЙ", "канон": CANON, "издание": "ИЗДАНИЕ r20 · UNIVERSUM-FACE-2027.01",
       "флот": len(NAMES), "состояния": counts, "вылечено": healed, "канонизировано": canonized,
       "тела": reports, "переход_цикла": f"ПЕПЕЛ→ПРОБУЖДЕНИЕ→СВЕРКА→(лечение {healed})→ЗДРАВИЕ",
       "обновлено": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
json.dump(doc, open("automaton-state.json", "w"), ensure_ascii=False, indent=1)
print("состояния флота:", counts, "· вылечено:", healed, "· канонизировано:", canonized)

# запись в профиль: state-файл + README-блок + движок центрального автомата + workflow
fleet_json = json.dumps(doc, ensure_ascii=False, indent=1)
d = api("GET", f"{A}/repos/{PROFILE}/readme")
if "content" not in d:
    print("README GET не отдал content:", {k: d.get(k) for k in ("message", "status") if k in d})
    raise SystemExit(1)
md = base64.b64decode(d["content"]).decode()
lenta = " · ".join(f"{k}:{v}" for k, v in counts.items())
block = (
    "<!--ФОРЖ:АВТОМАТ:НАЧАЛО-->\n"
    "<div align=\"center\">\n\n"
    f"**РЁВО-АВТОМАТ ЦЕНТРАЛЬНЫЙ** · конечный автомат над флотом · {CANON} · ИЗДАНИЕ r19\n\n"
    f"> ФЛОТ {len(NAMES)} → {lenta} · вылечено {healed} · канонизировано {canonized} · цикл: {doc['переход_цикла']}\n"
    f"> Доказательство работы: `automaton-state.json` (флот) и `automaton-state.json` в каждом живом теле — "
    f"лента переходов коммитится каждым циклом. Обход ежедневный (`revomat-central.yml`), "
    f"локальные автоматы — суточно в каждом теле (`revomat.yml`).\n\n"
    "</div>\n"
    "<!--ФОРЖ:АВТОМАТ:КОНЕЦ-->"
)
if "<!--ФОРЖ:АВТОМАТ:НАЧАЛО-->" in md:
    md = re.sub(r"<!--ФОРЖ:АВТОМАТ:НАЧАЛО-->.*?<!--ФОРЖ:АВТОМАТ:КОНЕЦ-->", block.replace("\\", "\\\\"), md, flags=re.S)
else:
    md = md.rstrip() + "\n\n" + block + "\n"

items = [{"path": "automaton-state.json", "mode": "100644", "type": "blob", "content": fleet_json},
         {"path": "README.md", "mode": "100644", "type": "blob", "content": md},
         {"path": "revomat-central.py", "mode": "100644", "type": "blob",
          "content": open(os.path.realpath(__file__), encoding="utf-8").read()}]
CENTRAL_YML = """name: РЁВО-АВТОМАТ ЦЕНТРАЛЬНЫЙ
# Ежедневная сверка и автоматическая перековка дрейфующих лиц по единому канону.
on:
  push:
    paths:
      - "revomat-central.py"
      - "revo_autopilot.py"
      - ".github/workflows/revomat-central.yml"
  schedule:
    - cron: "40 5 * * *" # ≥05:30 по ТЗ Н-13; шрам К-17: хвост ` * * *"` ломал YAML и откатывался движком канона — шаблон и файл чинены синхронно (49a33dc→)
  workflow_dispatch:
concurrency:
  group: revo-central-${{ github.ref }}
  cancel-in-progress: false
permissions:
  contents: write
jobs:
  central:
    runs-on: ubuntu-latest
    env:
      REVO_PAT: ${{ secrets.REVO_PAT }}
      GH_TOKEN: ${{ secrets.REVO_PAT || github.token }}
    steps:
      - uses: actions/checkout@v4
      - name: ПРОЛЁТ ФЛОТА → СВЕРКА/КУЗНЯ
        run: python3 revomat-central.py
"""
items.append({"path": ".github/workflows/revomat-central.yml", "mode": "100644", "type": "blob", "content": CENTRAL_YML})
ref = api("GET", f"{A}/repos/{PROFILE}/git/ref/heads/main")
head = ref["object"]["sha"]
cm = api("GET", f"{A}/repos/{PROFILE}/git/commits/{head}")
tr = api("POST", f"{A}/repos/{PROFILE}/git/trees", {"base_tree": cm["tree"]["sha"], "tree": items})
if "sha" in tr and tr["sha"] != cm["tree"]["sha"]:
    nc = api("POST", f"{A}/repos/{PROFILE}/git/commits",
             {"message": f"РЁВО-АВТОМАТ ЦЕНТРАЛЬНЫЙ: флот {len(NAMES)} — {lenta}; вылечено {healed} · канонизировано {canonized} · ИЗДАНИЕ r20 · UNIVERSUM-FACE-2027.01 · {CANON}",
              "tree": tr["sha"], "parents": [head]})
    pr = api("PATCH", f"{A}/repos/{PROFILE}/git/refs/heads/main", {"sha": nc["sha"], "force": False})
    print("коммит в профиль:", "✓ " + nc["sha"][:8] if "object" in pr else str(pr)[:120])
else:
    print("дерево без изменений или ошибка:", str(tr)[:120])
