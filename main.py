from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from button import All_Farms , All_1L_Block
from farm import FARMS
from block import Block1L
from aiogram import Dispatcher
from aiogram.types import CallbackQuery
import asyncio


TOKEN = "8772844677:AAEJouAcQaIS99Hb5HQT1VTh8fW9GScwexE"

bot = Bot(TOKEN)
dp = Dispatcher()

# --- /start ---
@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("___👋Привіт👋___")
    await message.answer(
        "Я бот який розповість вам про Block Tycoon\n"
        "Я маю інформацію про більшу частину ферм які є у цій грі (які я сам використовував)\n"
        "Натисни для продовження: /farm_info /game_info /life_info /block_info  /image_info"
    )

# --- farm_info ---
@dp.message(Command("farm_info"))
async def farm_info(message: Message):
    await message.answer('Це усі (готові!) ферми які є в грі:', reply_markup=All_Farms)

# --- обробка  ---
@dp.callback_query()
async def farm_callback(callback: CallbackQuery):
    farm_key = callback.data
    block_key = callback.data

    if farm_key in FARMS:
        await callback.message.answer("Обробляю ваш запит... ⏳")
        await asyncio.sleep(1.5)
        await callback.message.answer(FARMS[farm_key])

    if block_key in Block1L:
        await callback.message.answer("Обробляю ваш запит... ⏳")
        await asyncio.sleep(1.5)
        await callback.message.answer(Block1L[block_key])




# --- block_info ---
@dp.message(Command("block_info"))
async def game_info(message: Message):
    await message.answer("Збираю інформацію про гру... ⏳")
    await asyncio.sleep(1)
    await message.answer('Блоки є головною темою гри. Блоки можна класифікувати як все,'
                         ' що можна розмістити на землі, або все, що можна зламати'
                         'блоки 1-го переродженя',reply_markup=All_1L_Block)
# --- game_info ---
@dp.message(Command("game_info"))
async def game_info(message: Message):
    await message.answer("Збираю інформацію про гру... ⏳")
    await asyncio.sleep(1)
    await message.answer(
        'Block Tycoon — це гра для створення магнатів, створена Alons Studio.\n'
        'Вам дано ділянку, 100 доларів, деревяний кирку та бруківку.\n'
        'Бруківка генерує блоки, які потім можна продати на касових блоках.\n'
        'Ви можете купити цілі ферми або окремі блоки для створення власних.\n'
        'Так ще є переродженя та з 1-го по 8-ме будуть відкриватися нові блоки та ферми.'
    )

# --- Live ---
@dp.message(Command("life_info"))
async def life_info(message: Message):
    await message.answer("В розробці 😅😅😅")





# --- start_bot ---
async def main():
    print("Бот запущений і чекає на повідомлення...")
    await dp.start_polling(bot)

if name == "main":
    asyncio.run(main())