#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""МЕТР · Модуль Экзит-Цены и Твёрдого Реестра · прототип v0.1 · 14.12.2026
================================================================================
Устройство-модуль для механизма «КОММУНИКАТОР ЧЕЛОВЕКА»: ставится между
человеком и любым каналом связи, на каждый акт общения делает такт:

  ВЫЗОВ → ЗАМЕР → ВЕРДИКТ → ЗАПИСЬ → ОСАДОК → ГРАДИЕНТ → СВЕРКА

Происхождение (вся структура — из красной линии, артефакт КРАСНАЯ-ЛИНИЯ.md):
  У-7  — exit cost единственная честная метка            (3456:2162)
  У-9  — генерация арендуема; суверенитет в верификации  (3456:2202)
  У-10 — хвост суверенен по пренебрежению; своя петля    (3456:2267)
  У-11 — печать, которую заставили читать, — протокол    (3456:2425)
  У-12 — четыре слоя exit cost; пол силы                 (3456:1119)
  Манифест п.2 — шкала запрет→паёк→аренда→утилита        (3456:1125)
  Манифест п.11 — «метр вместо пайка»                    (3456:1134)
  ЗЕРНО — перо без стирания; устье; нить между мембранами (3456:2562-2566)

Ответ на открытый вопрос контура Б: двухсостоянийная схема признана
недостаточной (правило отказа сработало, 1223312:1309) — МЕТР даёт
непрерывную шкалу вместо двух состояний.

Мировые практики, вшитые в конструкцию (замер 14.12.2026):
  local-first / CRDT (inkandswitch.com) · pod'ы (solidproject.org) ·
  attestation SLSA/in-toto/Sigstore (slsa.dev) · тампер-очевидные хеш-цепи
  (transparency.dev, каноническая сериализация) · декомпозиция switch-cost
  (миграция/переобучение/параллельный запуск/эграус) · MCP/A2A как
  транспорт агентов (modelcontextprotocol.io) · оси eIDAS-кошелька
  S_future/E_id/C (1223312:1123).

Только stdlib. РЕВЕ=РЕВО · непроверенное не объявляется проверенным:
ось без замера даёт «связь не установлена», не число.
================================================================================"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Optional

GENESIS = "0" * 64

# ═══════════════════════ 1. ТВЁРДЫЙ РЕЕСТР (перо без стирания) ═══════════════════════

def canon(obj) -> str:
    """Каноническая сериализация: ключи отсортированы, UTF-8, без пробелов.
    Главный источник расхождений хеш-цепей — неканоническая сериализация
    (практика transparency.dev / certificate transparency)."""
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


@dataclass
class Ledger:
    """Append-only журнал: запись нельзя изменить, можно только дописать.
    Tamper-evident, не tamper-proof: порча обнаруживается, не предотвращается."""
    path: str = ""
    entries: list = field(default_factory=list)

    def append(self, kind: str, payload: dict) -> dict:
        prev = self.entries[-1]["hash"] if self.entries else GENESIS
        entry = {
            "seq": len(self.entries) + 1,
            "ts": datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
            "kind": kind,
            "payload": payload,
            "prev": prev,
        }
        entry["hash"] = sha(canon(entry))
        self.entries.append(entry)
        if self.path:
            with open(self.path, "a", encoding="utf-8") as f:
                f.write(canon(entry) + "\n")
        return entry

    def verify(self) -> dict:
        """O(n) проход: пересчитать цепь. Поломка обнаруживается по seq."""
        prev = GENESIS
        for i, e in enumerate(self.entries):
            probe = {k: v for k, v in e.items() if k != "hash"}
            if e["prev"] != prev or sha(canon(probe)) != e["hash"]:
                return {"valid": False, "broken_at": e["seq"], "checked": i}
            prev = e["hash"]
        return {"valid": True, "events": len(self.entries)}

    def load(self, path: str) -> None:
        self.path = path
        self.entries = []
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line:
                        self.entries.append(json.loads(line))


# ═══════════════════════ 2. КАНАЛ: оси замера ═══════════════════════

