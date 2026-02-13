from telegram import Update
from telegram.ext import ContextTypes
from keyboards.main_keyboard import main_menu

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = (
        "👋 Assalomu alaykum!\n\n"
        "🏬 Magazin xush kelibsiz!\n\n"
        "⏰ Ish vaqti: 8:30 dan 18:00 gacha\n\n"
        "📸 Instagram: https://instagram.com/yangibozor_276\n"
        "📢 Telegram: https://t.me/YANGIBOZOR276"
    )

    await update.message.reply_text(
        text,
        reply_markup=main_menu(),
        disable_web_page_preview=True
    )
