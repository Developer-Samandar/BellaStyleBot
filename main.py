import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

# Handlerlarni import qilish
from handlers.start import router as start_router
from handlers.menu import router as menu_router
from config import config

# Loglashni sozlash
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


async def main():
    """Botni ishga tushiruvchi asosiy funksiya"""

    # Bot obyektini dastlabki xususiyatlar bilan yaratish
    bot = Bot(
        token=config.token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    # Dispetcherni ishga tushirish
    dp = Dispatcher()

    # Routerlarni ro'yxatdan o'tkazish
    dp.include_router(start_router)
    dp.include_router(menu_router)

    # Botni polling rejimida ishga tushirish
    logger.info("Bot ishga tushirilmoqda...")
    try:
        await dp.start_polling(bot)
    except KeyboardInterrupt:
        logger.info("Bot foydalanuvchi tomonidan to'xtatildi")
    except Exception as e:
        logger.error(f"Xatolik yuz berdi: {e}")
    finally:
        await bot.session.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot to'xtatildi!")
