import json
import os
from pathlib import Path

LOCALIZATION_DIR = Path(__file__).parent / "ar"


class LocalizationManager:
    _instance = None
    _messages: dict[str, str] = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(LocalizationManager, cls).__new__(cls)
            cls._instance._load_messages()
        return cls._instance

    def _load_messages(self):
        if not LOCALIZATION_DIR.exists():
            return

        for filename in os.listdir(LOCALIZATION_DIR):
            if filename.endswith(".json"):
                filepath = LOCALIZATION_DIR / filename
                with open(filepath, "r", encoding="utf-8") as f:
                    try:
                        data = json.load(f)
                        self._messages.update(data)
                    except json.JSONDecodeError:
                        pass

    def get_message(self, key: str, **kwargs) -> str:
        message = self._messages.get(key, key)
        if kwargs:
            try:
                return message.format(**kwargs)
            except KeyError:
                return message
        return message

# Helper function
def get_message(key: str, **kwargs) -> str:
    return LocalizationManager().get_message(key, **kwargs)
