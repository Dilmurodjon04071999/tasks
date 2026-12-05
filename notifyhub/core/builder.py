from __future__ import annotations
import copy
from dataclasses import dataclass, field
from channels.base import Channel, ChannelFactory
from locales.factories import LocaleFactory, get_locale_factory
from notifications.base import Notification
from notifications.types import AlertNotification, PromoNotification, ReminderNotification
from recipients.recipients import Recipient


@dataclass
class NotificationPrototype:
    """
    Pattern: Prototype (Bonus) — tayyor tarqatma shablonini saqlaydi va clone()
    orqali nusxalab, matn yoki kanalni o'zgartirish imkonini beradi.
    """
    title: str
    notif_type: str
    locale: str
    channel_name: str
    text: str
    decorators: list[str] = field(default_factory=list)

    def clone(self, new_text: str | None = None, new_channel: str | None = None) -> NotificationPrototype:
        copied = copy.deepcopy(self)
        if new_text is not None:
            copied.text = new_text
        if new_channel is not None:
            copied.channel_name = new_channel
        return copied


class NotificationBuilder:
    """
    Pattern: Builder (Bonus) — bildirishnoma obyektini bosqichma-bosqich yig'adi.
    """

    def __init__(self) -> None:
        self._type: str = "reminder"
        self._locale: str = "uz"
        self._channel: Channel = ChannelFactory.create("console")
        self._recipient: Recipient | None = None
        self._text: str = ""
        self._decorators: list[str] = []

    def type(self, notif_type: str) -> NotificationBuilder:
        self._type = notif_type.strip().lower()
        return self

    def locale(self, lang: str) -> NotificationBuilder:
        self._locale = lang.strip().lower()
        return self

    def channel(self, channel_or_name: str | Channel) -> NotificationBuilder:
        if isinstance(channel_or_name, Channel):
            self._channel = channel_or_name
        else:
            self._channel = ChannelFactory.create(channel_or_name)
        return self

    def to(self, recipient: Recipient) -> NotificationBuilder:
        self._recipient = recipient
        return self

    def text(self, message: str) -> NotificationBuilder:
        self._text = message
        return self

    def with_decorators(self, decorators: list[str]) -> NotificationBuilder:
        self._decorators = [d.strip().lower() for d in decorators if d.strip()]
        return self

    def with_timestamp(self) -> NotificationBuilder:
        if "timestamp" not in self._decorators:
            self._decorators.append("timestamp")
        return self

    def with_signature(self) -> NotificationBuilder:
        if "signature" not in self._decorators:
            self._decorators.append("signature")
        return self

    def with_encrypt(self) -> NotificationBuilder:
        if "encrypt" not in self._decorators:
            self._decorators.append("encrypt")
        return self

    def with_urgent(self) -> NotificationBuilder:
        if "urgent" not in self._decorators:
            self._decorators.append("urgent")
        return self

    def build(self) -> Notification:
        locale_factory: LocaleFactory = get_locale_factory(self._locale)
        if self._type == "alert":
            return AlertNotification(self._channel, locale_factory, self._text, self._decorators)
        if self._type == "reminder":
            return ReminderNotification(self._channel, locale_factory, self._text, self._decorators)
        if self._type == "promo":
            return PromoNotification(self._channel, locale_factory, self._text, self._decorators)
        raise ValueError(f"Noma'lum bildirishnoma turi: {self._type}")