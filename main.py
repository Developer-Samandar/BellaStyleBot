from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler
from config import BOT_TOKEN
from handlers.start import start
from handlers.menu import handle_buttons

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # /start komandasi
    app.add_handler(CommandHandler("start", start))

    # Tugmalar (callback)
    app.add_handler(CallbackQueryHandler(handle_buttons))

    print("BellaStyleBot ishga tushdi 🚀")

    app.run_polling()

if __name__ == "__main__":
    main()
