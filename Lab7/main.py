import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from dotenv import load_dotenv

load_dotenv()  # зчитує змінні з файлу .env

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("Не знайдено BOT_TOKEN. Створіть файл .env за прикладом .env.example")

dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(f"Привіт, {message.from_user.first_name}! Напиши щось, і я повторю 🙂")

@dp.message()
async def echo(message: types.Message):
    if message.text:
        await message.answer(message.text)
    else:
        await message.answer("Я вмію повторювати лише текст.")

async def main():
    logging.basicConfig(level=logging.INFO)
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)

if __name__ == "__main__":  # точка входу
    asyncio.run(main())