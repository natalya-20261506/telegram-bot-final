import os
import asyncio
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
ADMIN_ID = int(os.getenv('ADMIN_ID'))

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    
    @dp.message(Command("start"))
    async def start(message: types.Message):
        await message.answer("Привет! Я бот для генерации картинок.")
    
    @dp.message(Command("generate"))
    async def generate(message: types.Message):
        await message.answer("Напишите описание картинки на английском:")
    
    @dp.message()
    async def handle_text(message: types.Message):
        await message.answer(f"Генерирую: {message.text}... (заглушка)")
    
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())