from abc import ABC, abstractmethod
from channels.base import Channel
from decorators.message_decorators import apply_decorators
from locales.factories import LocaleFactory, MessageTemplate


class Notification(ABC):
    """
    Pattern: Bridge (Abstraksiya) — bildirishnoma turi va yetkazish kanalini
    bir-biridan mustaqil bog'laydi.
    """
    notification_type: str = "base"
    priority_code: int = 2

    def __init__(
        self,
        channel: Channel,
        locale_factory: LocaleFactory,
        message: str,
        decorators: list[str] | None = None,
    ) -> None:
        self.channel = channel
        self.locale_factory = locale_factory
        self.message = message
        self.decorators = decorators or []

    @abstractmethod
    def _get_template(self) -> MessageTemplate:
        pass

    def build_final_text(self) -> str:
        rendered = self._get_template().render(self.message)
        return apply_decorators(rendered, self.decorators)

    def deliver(self, recipient_contact: str) -> tuple[bool, str]:
        final_text = self.build_final_text()
        ok = self.channel.send(
            recipient=recipient_contact,
            text=final_text,
            priority_code=self.priority_code,
        )
        return ok, final_text