# Оси МЕТРА — объединяют контур А (E/S/R/L, 1223312:640) и контур Б
# (S_future/E_id/C, 1223312:1123) в непрерывную шкалу 0..1:
#   E — экспортность: данные уходят с собой и кругово проверяются (контур А, ось E)
#   P — переносимость: удостоверение переезжает без повторной выдачи (контур Б, E_id)
#   V — верифицируемость: вердикт проверяется СВОИМ верификатором (У-9)
#   G — градиент: шаг обновления политики — свой (манифест п.5)
#   L — локальность петли: акт воспроизводим офлайн, устье своё (У-10)
AXES = ("E", "P", "V", "G", "L")


@dataclass
class Axis:
    value: Optional[float] = None          # 0..1; None = не проверено
    basis: str = ""                        # основание замера
    source: str = ""                       # адрес источника (строка/URL)


@dataclass
class Channel:
    did: str                               # адрес-идентичность канала
    name: str
    axes: dict = field(default_factory=dict)   # ось -> Axis
    force: str = ""                        # силовой слой: "" | "запрет" (У-12)
    critical: bool = False                 # критический акт без запасного хода?
    history: list = field(default_factory=list)  # (score, вердикт)

    def axis(self, key: str) -> Axis:
        return self.axes.get(key, Axis(None, "ось не заведена", ""))


# ═══════════════════════ 3. ПОРОГИ (заморожены до замера) ═══════════════════════

THRESHOLDS = {
    "paek": 0.40,        # ниже — паёк (дорого, но конечное)
    "arenda": 0.75,      # ниже — аренда (метрируемо), выше — утилита
    "min_measured": 4,   # минимум замеренных осей; меньше — правило отказа
    "weights": {"E": 0.25, "P": 0.20, "V": 0.25, "G": 0.15, "L": 0.15},
    "boundary": 0.10,    # близость к порогу = зона наблюдения (градиент)
}

SCALE = {"ЗАПРЕТ": "цена выхода ∞", "ПАЁК": "дорого, но конечное",
         "АРЕНДА": "метрируемо", "УТИЛИТА": "переключаемо",
         "НЕ НАЗНАЧЕНО": "связь не установлена"}


def verdict(ch: Channel, thresholds: dict = None) -> dict:
    """Вердикт по шкале манифеста. Правило отказа дома: осей замерено
    меньше min_measured → НЕ НАЗНАЧЕНО (связь не установлена), не догадка."""
    th = thresholds or THRESHOLDS
    # Ось E — несущая: без круговой проверки экспорта вердикт не ставится
    # (правило контура А: 1223312:762 — «недоделанная проверка» — не догадка)
    e_axis = ch.axes.get("E")
    if e_axis is None or e_axis.value is None:
        return {"channel": ch.did, "state": "НЕ НАЗНАЧЕНО", "score": None,
                "reason": "ось E не замерена: выход со своими данными не проверен — "
                          "связь не установлена (правило отказа)",
                "basis": [f"{k}={a.value} ({a.source})" for k, a in ch.axes.items() if a.value is not None]}
    measured = {k: a for k, a in ch.axes.items() if a.value is not None}
    unmeasured = [k for k in AXES if k not in measured]
    basis = [f"{k}={a.value} ({a.source})" for k, a in measured.items()]
    if len(measured) < th["min_measured"]:
        return {"channel": ch.did, "state": "НЕ НАЗНАЧЕНО", "score": None,
                "reason": f"осей замерено {len(measured)}/{len(AXES)}: "
                          f"связь не установлена по {unmeasured}",
                "basis": basis}
    if ch.force == "запрет":
        return {"channel": ch.did, "state": "ЗАПРЕТ", "score": 0.0,
                "reason": "силовой слой: выход юридически закрыт (У-12, пол силы)",
                "basis": basis}
    score = sum(th["weights"][k] * a.value for k, a in measured.items())
    if score < th["paek"]:
        state = "ПАЁК"
    elif score < th["arenda"]:
        state = "АРЕНДА"
    else:
        state = "УТИЛИТА"
    return {"channel": ch.did, "state": state, "score": round(score, 3),
            "reason": SCALE[state], "basis": basis}


# ═══════════════════════ 4. МЕТР: автомат такта ═══════════════════════

