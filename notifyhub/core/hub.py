from __future__ import annotations
from channels.base import ChannelFactory
from core.builder import NotificationBuilder, NotificationPrototype
from core.history import DeliveryRecord, NotificationHistory
from recipients.recipients import Group, Recipient, User


class NotifyHub:
    """
    Pattern: Facade (Bonus) — ichki quyi tizimlar murakkabligini main.py dan
    yashirib, sodda interfeys (send, show_history, show_stats) taqdim etadi.
    """

    def __init__(self) -> None:
        self.history = NotificationHistory()
        self.recipients: dict[str, Recipient] = {}
        self.templates: dict[str, NotificationPrototype] = {}
        self._seed_defaults()

    def _seed_defaults(self) -> None:
        u1 = User("Ali", "+998901112233")
        u2 = User("Vali", "+998907778899")
        u3 = User("Madina", "+998935554433")

        g301 = Group("301-guruh").add(u1).add(u2)
        g302 = Group("302-guruh").add(u3)
        course3 = Group("3-kurs").add(g301).add(g302)

        self.recipients = {
            "3-kurs": course3,
            "301-guruh": g301,
            "302-guruh": g302,
            "ali": u1,
            "vali": u2,
            "madina": u3,
        }

        self.templates = {
            "haftalik_eslatma": NotificationPrototype(
                title="Haftalik eslatma",
                notif_type="reminder",
                locale="uz",
                channel_name="telegram",
                text="Haftalik topshiriqlarni topshirishni unutmang",
                decorators=["timestamp", "signature"],
            ),
            "texnik_ogohlantirish": NotificationPrototype(
                title="Texnik ogohlantirish",
                notif_type="alert",
                locale="uz",
                channel_name="sms",
                text="Tizimda qisqa muddatli profilaktika ishlari olib boriladi",
                decorators=["urgent", "timestamp"],
            ),
        }

    def resolve_recipient(self, query: str) -> Recipient:
        key = query.strip().lower()
        if key in self.recipients:
            return self.recipients[key]
        return User(name=query.strip(), contact=query.strip())

    def send(
        self,
        notif_type: str,
        locale: str,
        channel_name: str,
        recipient: Recipient,
        text: str,
        decorators: list[str] | None = None,
    ) -> tuple[int, int]:
        channel = ChannelFactory.create(channel_name)
        notification = (
            NotificationBuilder()
            .type(notif_type)
            .locale(locale)
            .channel(channel)
            .to(recipient)
            .text(text)
            .with_decorators(decorators or [])
            .build()
        )

        users = recipient.get_users()
        success_count = 0
        for user in users:
            ok, final_text = notification.deliver(user.contact)
            if ok:
                success_count += 1
            self.history.add_record(
                DeliveryRecord(
                    notification_type=notif_type.strip().lower(),
                    channel_name=channel.name,
                    recipient_name=user.name,
                    contact=user.contact,
                    text=final_text,
                    success=ok,
                )
            )
        return success_count, len(users)

    def send_from_prototype(self, template_key: str, recipient_query: str, custom_text: str | None = None) -> tuple[int, int]:
        if template_key not in self.templates:
            raise KeyError("Bunday tarqatma shablon topilmadi")
        cloned = self.templates[template_key].clone(new_text=custom_text)
        recipient = self.resolve_recipient(recipient_query)
        return self.send(
            notif_type=cloned.notif_type,
            locale=cloned.locale,
            channel_name=cloned.channel_name,
            recipient=recipient,
            text=cloned.text,
            decorators=cloned.decorators,
        )

    def show_history(self) -> None:
        self.history.print_history()

    def show_stats(self) -> None:
        self.history.print_stats()