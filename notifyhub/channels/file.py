from pathlib import Path
from channels.base import Channel


class FileChannel(Channel):
    """Xabarni faylga yozuvchi kanal."""
    name = "file"

    def __init__(self, file_path: str = "notifications_log.txt") -> None:
        self._path = Path(file_path)

    def send(self, recipient: str, text: str, priority_code: int = 2) -> bool:
        if not recipient or not text:
            return False
        try:
            with self._path.open("a", encoding="utf-8") as f:
                f.write(f"[FILE → {recipient}] {text}\n")
            print(f"[FILE → {recipient}] {text}")
            return True
        except OSError:
            return False