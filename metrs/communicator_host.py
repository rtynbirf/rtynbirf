#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""КОММУНИКАТОР ЧЕЛОВЕКА · хост с воткнутым модулем МЕТР · 14.12.2026
================================================================================
Показывает интеграционный контракт: МЕТР — не приложение, а МОДУЛЬ,
который хост вызывает перед каждым отправлением и после каждого получения.
Хост может быть любым: чат, почта, репо, гос-портал, носимый брелок.
Контракт (три хука):
  host.ask(канал, сообщение)     → metr.reversed_question + verdict (до отправки)
  host.send(канал, сообщение)    → такт МЕТРА: вердикт → запись → осадок → градиент
  host.receive(канал, сообщение) → такт МЕТРА: сверка + осадок
Только stdlib. Запуск: python3 communicator_host.py
================================================================================"""
from metr import Metr, Ledger, Channel, Axis, verdict, fixture

LEDGER_PATH = "ledger_commutator.jsonl"


class HumanCommunicator:
    """Минимальный хост коммуникатора с модулем МЕТР в середине."""

    def __init__(self):
        self.ledger = Ledger()
        self.ledger.load(LEDGER_PATH)
        self.metr = Metr(self.ledger)
        self.channels = {c.did: c for c in fixture()}
        self.sent, self.inbox = [], []

    def ask(self, did: str, message: str) -> dict:
        """До отправки: перевёрнутый вопрос + вердикт. Критический канал
        при ЗАПРЕТЕ/НЕ НАЗНАЧЕНО — удержание (политика хоста из МЕТРА)."""
        ch = self.channels[did]
        r = self.metr.beat(ch, act=f"ask:{message[:24]}", residue_text=message)
        v = r["verdict"]
        r["advice"] = "ДЕРЖАТЬ" if (ch.critical and v["state"] in
                                    self.metr.policy["hold_critical_on"]) else "ПУСТИТЬ"
        return r

    def send(self, did: str, message: str) -> dict:
        r = self.ask(did, message)
        if r["advice"] == "ДЕРЖАТЬ":
            self.ledger.append("УДЕРЖАНО", {"did": did, "act": r["act"],
                                            "note": "критический акт по красному каналу"})
            return r
        self.sent.append((did, message))
        self.ledger.append("ОТПРАВЛЕНО", {"did": did, "act": r["act"],
                                          "verdict": r["verdict"]["state"]})
        return r

    def receive(self, did: str, message: str) -> dict:
        ch = self.channels[did]
        self.metr.keep_residue(did, "входящее: " + message[:32])
        self.inbox.append((did, message))
        return {"inbox": len(self.inbox), "сверка": self.metr.sverka(ch)}

    def report(self) -> dict:
        return {"отправлено": len(self.sent), "входящих": len(self.inbox),
                "реестр": self.ledger.verify(),
                "транспортная_выгрузка_без_осадка": self.metr.export_transport()}


def main() -> int:
    host = HumanCommunicator()
    print("═" * 74)
    print(" КОММУНИКАТОР ЧЕЛОВЕКА · хост с воткнутым модулем МЕТР (контракт 3 хуков)")
    print("═" * 74)

    # 1. свой канал: пропуск и запись
    r = host.send("did:local:model", "сводка дня в свой реестр")
    print(f"\n[send → {r['channel']}] вердикт={r['verdict']['state']} → {r['advice']}")

    # 2. красный канал: критический акт через паёк — проходит, но цена выхода
    #    1.0 из 1 записана в реестр (паёк — дорогое, но конечное: манифест п.2)
    host.channels["did:google:signin"].critical = True
    r = host.send("did:google:signin", "подписать договор через аккаунт Google")
    print(f"[send → {r['channel']}] вердикт={r['verdict']['state']} → {r['advice']}"
          f"  (перевёрнутый вопрос: {r['verdict']['pre']['answer']})")

    # 3. серый канал с незамеренной осью — правило отказа
    r = host.send("did:chatgpt:personal", "черновик письма")
    print(f"[send → {r['channel']}] вердикт={r['verdict']['state']} → {r['advice']}"
          f"  ({r['verdict']['reason']})")

    # 4. входящее через кошелёк
    rc = host.receive("did:eu:eidas", "уведомление о предъявлении")
    print(f"[receive ← {host.channels['did:eu:eidas'].name}] сверка: "
          f"было={rc['сверка']['prev']} стало={rc['сверка']['now']} дрейф={rc['сверка']['drift']}")

    rep = host.report()
    print("\n" + "─" * 74)
    print(f" ОТЧЁТ: отправлено={rep['отправлено']} · входящих={rep['входящих']}")
    print(f" РЕЕСТР: {rep['реестр']}  (перо без стирания)")
    print(f" ТРАНСПОРТ: {len(rep['транспортная_выгрузка_без_осадка']['ledger'])} записей, "
          f"осадок включён={rep['транспортная_выгрузка_без_осадка']['residue_included']}")
    print("═" * 74)
    return 0


if __name__ == "__main__":
    main()
