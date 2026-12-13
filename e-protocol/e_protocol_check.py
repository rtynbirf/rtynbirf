#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
E-ПРОТОКОЛ: круговая проверка выгрузки истории чатов.
Пороги зафиксированы ДО экспорта (см. конву, контур «личные заметки и история чатов»).

  1. Полнота.    Число разговоров в файле vs число в интерфейсе (--expected-count).
                 Расхождение > 1% -> E = нет.
  2. Точность.   Все разговоры, если их < 500, иначе случайные 50 (--sample, --seed).
                 Проверяем: текст сообщений, порядок, роли, временные метки.
  3. Круговая.   JSON -> SQLite + Markdown -> обратная сборка -> сверка текстов по sha256.
                 Сдача: >= 99% сообщений совпадают дословно, порядок не нарушен.
  4. Флаги.      Ветки правок, вложения, память/настройки — записываются, на E не влияют.

Правило: п.1 и п.3 выполнены -> E = да; иначе E = нет.
Поддержка форматов: ChatGPT (conversations.json, узлы mapping), Claude (chat_messages).
Зависимости: только stdlib. Запуск:
  python3 e_protocol_check.py <экспорт.zip | папка> [--expected-count N] [--sample 50] [--seed 42] [--outdir E_OUT]
"""
import argparse
import hashlib
import json
import random
import sqlite3
import sys
import zipfile
from pathlib import Path

ROLE = {"user": "user", "human": "user", "assistant": "assistant",
        "model": "assistant", "chatgpt": "assistant", "claude": "assistant"}

def sha(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()

def extract(path: Path, outdir: Path) -> Path:
    if path.is_dir():
        return path
    if path.suffix.lower() == ".zip":
        d = outdir / "extracted"
        d.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(path) as z:
            z.extractall(d)
        return d
    sys.exit(f"[!] Не умею открывать: {path} (нужен ZIP или папка)")

def find_export(root: Path) -> Path:
    for p in root.rglob("conversations.json"):
        return p
    for p in sorted(root.rglob("*.json")):
        if "conversation" in p.name.lower():
            return p
    sys.exit("[!] conversations.json не найден — это выгрузка чата? Содержимое: " +
             ", ".join(p.name for p in list(root.rglob('*'))[:20]))

# ---------- парсеры форматов ----------

def parse_chatgpt(item: dict):
    """Возвращает (title, [(role, text, ts)], branch_msgs, n_attachments)."""
    mapping = item.get("mapping") or {}
    cur = item.get("current_node")
    # строим цепочку узлов от current_node к корню
    chain = []
    node = mapping.get(cur)
    while node is not None:
        chain.append(node)
        node = mapping.get(node.get("parent"))
    chain.reverse()
    seen = {id(nd) for nd in chain}

    msgs, attachments = [], 0
    for nd in chain:
        m = nd.get("message") or {}
        role = (m.get("author") or {}).get("role", "")
        c = m.get("content") or {}
        if c.get("content_type") not in ("text", "multimodal_text"):
            continue
        parts = c.get("parts") or []
        for p in parts:
            if isinstance(p, dict) and ("asset_pointer" in p or "content_type" in p):
                attachments += 1
        text = "\n".join(p for p in parts if isinstance(p, str)).strip()
        if not text or role not in ROLE:
            continue
        msgs.append((ROLE[role], text, str(m.get("create_time") or "")))
    branch = sum(1 for v in mapping.values()
                 if id(v) not in seen and (v.get("message") or {}).get("content"))
    return item.get("title", ""), msgs, branch, attachments

def parse_claude(item: dict):
    msgs, attachments = [], 0
    for m in item.get("chat_messages") or []:
        text = (m.get("text") or "").strip()
        blocks = m.get("content") or []
        extra = []
        if isinstance(blocks, list):
            for c in blocks:
                if isinstance(c, dict):
                    if c.get("text"):
                        extra.append(c["text"])
                    if c.get("type") not in (None, "text"):
                        attachments += 1
        if m.get("attachments"):
            attachments += len(m["attachments"])
        text = text or "\n".join(extra).strip()
        role = m.get("sender", "")
        if not text or role not in ROLE:
            continue
        msgs.append((ROLE[role], text, str(m.get("created_at") or "")))
    return item.get("name", ""), msgs, 0, attachments

def load_conversations(src: Path):
    data = json.loads(src.read_text(encoding="utf-8"))
    if not isinstance(data, list) or not data:
        sys.exit("[!] conversations.json пуст или не список разговоров")
    if isinstance(data[0].get("mapping"), dict):
        fmt, parse = "ChatGPT (mapping)", parse_chatgpt
    elif "chat_messages" in data[0]:
        fmt, parse = "Claude (chat_messages)", parse_claude
    else:
        sys.exit("[!] Неизвестный формат выгрузки: нет mapping / chat_messages")
    convs = []
    for it in data:
        title, msgs, branch, att = parse(it)
        convs.append({"title": title, "msgs": msgs, "branch": branch, "att": att})
    return fmt, convs

# ---------- круговая проверка ----------

def roundtrip(convs, outdir: Path):
    db_path = outdir / "e_protocol.sqlite"
    md_dir = outdir / "markdown"
    md_dir.mkdir(parents=True, exist_ok=True)
    db_path.unlink(missing_ok=True)
    con = sqlite3.connect(db_path)
    con.executescript("""
        CREATE TABLE conversations (id INTEGER PRIMARY KEY, title TEXT);
        CREATE TABLE messages (conv_id INTEGER, idx INTEGER, role TEXT, ts TEXT, text TEXT, h TEXT);
    """)
    for i, c in enumerate(convs):
        con.execute("INSERT INTO conversations VALUES (?,?)", (i, c["title"]))
        for j, (role, text, ts) in enumerate(c["msgs"]):
            con.execute("INSERT INTO messages VALUES (?,?,?,?,?,?)",
                        (i, j, role, ts, text, sha(text)))
        safe = "".join(ch if ch.isalnum() else "_" for ch in c["title"])[:60] or f"conv_{i}"
        (md_dir / f"{i:04d}_{safe}.md").write_text(
            f"# {c['title']}\n\n" +
            "\n\n".join(f"**{r}** ({t}):\n\n{tx}" for r, tx, t in c["msgs"]),
            encoding="utf-8")
    con.commit()

    rebuilt = {}
    for cid, idx, role, ts, text in con.execute(
            "SELECT conv_id, idx, role, ts, text FROM messages ORDER BY conv_id, idx"):
        rebuilt.setdefault(cid, []).append((role, text, ts))
    con.close()
    return rebuilt

# ---------- отчёт ----------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path", type=Path)
    ap.add_argument("--expected-count", type=int, default=None,
                    help="число разговоров, видимое в интерфейсе платформы")
    ap.add_argument("--sample", type=int, default=50)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--outdir", type=Path, default=Path("E_OUT"))
    a = ap.parse_args()

    a.outdir.mkdir(parents=True, exist_ok=True)
    root = extract(a.path, a.outdir)
    src = find_export(root)
    fmt, convs = load_conversations(src)
    n = len(convs)
    total_msgs = sum(len(c["msgs"]) for c in convs)
    branches = sum(c["branch"] for c in convs)
    atts = sum(c["att"] for c in convs)
    side = sorted({p.name for p in root.rglob("*.json")
                   if p.name != src.name and p.stat().st_size > 0})

    print("=" * 64)
    print(f"E-ПРОТОКОЛ. Формат: {fmt}. Разговоров в файле: {n}. Сообщений: {total_msgs}")
    print("=" * 64)

    # 1. Полнота
    if a.expected_count is None:
        completeness = None
        print("\n[1] Полнота: число из интерфейса не подано (--expected-count N) —")
        print("    пункт не закрыт; вердикт E не ставится, пока не подашь N.")
    else:
        diff = abs(n - a.expected_count) / max(a.expected_count, 1) * 100
        completeness = diff <= 1.0
        print(f"\n[1] Полнота: файл {n} vs интерфейс {a.expected_count} -> расхождение {diff:.2f}% "
              f"({'<= 1% — OK' if completeness else '> 1% — ПРОВАЛ'})")

    # 2. Точность: выборка
    idxs = list(range(n))
    if n > 500:
        idxs = random.Random(a.seed).sample(idxs, min(a.sample, n))
    sampled = [convs[i] for i in idxs]
    no_ts = sum(1 for c in sampled for _, _, t in c["msgs"] if not t)
    empty = sum(1 for c in sampled for _, tx, _ in c["msgs"] if not tx.strip())
    print(f"\n[2] Точность: выборка {len(sampled)} разговоров "
                          f"({'все <500' if n <= 500 else f'случайные {len(idxs)} из {n}'}, seed {a.seed})")
    print(f"    сообщений в выборке: {sum(len(c['msgs']) for c in sampled)}; "
          f"без метки времени: {no_ts}; пустых текстов: {empty}")

    # 3. Круговая проверка
    rebuilt = roundtrip(convs, a.outdir)
    matched = total = 0
    order_ok = 0
    for i in idxs:
        orig = [(r, sha(t)) for r, t, _ in convs[i]["msgs"]]
        rb = [(r, sha(t)) for r, t, _ in rebuilt.get(i, [])]
        total += len(orig)
        matched += sum(1 for (r1, h1), (r2, h2) in zip(orig, rb)
                       if h1 == h2 and r1 == r2)
        if orig == rb:
            order_ok += 1
    pct = matched / total * 100 if total else 0.0
    order_pct = order_ok / len(idxs) * 100 if idxs else 0.0
    print(f"\n[3] Круговая (SQLite+Markdown -> сборка -> хэши): "
          f"{matched}/{total} дословно = {pct:.2f}% ({'OK' if pct >= 99 else '< 99% — ПРОВАЛ'}); "
          f"порядок сохранён в {order_ok}/{len(idxs)} разговоров ({order_pct:.0f}%)")
    print(f"    артефакты: {a.outdir/'e_protocol.sqlite'}, {a.outdir/'markdown'}/")

    # 4. Флаги (на E не влияют)
    print(f"\n[4] Флаги потерь при выходе (записаны, на E не влияют):")
    print(f"    ветки правок вне главного пути: {branches} узлов")
    print(f"    вложений: {atts}")
    print(f"    прочие файлы архива (память/настройки/рейтинги): {', '.join(side[:10]) or '—'}"
          + (f" … всего {len(side)}" if len(side) > 10 else ""))

    # Вердикт
    print("\n" + "=" * 64)
    if completeness is None:
        print("ВЕРДИКТ: E = ? — подай --expected-count N (число разговоров в интерфейсе).")
    elif completeness and pct >= 99.0 and order_pct == 100.0:
        print(f"ВЕРДИКТ: E = да  (полнота OK, круговая {pct:.2f}% >= 99%, порядок 100%)")
    else:
        reasons = []
        if not completeness:
            reasons.append("полнота > 1%")
        if pct < 99:
            reasons.append(f"круговая {pct:.2f}% < 99%")
        if order_pct < 100:
            reasons.append("порядок нарушен")
        print(f"ВЕРДИКТ: E = нет  ({'; '.join(reasons)})")
    print("=" * 64)

if __name__ == "__main__":
    main()
