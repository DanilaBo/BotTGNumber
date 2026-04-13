import random
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import asyncio

TOKEN = '8734716898:AAGOuq2N-0P0AOpX215lYetbPp3AcWRIzeI'

# Настройка прокси MTProto
PROXY = {
    'scheme': 'mtproto',  # тип прокси
    'hostname': 'tg.towersflowers.com',
    'port': 443
}

bot = Bot(token=TOKEN, proxy=PROXY)
dp = Dispatcher()

games = {}


@dp.message(Command('start'))
async def start(message: types.Message):
    number = random.randint(1, 100)
    games[message.chat.id] = number
    await message.answer('Я загадал число от 1 до 100. Угадай!')


@dp.message()
async def guess(message: types.Message):
    chat_id = message.chat.id

    if chat_id not in games:
        await message.answer('Напиши /start чтобы начать игру')
        return

    if not message.text.isdigit():
        await message.answer('Введи число!')
        return

    user_num = int(message.text)
    secret = games[chat_id]

    if user_num == secret:
        await message.answer(f'🎉 Угадал! Число было {secret}. Напиши /start чтобы сыграть еще')
        del games[chat_id]
    elif user_num < secret:
        await message.answer('Больше 🔼')
    else:
        await message.answer('Меньше 🔽')


async def main():
    print('Бот запущен')
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())