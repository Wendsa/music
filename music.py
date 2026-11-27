
import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "🎧 Добро пожаловать в Q-Music!\n\n"
        "Здесь скоро появится твоя музыкальная библиотека."
    )


async def main():
    print("Q-Music запущен!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
  
