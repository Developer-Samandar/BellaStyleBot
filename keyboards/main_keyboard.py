from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def get_main_keyboard():
    """Asosiy menyu tugmalarini yaratish"""
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🍽️ Menyu", callback_data="menu"),
            InlineKeyboardButton(text="🛒 Savatcham", callback_data="cart")
        ],
        [
            InlineKeyboardButton(text="📞 Aloqa", callback_data="contact"),
            InlineKeyboardButton(text="📍 Manzil", callback_data="location")
        ],
        [
            InlineKeyboardButton(text="⏰ Ish vaqti", callback_data="hours")
        ]
    ])
    return keyboard


def get_back_keyboard():
    """Asosiy menyuga qaytish tugmasini yaratish"""
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⬅️ Asosiy menyuga qaytish", callback_data="back")]
    ])
    return keyboard