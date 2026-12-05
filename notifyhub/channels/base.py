from abc import ABC, abstractmethod


class Channel(ABC):
    """
    Pattern: Bridge (Realizatsiya) — bildirishnoma turlaridan mustaqil
    rivojlanuvchi yetkazish kanali interfeysi.
    """
    name: str = "base"

    @abstractmethod
    def send(self, recipient: str, text: str, priority_code: int = 2) -> bool:
        pass


class ChannelFactory:
    """Pattern: Factory Method (Bonus) — nomiga ko'ra tegishli Channel obyektini yaratadi."""

    @staticmethod
    def create(channel_name: str, file_path: str = "notifications_log.txt") -> Channel:
        from channels.console import ConsoleChannel
        from channels.file import FileChannel
        from channels.telegram import TelegramChannel
        from channels.sms_adapter import LegacySmsGateway, SmsChannelAdapter

        key = channel_name.strip().lower()
        if key == "console":
            return ConsoleChannel()
        if key == "file":
            return FileChannel(file_path=file_path)
        if key == "telegram":
            return TelegramChannel()
        if key == "sms":
            return SmsChannelAdapter(LegacySmsGateway())
        raise ValueError(f"Noma'lum kanal: {channel_name}")