class Metr:
    """Модуль коммуникатора: такт на каждый акт общения.
    Все шаги локальны (устье своё), все записи — в перо без стирания,
    обновление политики — только из собственного реестра (свой градиент)."""

    def __init__(self, ledger: Ledger = None, policy: dict = None):
        self.ledger = ledger or Ledger()
        self.policy = policy or {
            "hold_critical_on": ["ЗАПРЕТ", "НЕ НАЗНАЧЕНО"],
            "watch_margin": THRESHOLDS["boundary"],
            "watch": [],   # каналы у порога — градиент сужает допуск
        }
        self.residue: list = []   # непрочитанный осадок (не транспорт)

    # ---- шаг 0: перевёрнутый вопрос (тест на выход, 3456:2568) ----
    def reversed_question(self, ch: Channel) -> dict:
        v = verdict(ch)
        if v["state"] == "НЕ НАЗНАЧЕНО":
            return {"possible": None, "cost": None,
                    "answer": "сколько стоит тот же акт без чужого крана — "
                              "связь не установлена (оси не замерены)"}
        if ch.force == "запрет":
            return {"possible": False, "cost": "∞",
                    "answer": "запрет — это рента с бесконечной стоимостью выхода"}
        cost = round(1.0 - v["score"], 3)
        return {"possible": True, "cost": cost,
                "answer": f"тот же акт без чужого крана стоит {cost} из 1 "
                          f"(услуга канала = {v['score']})"}

    # ---- шаг: непрочитанный осадок (MEANING ≠ TRANSPORT, 3456:1126) ----
    def keep_residue(self, did: str, text: str) -> dict:
        """Осадок хранится отдельно и НИКОГДА не попадает в транспортную
        выгрузку: суждение, не обязанное чужому верификатору."""
        rec = {"did": did, "lock": sha(text), "size": len(text)}
        self.residue.append(rec)
        self.ledger.append("ОСАДОК", {"did": did, "lock": rec["lock"],
                                      "note": "текст осадка не перевозится"})
        return rec

    # ---- шаг: свой градиент (манифест п.5; нить между мембранами) ----
    def gradient(self) -> dict:
        """Обновление политики ТОЛЬКО из собственного реестра.
        Никакой внешней телеметрии: никто не майнит твою петлю (3456:2263)."""
        watch = []
        for e in self.ledger.entries:
            if e["kind"] != "ВЕРДИКТ":
                continue
            score = e["payload"].get("score")
            if score is None:
                continue
            for bound in (THRESHOLDS["paek"], THRESHOLDS["arenda"]):
                if abs(score - bound) <= self.policy["watch_margin"]:
                    watch.append(e["payload"]["channel"])
            if e["payload"].get("drift"):
                watch.append(e["payload"]["channel"] + "*")
        self.policy["watch"] = sorted(set(watch))
        step = {"rule": "обновление из реестра only",
                "evidence": len(self.ledger.entries), "watch": self.policy["watch"]}
        self.ledger.append("ГРАДИЕНТ", step)
        step["evidence"] = len(self.ledger.entries) - 1  # улики, учтённые в шаге
        return step

    # ---- шаг: сверка (дрейф и шрамы) ----
    def sverka(self, ch: Channel) -> dict:
        """Сравнение с прошлым вердиктом этого канала в реестре:
        канал сузился/расширился → дрейф → шрам."""
        prev = None
        for e in self.ledger.entries:
            if e["kind"] == "ВЕРДИКТ" and e["payload"]["channel"] == ch.did:
                prev = e["payload"]
        now = verdict(ch)
        drift = None
        if prev and prev["state"] != "НЕ НАЗНАЧЕНО":
            order = ["ЗАПРЕТ", "ПАЁК", "АРЕНДА", "УТИЛИТА", "НЕ НАЗНАЧЕНО"]
            delta = order.index(now["state"]) - order.index(prev["state"])
            if delta < 0:
                drift = "сузился"
            elif delta > 0:
                drift = "расширился"
        if drift == "сузился":
            now["drift"] = True
            self.ledger.append("ШРАМ", {"did": ch.did, "drift": drift,
                                        "was": prev["state"], "now": now["state"],
                                        "note": "канал сузился — вердикт ужесточён"})
        return {"channel": ch.did, "prev": prev["state"] if prev else None,
                "now": now["state"], "drift": drift}

    # ---- полный такт ----
    def beat(self, ch: Channel, act: str = "обмен", residue_text: str = None) -> dict:
        self.ledger.append("ВЫЗОВ", {"did": ch.did, "act": act})
        pre = self.reversed_question(ch)
        v = verdict(ch)
        # сверка с ПРЕДЫДУЩИМ вердиктом — до записи нового, иначе сравнение с самим собой
        sv = self.sverka(ch)
        v["pre"] = pre
        if sv["drift"] == "сузился":
            v["drift"] = True
        hold = (v["state"] in self.policy["hold_critical_on"] and ch.critical)
        self.ledger.append("ВЕРДИКТ", {"channel": ch.did, "state": v["state"],
                                       "score": v["score"], "act": act,
                                       "hold": hold,
                                       "drift": sv["drift"] == "сузился"})
        if residue_text:
            self.keep_residue(ch.did, residue_text)
        self.gradient()
        ch.history.append((v.get("score"), v["state"]))
        return {"act": act, "channel": ch.name, "verdict": v, "hold": hold,
                "sverka": sv, "pre": pre}

    # ---- транспортная выгрузка (осадок исключён) ----
    def export_transport(self) -> dict:
        return {"ledger": [e for e in self.ledger.entries if e["kind"] != "ОСАДОК"],
                "residue_included": False,
                "note": "осадок остаётся нечитаемым (манифест п.3)"}


