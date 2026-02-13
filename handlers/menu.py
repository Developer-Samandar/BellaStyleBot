from telegram import Update
from telegram.ext import ContextTypes
from keyboards.main_keyboard import main_menu, back_button

async def handle_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data

    if data == "contact":
        await query.edit_message_text(
            "👋 Assalomu alaykum!\n\n"
            "📞 Nomer: +998972553888",
            reply_markup=back_button()
        )

    elif data == "back":
        text = (
            "👋 Assalomu alaykum!\n\n"
            "🏬 Magazin xush kelibsiz!\n\n"
            "⏰ Ish vaqti: 8:30 dan 18:00 gacha\n\n"
            "📸 Instagram: https://instagram.com/yangibozor_276\n"
            "📢 Telegram: https://t.me/YANGIBOZOR276"
        )

        await query.edit_message_text(
            text,
            reply_markup=main_menu(),
            disable_web_page_preview=True
        )

    elif data == "order":
        await query.edit_message_text(
            "🛍 Buyurtma bo‘limi tez orada ishga tushadi.",
            reply_markup=back_button()
        )

    elif data == "cart":
        await query.edit_message_text(
            "🛒 Savatchangiz hozircha bo‘sh.",
            reply_markup=back_button()
        )

    elif data == "location":
        await query.edit_message_text(
            "📍 Joylashuv tez orada qo‘shiladi.",
            reply_markup=back_button()
        )
