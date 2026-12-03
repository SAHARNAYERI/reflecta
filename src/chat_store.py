"""Local, persistent storage for Reflecta conversations."""

from pathlib import Path
import json
import os


CHAT_FILE = Path(__file__).resolve().parent.parent / "data" / "chats.json"


def load_chats():
    try:
        value = json.loads(CHAT_FILE.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {}
    except (OSError, ValueError, TypeError):
        return {}


def save_chats(chats):
    CHAT_FILE.parent.mkdir(parents=True, exist_ok=True)
    temporary = CHAT_FILE.with_suffix(".json.tmp")
    temporary.write_text(
        json.dumps(chats, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    os.replace(temporary, CHAT_FILE)

