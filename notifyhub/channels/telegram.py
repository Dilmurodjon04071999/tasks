from channels.base import Channel


class TelegramChannel(Channel):
    """Telegram orqali yuborishni imitatsiya qiluvchi kanal."""
    name = "telegram"

    def send(self, recipient: str, text: str, priority_code: int = 2) -> bool:
        if not recipient or not text:
            return False
        print(f"[TELEGRAM → {recipient}] {text}")
        return True