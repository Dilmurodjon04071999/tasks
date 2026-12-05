from locales.factories import MessageTemplate
from notifications.base import Notification


class AlertNotification(Notification):
    """Ogohlantirish bildirishnomasi (priority_code = 1)."""
    notification_type = "alert"
    priority_code = 1

    def _get_template(self) -> MessageTemplate:
        return self.locale_factory.create_alert_template()


class ReminderNotification(Notification):
    """Eslatma bildirishnomasi (priority_code = 2)."""
    notification_type = "reminder"
    priority_code = 2

    def _get_template(self) -> MessageTemplate:
        return self.locale_factory.create_reminder_template()


class PromoNotification(Notification):
    """Reklama bildirishnomasi (priority_code = 3)."""
    notification_type = "promo"
    priority_code = 3

    def _get_template(self) -> MessageTemplate:
        return self.locale_factory.create_promo_template()