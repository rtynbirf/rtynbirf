#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ПОРЯДОК-АВТОМАТ · ежедневный обход флота и самолечение · канон ORNAMENTAL MYTHO-REALISM.

Закон дома: КАРТИНКА = СМЫСЛ ТЕЛА · данные ≡ реальность · ни одного выдуманного числа.
Умеет сам (без человека):
  1) свип всех тел: .github/social-preview.png + README.md + платье (revo-page/repo-muse/divider)
  2) закон singulyar: ветки main нет — создать из default и назначить default=main
  3) нет social-preview → нарисовать канон-фолбэк (космос, золотая рамка, имя тела) и вписать
  4) нет README → посадить честный сид (имя, описание из API, топики, витрина)
  5) битая относительная ссылка README, цель найдена по имени → переписать путь
  6) лицо дома: блок ФОРЖ:ЛИЦО старше ПАСПОРТА; съедено — восстановить из ДОМ/ЛИЦО-КАНОН.md
  7) доказательство: order_state.json (факт-срез) + коммит
  8) неустранимое → issue с меткой order:alarm; излечено — issue закрыт с комментом
Только stdlib + Pillow (сам ставит, если нет). Токен: env ORDER_TOKEN → GITHUB_TOKEN."""
import base64, io, json, os, re, subprocess, sys, time, urllib.request, urllib.error
from datetime import datetime, timezone
from urllib.parse import quote

OWNER = "rtynbirf"
PROFILE = f"{OWNER}/rtynbirf"
CANON = "ORNAMENTAL MYTHO-REALISM"
TOKEN = os.environ.get("ORDER_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""
H = {"Authorization": f"token {TOKEN}", "Accept": "application/vnd.github+json",
     "User-Agent": "poryadok-avtomat"}
LOGS = []


def log(s):
    LOGS.append(s)
    print(s, flush=True)


def api(method, url, data=None, tries=3):
    req = urllib.request.Request(url, headers=H, method=method,
                                 data=json.dumps(data).encode() if data is not None else None)
    for i in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                raw = r.read()
                return r.status, (json.loads(raw) if raw else None)
        except urllib.error.HTTPError as e:
            raw = e.read()
            if e.code in (403, 429) and i < tries - 1:      # анти-гонка: отпусти и повтори
                time.sleep(8 * (i + 1))
                continue
            try:
                return e.code, json.loads(raw) if raw else None
            except Exception:
                return e.code, None
        except Exception as e:
            if i < tries - 1:
                time.sleep(5)
                continue
            return 0, {"message": str(e)}


def put_file(repo, path, content_bytes, message, branch="main"):
    st, cur = api("GET", f"https://api.github.com/repos/{repo}/contents/{path}?ref={branch}")
    body = {"message": message, "content": base64.b64encode(content_bytes).decode(), "branch": branch}
    if st == 200 and isinstance(cur, dict) and cur.get("sha"):
        body["sha"] = cur["sha"]
    st2, res = api("PUT", f"https://api.github.com/repos/{repo}/contents/{path}", body)
    ok = st2 in (200, 201)
    if not ok:
        log(f"  ! запись не легла {repo}/{path}: {st2} {str(res)[:120]}")
    return ok


def branches_of(repo):
    names, page = [], 1
    while page <= 5:
        st, bl = api("GET", f"https://api.github.com/repos/{repo}/branches?per_page=100&page={page}")
        if st != 200 or not isinstance(bl, list) or not bl:
            break
        names += [b["name"] for b in bl]
        if len(bl) < 100:
            break
        page += 1
    return names


def repair_branch(repo, default_branch):
    """Закон singulyar (53c78c2): main должен существовать и быть default."""
    if default_branch == "main":
        return []
    acts = []
    names = branches_of(repo)
    if "main" in names:
        st, res = api("PATCH", f"https://api.github.com/repos/{repo}",
                      {"default_branch": "main"})
        if st == 200:
            acts.append(f"default {default_branch}→main")
    else:
        st, info = api("GET", f"https://api.github.com/repos/{repo}/branches/{default_branch}")
        sha = info.get("commit", {}).get("sha") if st == 200 and isinstance(info, dict) else None
        if sha:
            st2, res = api("POST", f"https://api.github.com/repos/{repo}/git/refs",
                           {"ref": "refs/heads/main", "sha": sha})
            if st2 in (200, 201):
                api("PATCH", f"https://api.github.com/repos/{repo}", {"default_branch": "main"})
                acts.append(f"ветка main создана из {default_branch} + default=main")
    return acts


def fallback_preview(repo_name):
    """Канон-фолбэк превью: честная подмена до прихода смыслового арта. Космос, золото, имя."""
    try:
        from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "--quiet", "pillow"], check=False)
        try:
            from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
        except ImportError:
            return None
    W, Hh = 1280, 640
    img = Image.new("RGB", (W, Hh))
    d = ImageDraw.Draw(img)
    top, bot = (6, 9, 22), (12, 16, 40)
    for y in range(Hh):
        u = y / Hh
        d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * u) for a, b in zip(top, bot)))
    import random
    rng = random.Random(hash(repo_name) % 2**31)
    for _ in range(240):
        x, y = rng.uniform(0, W), rng.uniform(0, Hh)
        r = rng.choice([0.6, 0.9, 1.2])
        b = rng.uniform(90, 230)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(int(b), int(b * 0.96), int(b * 0.88)))
    glow = Image.new("RGB", (W, Hh), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((W // 2 - 320, 100, W // 2 + 320, 540), fill=(30, 24, 9))
    img = ImageChops.screen(img, glow.filter(ImageFilter.GaussianBlur(120)))
    d = ImageDraw.Draw(img)
    GOLD, GOLD2, ACC = (212, 175, 55), (241, 214, 123), (196, 59, 39)
    d.rectangle((14, 14, W - 15, Hh - 15), outline=GOLD, width=3)
    d.rectangle((26, 26, W - 27, Hh - 27), outline=GOLD2, width=1)
    for (x, y, sx, sy) in ((26, 26, 1, 1), (W - 26, 26, -1, 1), (26, Hh - 26, 1, -1), (W - 26, Hh - 26, 1, -1)):
        d.line([(x, y + sy * 30), (x, y), (x + sx * 30, y)], fill=GOLD2, width=2)
        d.ellipse((x + sx * 9 - 3, y + sy * 9 - 3, x + sx * 9 + 3, y + sy * 9 + 3), fill=ACC)
    fpath = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    f = ImageFont.truetype(fpath, 64 if len(repo_name) <= 18 else 46)
    f2 = ImageFont.truetype(fpath, 22)
    txt = repo_name.upper()
    tw = d.textlength(txt, font=f)
    d.text(((W - tw) / 2, 250), txt, font=f, fill=GOLD2,
           stroke_width=2, stroke_fill=(20, 16, 8))
    sub = f"{CANON} · РЕВО · ФЛОТ · ПОРЯДОК"
    tw2 = d.textlength(sub, font=f2)
    d.text(((W - tw2) / 2, 350), sub, font=f2, fill=GOLD)
    st = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    tw3 = d.textlength(st, font=f2)
    d.text(((W - tw3) / 2, Hh - 66), st, font=f2, fill=(110, 98, 73))
    buf = io.BytesIO()
    img.save(buf, "PNG")
    return buf.getvalue()


SEED_README = """# {name}

