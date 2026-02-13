import os
from dataclasses import dataclass
from dotenv import load_dotenv

# Muhit o'zgaruvchilarini yuklash
load_dotenv()


@dataclass
class BotConfig:
    """Bot konfiguratsiyasi uchun ma'lumotlar sinfi"""

    token: str
    admin_id: int


def get_config() -> BotConfig:
    """Konfiguratsiyani muhit o'zgaruvchilaridan olish"""
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise ValueError("BOT_TOKEN muhit o'zgaruvchilarida topilmadi")

    admin_id = os.getenv("ADMIN_ID")
    if not admin_id:
        raise ValueError("ADMIN_ID muhit o'zgaruvchilarida topilmadi")

    return BotConfig(
        token=token,
        admin_id=int(admin_id),
    )


config = get_config()