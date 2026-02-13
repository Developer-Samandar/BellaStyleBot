from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def main_menu():
    keyboard = [
        [InlineKeyboardButton("🛍 Buyurtma berish", callback_data="order")],
        [InlineKeyboardButton("🛒 Savatcha", callback_data="cart")],
        [InlineKeyboardButton("📞 Nomer", callback_data="contact")],
        [InlineKeyboardButton("📍 Joylashuv", callback_data="location")]
    ]
    return InlineKeyboardMarkup(keyboard)


def back_button():
    keyboard = [
        [InlineKeyboardButton("⬅️ Qaytish", callback_data="back")]
    ]
    return InlineKeyboardMarkup(keyboard)
