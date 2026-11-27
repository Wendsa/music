
import os
import hashlib

from aiohttp import web
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.webhook.aiohttp_server import (
    SimpleRequestHandler,
    setup_application
)

TOKEN = os.getenv("BOT_TOKEN")
BASE_URL = os.getenv("RENDER_EXTERNAL_URL")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is missing!")

if not BASE_URL:
    raise RuntimeError("RENDER_EXTERNAL_URL is missing!")

WEBHOOK_PATH = "/webhook"

WEBHOOK_SECRET = hashlib.sha256(
    TOKEN.encode()
).hexdigest()

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "🎧 Добро пожаловать в Q-Music!\n\n"
        "Музыкальный бот готовится к работе!"
    )


@dp.message(lambda message: message.text == "/help")
async def help_command(message: Message):
    await message.answer(
        "🎵 Q-Music\n"
        "Музыкальный бот. Новые функции скоро!"
    )


async def on_startup(bot: Bot):
    await bot.set_webhook(
        url=f"{BASE_URL}{WEBHOOK_PATH}",
        secret_token=WEBHOOK_SECRET
    )
    print("Q-Music webhook connected!")


async def on_shutdown(bot: Bot):
    await bot.delete_webhook()
    await bot.session.close()


async def health(request):
    return web.Response(text="Q-Music is online!")


def main():
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)

    app = web.Application()

    app.router.add_get("/", health)

    webhook_handler = SimpleRequestHandler(
        dispatcher=dp,
        bot=bot,
        secret_token=WEBHOOK_SECRET
    )

    webhook_handler.register(
        app,
        path=WEBHOOK_PATH
    )

    setup_application(app, dp, bot=bot)

    web.run_app(
        app,
        host="0.0.0.0",
        port=int(os.getenv("PORT", "10000"))
    )


if __name__ == "__main__":
    main()
    
    
  
