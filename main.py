import asyncio
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from aiogram import Bot, Dispatcher, F

BOT_TOKEN = "8572701722:AAG9K1XFC_4Reft0CpEdJUUWaFAZCWanStU"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def say_hello(message: Message):
    first_name = message.from_user.first_name
    await message.answer(f"Hello {first_name}! I'm your bot!")

@dp.message(Command("help"))
async def hel_command(message: Message):
    await message.answer("""/start
/help

Use these command!
...
""")

async def main():
    print("Already")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
    