{desc}

**Топики:** {topics}

Тело флота **Полимат-Универсума / rtynbirf** · канон {canon}.
Витрина дома: https://rtynbirf.github.io

*Сид посажен ПОРЯДКОМ-АВТОМАТОМ {stamp}: смысловой арт превью и платье добавляются кузней.*
"""


def link_fix(md, root_files, gh_files):
    """Битые относительные ссылки на картинки: переписать на путь, который реально есть."""
    fixes = []
    def resolve(ref):
        rel = ref.split("?")[0].split("#")[0]
        if rel.startswith("./"):
            rel = rel[2:]
        elif rel.startswith("/"):
            rel = rel[1:]
        if rel in root_files or rel in gh_files:
            return None
        base = rel.rsplit("/", 1)[-1]
        for pool, pref in ((gh_files, ".github/"), (root_files, "")):
            for name in pool:
                if name == base or name.lower() == base.lower():
                    return pref + name
        return None
    def repl_md(m):
        ref = m.group(2)
        if ref.startswith("http"):
            return m.group(0)
        new = resolve(ref)
        if new and new != ref:
            fixes.append(f"{ref} → {new}")
            return m.group(1) + new + m.group(3)
        return m.group(0)
    md2 = re.sub(r'(src=")([^"]+)(")', repl_md, md)
    md3 = re.sub(r'(!\[[^\]]*\]\()([^)\s]+)(\))', repl_md, md2)
    return md3, fixes


def face_guard(profile_md):
    """Лицо дома: ФОРЖ:ЛИЦО старше ПАСПОРТА. Съедено — вернуть из ДОМ/ЛИЦО-КАНОН.md."""
    if "ФОРЖ:ЛИЦО:НАЧАЛО" in profile_md:
        i_face = profile_md.find("ФОРЖ:ЛИЦО:НАЧАЛО")
        i_pass = profile_md.find("ФОРЖ:ПАСПОРТ:НАЧАЛО")
        if i_pass == -1 or i_face < i_pass:
            return None, []
        # лицо есть, но ниже паспорта — поднять на первое место
        m = re.search(r"<!--ФОРЖ:ЛИЦО:НАЧАЛО-->.*?<!--ФОРЖ:ЛИЦО:КОНЕЦ-->\n?", profile_md, re.S)
        face = m.group(0)
        rest = profile_md.replace(m.group(0), "").lstrip("\n")
        return face + "\n" + rest, ["лицо поднято выше паспорта"]
    st, canon = api("GET", f"https://api.github.com/repos/{PROFILE}/contents/{quote('ДОМ/ЛИЦО-КАНОН.md')}?ref=main")
    if st != 200 or not isinstance(canon, dict):
        log("  ! ЛИЦО-КАНОН недоступен — лицо не восстанавливаю (честная деградация)")
        return None, []
    face = base64.b64decode(canon["content"]).decode()
    if "ФОРЖ:ПАСПОРТ:НАЧАЛО" in profile_md:
        return face + "\n" + profile_md, ["лицо восстановлено из канона"]
    return face + "\n" + profile_md, ["лицо восстановлено из канона (паспорта не было)"]


def main():
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    log(f"ПОРЯДОК-АВТОМАТ · {stamp} · канон {CANON}")
    repos, page = [], 1
    while page <= 5:
        st, rl = api("GET", f"https://api.github.com/user/repos?per_page=100&sort=full_name&page={page}")
        if st != 200 or not isinstance(rl, list) or not rl:
            break
        repos += rl
        if len(rl) < 100:
            break
        page += 1
    log(f"флот: {len(repos)} тел")

    state = {"schema": "poryadok-state/1", "generated_at": stamp, "канон": CANON,
             "тел": len(repos), "здорово": 0, "починено": [], "тревоги": [], "лицо": None}
    alarm_open = {}

    for r in repos:
        name, default = r["name"], r["default_branch"]
        repo = f"{OWNER}/{name}"
        acts, alarms = [], []
        st, root = api("GET", f"https://api.github.com/repos/{repo}/contents/?ref={default}")
        root_files = {x["name"]: x for x in root} if st == 200 and isinstance(root, list) else {}
        st, gh = api("GET", f"https://api.github.com/repos/{repo}/contents/.github?ref={default}")
        gh_files = {x["name"]: x for x in gh} if st == 200 and isinstance(gh, list) else {}

        # 1) ветка main
        acts += repair_branch(repo, default)

        # 2) превью
        if "social-preview.png" not in gh_files:
            png = fallback_preview(name)
            if png and put_file(repo, ".github/social-preview.png", png,
                                f"ПОРЯДОК-АВТОМАТ: канон-фолбэк превью · {stamp}"):
                acts.append("превью: канон-фолбэк вписан")
        # 3) README
        if "README.md" not in root_files:
            desc = r.get("description") or ""
            md = SEED_README.format(name=name, desc=desc,
                                    topics=", ".join(r.get("topics", [])) or "—",
                                    canon=CANON, stamp=stamp)
            if put_file(repo, "README.md", md.encode(), f"ПОРЯДОК-АВТОМАТ: сид README · {stamp}"):
                acts.append("README: сид посажен")
        # 4) платье — только факт (арт кузни, не автомата)
        for art in ("revo-page.svg", "repo-muse.svg", "forge-divider.svg"):
            if art not in root_files:
                alarms.append(f"нет {art}")
        # 5) битые относительные ссылки README
        st, rm = api("GET", f"https://api.github.com/repos/{repo}/readme?ref={default}")
        if st == 200 and isinstance(rm, dict):
            md = base64.b64decode(rm["content"]).decode("utf-8", "replace")
            md2, fixes = link_fix(md, root_files, gh_files)
            if fixes and put_file(repo, "README.md", md2.encode(),
                                  f"ПОРЯДОК-АВТОМАТ: битые ссылки README переписаны ({len(fixes)}) · {stamp}"):
                acts.append("ссылки: " + "; ".join(fixes[:4]))
        # 6) лицо дома
        if repo == PROFILE:
            st3, rm3 = api("GET", f"https://api.github.com/repos/{PROFILE}/readme?ref=main")
            if st3 == 200 and isinstance(rm3, dict):
                md3 = base64.b64decode(rm3["content"]).decode("utf-8", "replace")
                new_md, fact = face_guard(md3)
                if new_md:
                    if put_file(PROFILE, "README.md", new_md.encode(),
                                f"ПОРЯДОК-АВТОМАТ: лицо дома приведено к канону · {stamp}"):
                        acts += fact
                i_f = md3.find("ФОРЖ:ЛИЦО:НАЧАЛО")
                i_p = md3.find("ФОРЖ:ПАСПОРТ:НАЧАЛО")
                order_ok = (i_f != -1) and (i_p == -1 or i_f < i_p)
                state["лицо"] = "ЛИЦО старший" if order_ok else "нарушен порядок"

        # 7) тревоги: открытие/закрытие issues
        st, il = api("GET", f"https://api.github.com/repos/{repo}/issues?state=open&per_page=50")
        mine = []
        if st == 200 and isinstance(il, list):
            mine = [i for i in il if i.get("title", "").startswith("ПОРЯДОК:") and "pull_request" not in i]
        if alarms:
            body = ("ПОРЯДОК-АВТОМАТ · " + stamp + "\nНеустранимое автоматом:\n" +
                    "\n".join(f"- {a}" for a in alarms) +
                    "\n\nПревью/платье — работа кузни смысла (волна r21b/r22).")
            if mine:
                api("PATCH", f"https://api.github.com/repos/{repo}/issues/{mine[0]['number']}",
                    {"body": body})
                state["тревоги"].append({"repo": name, "alarms": alarms, "issue": mine[0]["number"]})
            else:
                st4, iss = api("POST", f"https://api.github.com/repos/{repo}/issues",
                               {"title": f"ПОРЯДОК: {name} — {len(alarms)} неустранимых",
                                "body": body, "labels": ["order:alarm"]})
                if st4 in (200, 201):
                    state["тревоги"].append({"repo": name, "alarms": alarms, "issue": iss["number"]})
        else:
            for i in mine:
                api("POST", f"https://api.github.com/repos/{repo}/issues/{i['number']}/comments",
                    {"body": f"излечено — ПОРЯДОК-АВТОМАТ {stamp}; страж разряжен"})
                api("PATCH", f"https://api.github.com/repos/{repo}/issues/{i['number']}", {"state": "closed"})

        if acts:
            state["починено"].append({"repo": name, "actions": acts})
        else:
            state["здорово"] += 1
        if acts or alarms:
            log(f"  {name}: {' · '.join(acts) if acts else 'здоров'}"
                + (f" | ТРЕВОГА: {alarms}" if alarms else ""))

    state["итог"] = f"здорово {state['здорово']}/{state['тел']}, починено {len(state['починено'])}, тревог {len(state['тревоги'])}"
    log("ИТОГ: " + state["итог"])
    put_file(PROFILE, "order_state.json",
             json.dumps(state, ensure_ascii=False, indent=1).encode(),
             f"ПОРЯДОК-АВТОМАТ: доказательство обхода · {stamp}")


if __name__ == "__main__":
    main()