# ═══════════════════════ 5. ФИКСТУРА: каналы из замеренных контуров ═══════════════════════

def fixture() -> list:
    """Каналы с осями из УЖЕ ПРОВЕРЕННЫХ контуров (КРАСНАЯ-ЛИНИЯ.md §6-§7).
    Значения — основания замеров, адреса строк; None = связь не установлена."""
    A = lambda v, b, s: Axis(v, b, s)
    return [
        Channel("did:local:model", "Локальная модель, свои данные", {
            "E": A(1.0, "выгрузка есть по построению", "1223312:608"),
            "P": A(1.0, "данные и веса локальны", "1223312:608"),
            "V": A(1.0, "верификатор свой (компилятор/тесты)", "3456:2202"),
            "G": A(1.0, "градиент свой", "3456:1051"),
            "L": A(1.0, "офлайн-контур", "1223312:608")}),
        Channel("did:git:open", "Git / открытый протокол", {
            "E": A(1.0, "clone полон", "3456:2202"),
            "P": A(1.0, "форк = конечная цена смены печати", "3456:1130"),
            "V": A(1.0, "SHA + тесты", "3456:2202"),
            "G": A(1.0, "правила репо свои", "3456:2202"),
            "L": A(1.0, "локальная петля", "3456:2202")}),
        Channel("did:google:signin", "Вход через Google", {
            "E": A(0.0, "данные входа не выгружаются (вывод по отсутствию)", "1223312:1339"),
            "P": A(0.0, "sub привязан к эмитенту по построению", "1223312:1343"),
            "V": A(0.0, "предъявление видит провайдер, не владелец", "1223312:1338"),
            "G": A(0.0, "политику входа обновляет провайдер", "1223312:1338"),
            "L": A(0.0, "акт только через чужой кран", "1223312:1338")}),
        Channel("did:apple:signin", "Вход через Apple", {
            "E": A(0.0, "переносимость не документирована (вывод по отсутствию)", "1223312:1348"),
            "P": A(0.0, "идентификатор выдаёт Apple", "1223312:1348"),
            "V": A(0.0, "строго: связь с приложением видна Apple", "1223312:1347"),
            "G": A(0.0, "политика провайдера", "1223312:1347"),
            "L": A(0.0, "акт через чужой кран", "1223312:1347")}),
        Channel("did:eu:eidas", "Европейский кошелёк (eIDAS 2)", {
            "E": A(0.0, "привязанные к устройству — повторная выдача (ARF)", "1223312:1229"),
            "P": A(0.0, "миграция без приватных ключей невозможна", "1223312:1229"),
            "V": A(1.0, "валидация подписи обязательна и бесплатна", "1223312:1163"),
            "G": A(0.5, "оператору запрещено собирать сверх необходимого (S_future=да)", "1223312:1233"),
            "L": A(0.5, "предъявление локально, выдача — у эмитента", "1223312:1252")}),
        Channel("did:key:hardware", "Аппаратный ключ у владельца (3б)", {
            "E": A(0.5, "ключ не копируется, но весь у владельца", "1223312:1306"),
            "P": A(0.0, "не переносится, под каждый сервис заново", "1223312:1306"),
            "V": A(1.0, "подпись проверяется открытым ключом", "1223312:1306"),
            "G": A(1.0, "владелец ключа = владелец политики", "1223312:1306"),
            "L": A(1.0, "акт локален", "1223312:1306")}),
        Channel("did:chatgpt:personal", "ChatGPT, личный", {
            "E": Axis(None, "круговая проверка выгрузки не проведена — связь не установлена", "1223312:600"),
            "P": A(1.0, "JSON-архив выгружаем", "1223312:600"),
            "V": A(0.0, "S_past=нет: осадок в уже обученных моделях не вернуть", "1223312:757"),
            "G": A(0.5, "обучение выключаемо, чаты остаются", "1223312:757"),
            "L": A(0.0, "петля чужая", "1223312:600")}),
        Channel("did:claude:personal", "Claude, личный", {
            "E": Axis(None, "формат выгрузки не получен — связь не установлена", "1223312:604"),
            "P": A(0.5, "выгрузка заявлена, не проверена кругово", "1223312:604"),
            "V": A(0.0, "уже идущие прогоны и обученные модели сохраняют", "1223312:604"),
            "G": A(0.5, "удалённый чат не пойдёт в будущее обучение", "1223312:604"),
            "L": A(0.0, "петля чужая", "1223312:604")}),
    ]


