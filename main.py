import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Добро пожаловать в YZFilmCast!\n\n"
        "Здесь вы сможете создать анкету актёра, "
        "загрузить фотографии и видеовизитку, "
        "а также подавать заявки на кастинги.\n\n"
        "Скоро мы откроем регистрацию!"
    )


async def main():
    if not TOKEN:
        raise RuntimeError("Не найден BOT_TOKEN в файле .env")

    bot = Bot(token=TOKEN)
    print("YZFilmCast запущен!")

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
