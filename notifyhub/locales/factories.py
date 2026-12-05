from abc import ABC, abstractmethod


class MessageTemplate(ABC):
    """Abstract Factory mahsuloti interfeysi."""

    @abstractmethod
    def render(self, message: str) -> str:
        pass


class UzAlertTemplate(MessageTemplate):
    def render(self, message: str) -> str:
        return f"⚠️ DIQQAT: {message}"


class UzReminderTemplate(MessageTemplate):
    def render(self, message: str) -> str:
        return f"Eslatma: {message}"


class UzPromoTemplate(MessageTemplate):
    def render(self, message: str) -> str:
        return f"🎁 Aksiya: {message}"


class RuAlertTemplate(MessageTemplate):
    def render(self, message: str) -> str:
        return f"⚠️ ВНИМАНИЕ: {message}"


class RuReminderTemplate(MessageTemplate):
    def render(self, message: str) -> str:
        return f"Напоминание: {message}"


class RuPromoTemplate(MessageTemplate):
    def render(self, message: str) -> str:
        return f"🎁 Акция: {message}"


class EnAlertTemplate(MessageTemplate):
    def render(self, message: str) -> str:
        return f"⚠️ ALERT: {message}"


class EnReminderTemplate(MessageTemplate):
    def render(self, message: str) -> str:
        return f"Reminder: {message}"


class EnPromoTemplate(MessageTemplate):
    def render(self, message: str) -> str:
        return f"🎁 Promo: {message}"


class LocaleFactory(ABC):
    """
    Pattern: Abstract Factory (Majburiy) — bitta til uchun o'zaro mos shablonlar
    oilasini yaratadi (bir xabarda turli tillar aralashib ketmasligi uchun).
    """

    @abstractmethod
    def create_alert_template(self) -> MessageTemplate:
        pass

    @abstractmethod
    def create_reminder_template(self) -> MessageTemplate:
        pass

    @abstractmethod
    def create_promo_template(self) -> MessageTemplate:
        pass


class UzFactory(LocaleFactory):
    def create_alert_template(self) -> MessageTemplate:
        return UzAlertTemplate()

    def create_reminder_template(self) -> MessageTemplate:
        return UzReminderTemplate()

    def create_promo_template(self) -> MessageTemplate:
        return UzPromoTemplate()


class RuFactory(LocaleFactory):
    def create_alert_template(self) -> MessageTemplate:
        return RuAlertTemplate()

    def create_reminder_template(self) -> MessageTemplate:
        return RuReminderTemplate()

    def create_promo_template(self) -> MessageTemplate:
        return RuPromoTemplate()


class EnFactory(LocaleFactory):
    def create_alert_template(self) -> MessageTemplate:
        return EnAlertTemplate()

    def create_reminder_template(self) -> MessageTemplate:
        return EnReminderTemplate()

    def create_promo_template(self) -> MessageTemplate:
        return EnPromoTemplate()


def get_locale_factory(locale: str) -> LocaleFactory:
    factories: dict[str, LocaleFactory] = {
        "uz": UzFactory(),
        "ru": RuFactory(),
        "en": EnFactory(),
    }
    key = locale.strip().lower()
    if key not in factories:
        raise ValueError(f"Qo'llab-quvvatlanmaydigan til: {locale}")
    return factories[key]