#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""РЕВО-ПАСПОРТ АККАУНТА — движок самообновления профиля rtynbirf/rtynbirf.
Тянет живые факты аккаунта по публичному API, куёт revo-account.svg (68 плит мастеровских,
живые/архив, статистика), обновляет README между маркерами. Только stdlib — живёт в Actions."""
import json, math, os, re, urllib.request

try:
    ROSTER = json.loads(r'''[["index", 1, "ШВЕЙЦАРСКАЯ ШКОЛА"], ["singulyar", 1, "КАНДИНСКИЙ · КОМПОЗИЦИЯ"], ["edinyy-svod", 3, "КУПОЛ БРУНЕЛЛЕСКИ"], ["lean-canon", 4, "AGNES MARTIN"], ["ekonomika", 5, "МИНАРД · ПОТОК"], ["revo", 6, "БАУХАУС · АЛЬБЕРС"], ["polymath-core", 7, "ВИТРУВИЙ · ЧЕРТЁЖ"], ["cell65-host", 8, "КАЛДЕР · МОБИЛЬ"], ["ekspozicii", 9, "АР-ДЕКО"], ["github-doctrine", 10, "ПЕРВОПЕЧАТНИК"], ["rtynbirf", 11, "ФРИДРИХ · ПУТНИК"], ["rtynbirf.github.io", 12, "ХОКУСАЙ · ВОЛНА"], ["domovoy", 13, "ЭНСО · КИСТЬ"], ["combain-v2", 14, "КОММУТАТОР"], ["ruvson", 15, "ВАН ГОГ · ВИХРЬ"], ["uace", 16, "МОНДРИАН · БУГИ"], [".github", 17, "МОРИСС · РАППОРТ"], ["agryp", 18, "РАДАР-ГЛАЗ"], ["neutral-browser", 19, "МАГРИТТ · АРКАДА"], ["release-vault", 20, "ПИРАНЕЗИ · СВОДЫ"], ["H-PE11-PHOENIX", 21, "ФЕНИКС АР-НУВО"], ["POLYMATH-ATLAS-GESTALT-CANON", 22, "КАНОН ПРОПОРЦИЙ"], ["cell-rs", 23, "КЛАДКА RUST"], ["cell-swarm", 24, "ПОЛЛОК · РОЙ"], ["commons", 25, "КРУГЛЫЙ СТОЛ"], ["domovenok", 26, "ШАГАЛ · ПОЛЁТ"], ["domovoy-ritual", 27, "КЛИМТ · ЗОЛОТАЯ ФАЗА"], ["domovoy-tweaker", 28, "ВЕРСТАК"], ["github-runbook", 29, "ЧЕРТЁЖ-РУНБУК"], ["global-video-platforms-registry", 30, "КАРТА ЭФИРА"], ["karaoke-dream", 31, "СЦЕНА СОФИТОВ"], ["khozyain", 32, "ТЁРНЕР · ВИХРЬ"], ["singulyar-a0-audit", 32, "МАСТЕРСКАЯ ДОМА"], ["language-through-the-ages", 33, "ВАВИЛОН · СТРОКИ"], ["linguistic-code", 34, "СИНТАКС-ДРЕВО"], ["markitdown", 35, "ЛИНОТИП"], ["nous", 36, "МАЛЕВИЧ · БЕЛОЕ"], ["os-forge", 37, "КУЗНЯ"], ["polimat-hub", 38, "КЛЕЕ · ЛИНИЯ"], ["polimat-task174", 39, "БРУТАЛ · 174"], ["polymat-hive", 40, "УЛЕЙ"], ["polymath-atlas", 41, "ПОРТОЛАН · КАРТА"], ["polymath-atlas-v107", 42, "CELESTIAL CHART"], ["polymath-gen", 43, "ЛОЗА ГЕНАРАЦИЙ"], ["polymath-multiagent", 44, "ЛИСИЦКИЙ · КЛИН"], ["polymath-os", 45, "МАШИННАЯ МАНДАЛА"], ["polymath-stckg-core", 46, "ВАЗАРЕРИ · ТУННЕЛЬ"], ["polymath-tools-atlas", 47, "ДЮРЕР · ВИТРИНА"], ["red-thread-debt-audit", 48, "КРАСНАЯ НИТЬ"], ["rent-mechanism-q43", 49, "ДА ВИНЧИ · МЕХАНИЗМ"], ["repo-doctrine", 50, "СТЕЛА ЗАКОНА"], ["runtime-protocol", 51, "ОСЦИЛЛОГРАФ"], ["ruvson-lyrics", 52, "АРАБЕСКА СТРОК"], ["ruvson-rse2", 53, "НОТЫ-ЛЕНТЫ"], ["singulyar-llm", 54, "ПРОФИЛЬ-СОЗВЕЗДИЕ"], ["task-graph-propagator", 55, "ДРЕВО ЗАДАЧ"], ["uace-pml", 56, "ПЕРФОКАРТА"], ["uace-polymat", 57, "ТАТЛИН · БАШНЯ"], ["universal-agent", 58, "РУКА ЛЕОНАРДО"], ["voice-atlas-llm", 59, "АРФА ГОЛОСОВ"], ["web-evolution-1991-2026", 60, "РЕКА ВЕБА"], ["windows-chronicle", 61, "АРКАДА ЭПОХ"], ["yazyk-skvoz-epohi", 62, "КОЛОННА ПИСЬМЕН"], ["rumu", 63, "САРКОФАГ · УДЖАТ"], ["free-man", 64, "ПРОЁМ СВЕТА"], ["door-zero", 65, "ПУСТОЙ ПРОЁМ"], ["hologram", 66, "МЕРКЛ"], ["fond-host", 67, "НОВАЯ МАСТЕРСКАЯ"], ["lex-naturae", 69, "НОВАЯ МАСТЕРСКАЯ"], ["karta", 70, "МАСТЕРСКАЯ КАРТ"], ["kb", 71, "МАСТЕРСКАЯ ЗНАНИЙ"], ["code", 72, "МАСТЕРСКАЯ КОДА"], ["invariant-manifest", 73, "МАСТЕРСКАЯ ИНВАРИАНТОВ"]]''')  # [[имя, номер, школа], ...]
except Exception:
    ROSTER = []

MONO = "'Cascadia Mono', ui-monospace, Consolas, monospace"
SERIF = "Georgia, 'Times New Roman', serif"
REVO = "#D5281B"
NEUTRAL = dict(bg="#10243E", bg2="#1B3B5F", ink="#F3ECD9", gold="#D4AF37", gold2="#E8C868", dim="#8FA3BF")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def fetch_facts():
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN", "")
    out, page = [], 1
    while True:
        req = urllib.request.Request(
            f"https://api.github.com/users/rtynbirf/repos?per_page=100&page={page}",
            headers={"Accept": "application/vnd.github+json",
                     **({"Authorization": f"Bearer {tok}"} if tok else {}),
                     "User-Agent": "revo-account"})
        with urllib.request.urlopen(req, timeout=60) as r:
            batch = json.load(r)
        out.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    topics = {}
    for r in out:
        for t in r.get("topics") or []:
            topics[t] = topics.get(t, 0) + 1
    pushed = max((r.get("pushed_at") or "") for r in out) or ""
    return {"total": len(out), "living": sum(1 for r in out if not r.get("archived")),
            "archived": sum(1 for r in out if r.get("archived")),
            "topics": [t for t, _ in sorted(topics.items(), key=lambda kv: (-kv[1], kv[0]))[:4]],
            "last_push": pushed[:10],
            "archived_set": {r["name"] for r in out if r.get("archived")},
            "repos": [{"name": r.get("name") or "", "archived": bool(r.get("archived")),
                       "stars": int(r.get("stargazers_count") or 0), "language": r.get("language") or "",
                       "topics": r.get("topics") or [], "pushed_at": r.get("pushed_at") or ""}
                      for r in out]}


def render_account(f):
    """Единое лицо Универсума из живых данных GitHub; отдельные проекты остаются самостоятельными."""
    W, H = 1440, 560
    bg, bg2, ink, gold, gold2, dim = "#EFE6CF", "#F6EFDC", "#241C10", "#9A7B23", "#C9A227", "#6E6249"
    accent, blue = "#C43B27", "#284C63"
    repos = sorted(f.get("repos") or [], key=lambda r: (bool(r.get("archived")), -int(r.get("stars") or 0), str(r.get("name") or "")))
    total, living, archived = f.get("total", len(repos)), f.get("living", 0), f.get("archived", 0)
    e = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
    e.append('<title>Полимат-Универсум — единое смысловое ядро, множество самостоятельных миров</title>')
    e.append('<metadata>ORNAMENTAL MYTHO-REALISM · UNIVERSUM-FACE-2027.01 · REVE=РЕВО</metadata>')
    e.append(f'<defs><radialGradient id="paper" cx="0.52" cy="0.42" r="0.9"><stop offset="0" stop-color="{bg2}"/><stop offset="1" stop-color="{bg}"/></radialGradient>')
    e.append(f'<pattern id="engrave" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V7" stroke="{gold}" stroke-width="0.45" opacity="0.32"/></pattern></defs>')
    e.append(f'<rect width="{W}" height="{H}" fill="url(#paper)"/>')
    # Геометрическая решётка и двойная гравюрная кайма — общий визуальный закон.
    e.append(f'<g stroke="{gold}" stroke-width="0.45" opacity="0.16">')
    for x in range(48, W, 48): e.append(f'<path d="M{x} 18V{H-18}"/>')
    for y in range(48, H, 48): e.append(f'<path d="M18 {y}H{W-18}"/>')
    e.append('</g>')
    e.append(f'<rect x="14" y="14" width="{W-28}" height="{H-28}" fill="none" stroke="{gold}" stroke-width="1.7"/>')
    e.append(f'<rect x="22" y="22" width="{W-44}" height="{H-44}" fill="none" stroke="{gold2}" stroke-width="0.65"/>')
    for x,y,sx,sy in ((22,22,1,1),(W-22,22,-1,1),(22,H-22,1,-1),(W-22,H-22,-1,-1)):
        e.append(f'<path d="M{x} {y+sy*24}V{y}H{x+sx*24} M{x+sx*7} {y+sy*17}V{y+sy*7}H{x+sx*17}" fill="none" stroke="{accent}" stroke-width="1.5"/>')
    # Левая смысловая ось.
    e.append(f'<text x="66" y="68" font-family="{MONO}" font-size="11" fill="{gold}" letter-spacing="3.5">ORNAMENTAL MYTHO-REALISM · КАРТА ПОЛИМАТ-УНИВЕРСУМА</text>')
    e.append(f'<text x="66" y="145" font-family="{SERIF}" font-size="48" fill="{ink}" letter-spacing="2.5">ПОЛИМАТ-УНИВЕРСУМ</text>')
    e.append(f'<path d="M66 166H700" stroke="{gold}" stroke-width="1.2"/>')
    e.append(f'<text x="66" y="205" font-family="{SERIF}" font-size="25" fill="{accent}" letter-spacing="1.2">ОДНО — НЕ ИСКЛЮЧАЕТ ДРУГОЕ</text>')
    e.append(f'<text x="66" y="239" font-family="{MONO}" font-size="12" fill="{dim}" letter-spacing="1.0">ЕДИНОЕ СМЫСЛОВОЕ ЯДРО · МНОЖЕСТВО САМОСТОЯТЕЛЬНЫХ МИРОВ</text>')
    e.append(f'<text x="66" y="272" font-family="{MONO}" font-size="11" fill="{dim}">ЧЕЛОВЕК · PID 1 — ЗАДАЁТ СМЫСЛ, ГРАНИЦЫ И ВЫБОР</text>')
    e.append(f'<text x="66" y="295" font-family="{MONO}" font-size="11" fill="{dim}">ПОЛИМАТ + МУЛЬТИАГЕНТ — ИССЛЕДУЕТ, СОЗДАЁТ, СОЕДИНЯЕТ, ПРОВЕРЯЕТ</text>')
    # Живые числа — только из GitHub API.
    stats = [("РЕПОЗИТОРИИ", total), ("АКТИВНЫЕ", living), ("АРХИВ", archived)]
    for i,(label,value) in enumerate(stats):
        x=112+i*178
        e.append(f'<g transform="translate({x},378)"><circle r="34" fill="url(#engrave)" stroke="{gold}" stroke-width="1.4"/><circle r="28" fill="none" stroke="{gold2}" stroke-width="0.6"/>')
        e.append(f'<text y="5" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{ink}">{value}</text>')
        e.append(f'<text y="54" text-anchor="middle" font-family="{MONO}" font-size="8.5" fill="{dim}" letter-spacing="1.1">{label}</text></g>')
    # Темы аккаунта — реальные topics, не декоративные выдумки.
    tx=66
    for topic in (f.get("topics") or [])[:5]:
        label=str(topic).upper()
        width=min(170,max(72,len(label)*7+22))
        e.append(f'<path d="M{tx} 468l8 -6h{width-16}l8 6v20l-8 6h-{width-16}l-8 -6z" fill="none" stroke="{gold2}" stroke-width="0.9"/>')
        e.append(f'<text x="{tx+width/2}" y="482" text-anchor="middle" font-family="{MONO}" font-size="9" fill="{ink}">{esc(label)}</text>')
        tx+=width+10
        if tx>680: break
    e.append(f'<text x="66" y="528" font-family="{MONO}" font-size="9.5" fill="{dim}" letter-spacing="1.4">НАБЛЮДАЕМОЕ ОТДЕЛЕНО ОТ ГИПОТЕЗ · СВЯЗЬ ЧЕРЕЗ ПРОВЕРЯЕМЫЕ ОТНОШЕНИЯ</text>')
    # Правая часть — созвездие репозиториев: каждый узел самостоятельный, орбиты общие.
    cx,cy=1050,286
    e.append(f'<g fill="none" stroke="{gold}" stroke-width="0.85" opacity="0.68">')
    for rx,ry,rot in ((115,78,-18),(178,126,22),(242,174,-12)):
        e.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({rot} {cx} {cy})"/>')
    e.append(f'<circle cx="{cx}" cy="{cy}" r="88" stroke="{gold2}" stroke-width="0.65" stroke-dasharray="2 5"/>')
    e.append('</g>')
    # Лучи и розетка смыслового ядра.
    e.append(f'<g transform="translate({cx},{cy})" stroke="{gold2}" fill="none" opacity="0.85">')
    for angle in range(0,360,15):
        e.append(f'<path d="M0 -78V-91" stroke-width="0.8" transform="rotate({angle})"/>')
    e.append(f'<circle r="67" fill="{blue}" stroke="{gold}" stroke-width="2"/>')
    e.append(f'<circle r="59" stroke="{gold2}" stroke-width="0.65"/>')
    e.append(f'<circle r="49" stroke="{gold2}" stroke-width="0.45" stroke-dasharray="2 4"/>')
    e.append('</g>')
    e.append(f'<text x="{cx}" y="{cy-10}" text-anchor="middle" font-family="{MONO}" font-size="10" fill="#F3ECD9" letter-spacing="1.5">SEMANTIC CORE</text>')
    e.append(f'<text x="{cx}" y="{cy+12}" text-anchor="middle" font-family="{SERIF}" font-size="17" fill="#F3ECD9">СМЫСЛ</text>')
    e.append(f'<text x="{cx}" y="{cy+31}" text-anchor="middle" font-family="{MONO}" font-size="7.5" fill="#E8C868">ПРОВЕРЯЕМОЕ ЯДРО</text>')
    e.append(f'<text x="{cx}" y="52" text-anchor="middle" font-family="{MONO}" font-size="10" fill="{accent}" letter-spacing="2">ЧЕЛОВЕК · PID 1</text>')
    e.append(f'<text x="{cx}" y="518" text-anchor="middle" font-family="{MONO}" font-size="9" fill="{dim}" letter-spacing="1.3">ЯЗЫК · ПАМЯТЬ · СВИДЕТЕЛЬСТВО · АГЕНТЫ · СРЕДА</text>')
    # Узлы всех доступных репозиториев распределяются по трём независимым орбитам.
    radii=[115,178,242]
    counts=[(len(repos)+2)//3,(len(repos)+1)//3,len(repos)//3]
    seen=[0,0,0]
    for i,repo in enumerate(repos):
        ring=i%3
        slot=seen[ring]; seen[ring]+=1
        angle=(2*math.pi*slot/max(1,counts[ring])) + ring*0.11
        rot=[0.78,0.70,0.62][ring]
        x=cx+math.cos(angle)*radii[ring]
        y=cy+math.sin(angle)*radii[ring]*rot
        archived_flag=bool(repo.get("archived"))
        stars=max(0,int(repo.get("stars") or 0))
        radius=2.4+min(2.4,math.log1p(stars)*0.55)
        color=dim if archived_flag else (accent if stars>=3 else gold2)
        opacity="0.35" if archived_flag else "0.95"
        e.append(f'<g><title>{esc(str(repo.get("name") or ""))} · {"архив" if archived_flag else "активен"} · stars {stars}</title>')
        e.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius:.2f}" fill="{color}" stroke="{ink}" stroke-width="0.45" opacity="{opacity}"/>')
        e.append('</g>')
    # Подписи восьми опорных проектов — отдельные миры, не шаблонные копии.
    featured=sorted(repos,key=lambda r:(-int(r.get("stars") or 0),str(r.get("pushed_at") or ""),str(r.get("name") or "")))[:8]
    fy=90
    for repo in featured:
        nm=str(repo.get("name") or "")
        e.append(f'<text x="1330" y="{fy}" text-anchor="end" font-family="{MONO}" font-size="8.5" fill="{dim}">{esc(nm[:24])}</text>')
        fy+=15
    e.append(f'<text x="{cx}" y="552" text-anchor="middle" font-family="{MONO}" font-size="8" fill="{gold}" letter-spacing="2">REVE = РЕВО · {esc(str(f.get("last_push") or ""))}</text>')
    e.append('</svg>')
    return "".join(e)


def patch_readme(md, f):
    block = ("<!--ФОРЖ:АККАУНТ:НАЧАЛО-->\n"
             '<div align="center">\n'
             '  <img src="revo-account.svg" width="100%" alt="Карта Полимат-Универсума: смысловое ядро и самостоятельные миры репозиториев" />\n'
             "</div>\n\n"
             "| РЕПО | АКТИВНЫЕ | АРХИВ | ОБНОВЛЕНО |\n|---:|---:|---:|---|\n"
             f'| {f["total"]} | {f["living"]} | {f["archived"]} | {f["last_push"]} |\n'
             "<!--ФОРЖ:АККАУНТ:КОНЕЦ-->")
    if "<!--ФОРЖ:АККАУНТ:НАЧАЛО-->" in md:
        return re.sub(r"<!--ФОРЖ:АККАУНТ:НАЧАЛО-->.*?<!--ФОРЖ:АККАУНТ:КОНЕЦ-->", block.replace("\\", "\\\\"), md, flags=re.S)
    if "<!--ФОРЖ:ПАСПОРТ:КОНЕЦ-->" in md:
        return md.replace("<!--ФОРЖ:ПАСПОРТ:КОНЕЦ-->", "<!--ФОРЖ:ПАСПОРТ:КОНЕЦ-->\n\n" + block, 1)
    if "<!--ФОРЖ:МУЗА:КОНЕЦ-->" in md:
        return md.replace("<!--ФОРЖ:МУЗА:КОНЕЦ-->", "<!--ФОРЖ:МУЗА:КОНЕЦ-->\n\n" + block, 1)
    i = md.find("</div>")
    if i != -1 and md.find("<div") != -1 and i - md.find("<div") < 600:
        return md[:i + 6] + "\n\n" + block + md[i + 6:]
    return block + "\n\n" + md


if __name__ == "__main__":
    f = fetch_facts()
    os.makedirs("assets", exist_ok=True)
    artwork = render_account(f)
    open("revo-account.svg", "w", encoding="utf-8").write(artwork)
    open("assets/universum-portal.svg", "w", encoding="utf-8").write(artwork)
    if os.path.exists("README.md"):
        md = open("README.md", encoding="utf-8").read()
        open("README.md", "w", encoding="utf-8").write(patch_readme(md, f))
    print(f"РЕВО-ПАСПОРТ АККАУНТА: репо {f['total']}, живых {f['living']}, обновлено {f['last_push']}")
