from channels.base import Channel


class LegacySmsGateway:
    """Tashqi (o'zgartirib bo'lmaydigan) SMS-shlyuz."""

    def send_sms(self, phone: str, payload: bytes, priority_code: int) -> int:
        """Muvaffaqiyatli bo'lsa 200, xato bo'lsa 400 qaytaradi."""
        if not phone or not payload or priority_code not in (1, 2, 3):
            return 400
        return 200


class SmsChannelAdapter(Channel):
    """
    Pattern: Adapter (Majburiy) — LegacySmsGateway ni Channel.send() interfeysiga
    moslashtiradi (matn -> bytes, tur -> priority_code, 200/400 -> True/False).
    """
    name = "sms"

    def __init__(self, gateway: LegacySmsGateway) -> None:
        self._gateway = gateway

    def send(self, recipient: str, text: str, priority_code: int = 2) -> bool:
        payload = text.encode("utf-8")
        status_code = self._gateway.send_sms(
            phone=recipient,
            payload=payload,
            priority_code=priority_code,
        )
        success = status_code == 200
        if success:
            print(f"[SMS → {recipient}] {text}")
        else:
            print(f"[SMS XATO ({status_code}) → {recipient}] {text}")
        return success