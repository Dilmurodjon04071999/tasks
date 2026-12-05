from __future__ import annotations
from dataclasses import dataclass
from threading import Lock


@dataclass
class DeliveryRecord:
    notification_type: str
    channel_name: str
    recipient_name: str
    contact: str
    text: str
    success: bool


class NotificationHistory:
    """
    Pattern: Singleton (Majburiy) — butun dastur davomida yagona nusxada ishlaydi,
    tarixni saqlaydi va statistikani hisoblaydi.
    """
    _instance: NotificationHistory | None = None
    _lock: Lock = Lock()

    def __new__(cls) -> NotificationHistory:
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    instance = super().__new__(cls)
                    instance._records = []
                    cls._instance = instance
        return cls._instance

    def add_record(self, record: DeliveryRecord) -> None:
        self._records.append(record)

    def print_history(self) -> None:
        if not self._records:
            print("Tarix hozircha bo'sh.")
            return
        print("\n--- Yuborilgan bildirishnomalar tarixi ---")
        for i, r in enumerate(self._records, start=1):
            status = "OK" if r.success else "XATO"
            print(f"{i}. [{status}] ({r.notification_type} | {r.channel_name}) -> {r.recipient_name}: {r.text}")

    def print_stats(self) -> None:
        total = len(self._records)
        errors = sum(1 for r in self._records if not r.success)

        by_channel = {"console": 0, "file": 0, "telegram": 0, "sms": 0}
        by_type = {"alert": 0, "reminder": 0, "promo": 0}

        for r in self._records:
            by_channel[r.channel_name] = by_channel.get(r.channel_name, 0) + 1
            by_type[r.notification_type] = by_type.get(r.notification_type, 0) + 1

        print(f"Jami yuborilgan: {total}")
        print(
            f"  console: {by_channel.get('console', 0)} | "
            f"file: {by_channel.get('file', 0)} | "
            f"telegram: {by_channel.get('telegram', 0)} | "
            f"sms: {by_channel.get('sms', 0)}"
        )
        print(
            f"  alert: {by_type.get('alert', 0)} | "
            f"reminder: {by_type.get('reminder', 0)} | "
            f"promo: {by_type.get('promo', 0)}"
        )
        print(f"  Xatolar: {errors}")