# ═══════════════════════ 6. ДЕМО И САМОПРОВЕРКА ═══════════════════════

def demo() -> int:
    print("═" * 78)
    print(" МЕТР · прототип такта коммуникатора человека · фиксaтура из контуров А/Б")
    print("═" * 78)
    m = Metr()
    first = True
    for ch in fixture():
        r = m.beat(ch, act="демо-обмен",
                   residue_text="моё непрочитанное суждение о этом канале" if first else None)
        first = False
        v = r["verdict"]
        print(f"\n▪ {ch.name} [{ch.did}]")
        print(f"  перевёрнутый вопрос: {r['pre']['answer']}")
        print(f"  ВЕРДИКТ: {v['state']}  (score={v['score']}) — {v['reason']}")
        for b in v["basis"]:
            print(f"    · {b}")
        print(f"  сверка: было={r['sverka']['prev']} стало={r['sverka']['now']} дрейф={r['sverka']['drift']}")
    print("\n" + "─" * 78)
    print(" ГРАДИЕНТ (обновление политики только из своего реестра):")
    print("  зона наблюдения:", ", ".join(m.policy["watch"]) or "—")
    print(" ДЕМО ДРЕЙФА: у канала 'Git/открытый протокол' закрыли экспорт →")
    git = [c for c in fixture() if c.did == "did:git:open"][0]
    git.axes["E"] = Axis(0.0, "экспорт закрыт владельцем платформы (демо-дрейф)", "демо")
    git.axes["P"] = Axis(0.0, "форк запрещён лицензией (демо-дрейф)", "демо")
    r = m.beat(git, act="повторный обмен")
    print(f"  ВЕРДИКТ: {r['verdict']['state']} (score={r['verdict']['score']}) · "
          f"сверка: было={r['sverka']['prev']} дрейф={r['sverka']['drift']}")
    print(" ОСАДОК: записан (в транспорт не идёт)" if any(e["kind"] == "ОСАДОК" for e in m.ledger.entries) else " ОСАДОК: нет")
    exp = m.export_transport()
    osadok_leaked = any(e["kind"] == "ОСАДОК" for e in exp["ledger"])
    print(f" ТРАНСПОРТНАЯ ВЫГРУЗКА: записей={len(exp['ledger'])}, осадок включён={osadok_leaked} (должно быть False)")
    print(" ЦЕПЬ РЕЕСТРА:", m.ledger.verify())
    print("═" * 78)
    return 0


