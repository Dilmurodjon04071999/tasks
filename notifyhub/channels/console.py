from channels.base import Channel


class ConsoleChannel(Channel):
    """Xabarni konsolga chiqaruvchi kanal."""
    name = "console"

    def send(self, recipient: str, text: str, priority_code: int = 2) -> bool:
        if not recipient or not text:
            return False
        print(f"[CONSOLE → {recipient}] {text}")
        return True