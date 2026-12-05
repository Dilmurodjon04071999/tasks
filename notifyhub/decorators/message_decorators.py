from abc import ABC, abstractmethod
import base64
from datetime import datetime


class MessageComponent(ABC):
    """Pattern: Decorator (Majburiy) — xabar matnini ketma-ket qayta ishlash interfeysi."""

    @abstractmethod
    def get_text(self) -> str:
        pass


class PlainMessage(MessageComponent):
    """Asosiy (o'ralmagan) xabar komponenti."""

    def __init__(self, text: str) -> None:
        self._text = text

    def get_text(self) -> str:
        return self._text


class MessageDecorator(MessageComponent):
    """Bazaviy dekorator — boshqa obyekt yoki PlainMessage ni o'raydi."""

    def __init__(self, component: MessageComponent) -> None:
        self._component = component

    @abstractmethod
    def get_text(self) -> str:
        pass


class TimestampDecorator(MessageDecorator):
    """Xabar oxiriga sana va vaqt belgisini qo'shadi."""

    def get_text(self) -> str:
        now = datetime.now().strftime("%d.%m.%Y %H:%M")
        return f"{self._component.get_text()} [{now}]"


class SignatureDecorator(MessageDecorator):
    """Xabar oxiriga imzo qo'shadi."""

    def __init__(self, component: MessageComponent, signature: str = "— NotifyHub jamoasi") -> None:
        super().__init__(component)
        self._signature = signature

    def get_text(self) -> str:
        return f"{self._component.get_text()} {self._signature}"


class EncryptDecorator(MessageDecorator):
    """Xabar matnini Base64 formatida shifrlaydi."""

    def get_text(self) -> str:
        encoded = base64.b64encode(self._component.get_text().encode("utf-8")).decode("ascii")
        return f"[ENC] {encoded}"


class UrgentDecorator(MessageDecorator):
    """Matnni katta harflarga o'tkazadi va 🔴 belgisini qo'shadi."""

    def get_text(self) -> str:
        return f"🔴 {self._component.get_text().upper()}"


def apply_decorators(text: str, decorators: list[str] | None) -> str:
    """Berilgan ro'yxat tartibida dekoratorlarni matnga qo'llaydi."""
    current: MessageComponent = PlainMessage(text)
    if not decorators:
        return current.get_text()

    for raw_name in decorators:
        name = raw_name.strip().lower()
        if not name:
            continue
        if name == "timestamp":
            current = TimestampDecorator(current)
        elif name == "signature":
            current = SignatureDecorator(current)
        elif name == "encrypt":
            current = EncryptDecorator(current)
        elif name == "urgent":
            current = UrgentDecorator(current)
        else:
            raise ValueError(f"Noma'lum dekorator: {raw_name}")

    return current.get_text()