def selftest() -> int:
    ok = True

    def check(name, cond):
        nonlocal ok
        print(("  PASS " if cond else "  FAIL ") + name)
        ok = ok and cond

    # 1. шкала: локальная модель → УТИЛИТА, Google → ПАЁК
    f = fixture()
    local = verdict([c for c in f if c.did == "did:local:model"][0])
    google = verdict([c for c in f if c.did == "did:google:signin"][0])
    chatgpt = verdict([c for c in f if c.did == "did:chatgpt:personal"][0])
    check("локальная модель → УТИЛИТА", local["state"] == "УТИЛИТА")
    check("Google-вход → ПАЁК", google["state"] == "ПАЁК")
    check("ChatGPT → НЕ НАЗНАЧЕНО (E не замерена, правило отказа)", chatgpt["state"] == "НЕ НАЗНАЧЕНО")
    check("вербальная причина: связь не установлена", "связь не установлена" in chatgpt["reason"])

    # 2. запрет по силовому слою
    z = Channel("did:x", "запрещённый канал", force="запрет",
                axes={k: Axis(1.0, "т", "") for k in AXES})
    check("force=запрет → ЗАПРЕТ даже при идеальных осях", verdict(z)["state"] == "ЗАПРЕТ")

    # 3. перо без стирания: тампер-детекция
    m = Metr()
    for ch in fixture():
        m.beat(ch, act="test")
    n = len(m.ledger.entries)
    check("цепь валидна до порчи", m.ledger.verify()["valid"])
    m.ledger.entries[n // 2]["payload"]["act"] = "ПОДМЕНА"
    check("порча середины обнаружена", m.ledger.verify()["valid"] is False)
    check("broken_at указывает на запись после подмены",
          m.ledger.verify()["broken_at"] > n // 2)

    # 4. осадок не покидает дом
    m2 = Metr()
    ch = [c for c in fixture() if c.did == "did:local:model"][0]
    m2.beat(ch, act="test", residue_text="моё непрочитанное суждение о собеседнике")
    exp = m2.export_transport()
    check("осадок исключён из транспортной выгрузки",
          all(e["kind"] != "ОСАДОК" for e in exp["ledger"]) and exp["residue_included"] is False)

    # 5. градиент чист: обновление только из реестра (улики = записи до шага градиента)
    step = m2.gradient()
    check("градиент берёт улики из реестра",
          m2.ledger.entries[-1]["payload"]["evidence"] == len(m2.ledger.entries) - 1)

    # 6. дрейф: сужение канала → шрам и ужесточение
    m3 = Metr()
    g = [c for c in fixture() if c.did == "did:git:open"][0]
    m3.beat(g, act="было")
    g.axes["E"] = Axis(0.0, "экспорт закрыт", "демо")
    g.axes["P"] = Axis(0.0, "форк запрещён", "демо")
    r = m3.beat(g, act="стало")
    check("дрейф сузился обнаружен", r["sverka"]["drift"] == "сузился")
    check("шрам записан", any(e["kind"] == "ШРАМ" for e in m3.ledger.entries))
    check("вердикт ужесточился УТИЛИТА→АРЕНДА (score 0.55: E=P=0, V=G=L=1)",
          r["verdict"]["state"] == "АРЕНДА" and r["verdict"]["score"] == 0.55)

    # 7. каноническая сериализация: тот же объект → тот же хеш
    check("канон сериализации детерминирован",
          sha(canon({"b": 1, "a": 2})) == sha(canon({"a": 2, "b": 1})))

    print("\nИТОГ:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="МЕТР · модуль коммуникатора человека")
    ap.add_argument("--demo", action="store_true", help="такт по всем каналам фиксaтуры")
    ap.add_argument("--selftest", action="store_true", help="самопроверка устройства")
    args = ap.parse_args()
    if args.selftest:
        return selftest()
    if args.demo:
        return demo()
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
