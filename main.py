from aiogram import Bot, Dispatcher, F, types
import asyncio

TOKEN = "ВСТАВ_ТОКЕН"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(F.text == "/start")
async def start(msg: types.Message):
    await msg.answer("⚔️ Фото-батл бот працює!")

async def main():
    await dp.start_polling(bot)

asyncio.run(main())
