from aiogram import Bot,Dispatcher,F
from aiogram.types import Message,ReplyKeyboardMarkup,KeyboardButton,InlineKeyboardMarkup,InlineKeyboardButton,CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup,State
from aiogram.fsm.storage.memory import SimpleEventIsolation
import asyncio
from model import connect,create_tables,insert_vac,show_vacancy
import os
from dotenv import load_dotenv

load_dotenv()

bot = Bot(token=os.getenv('BOT_TOKEN'))
dp = Dispatcher(events_isolation=SimpleEventIsolation())

class Add_vacancy(StatesGroup):
    title = State()
    company = State()
    salary = State()

@dp.message(F.text == '/start')
async def start_bot(message: Message,state: FSMContext):
    await state.clear()
    key = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='💼 Vacancies'),KeyboardButton(text='📄 My applications')],
            [KeyboardButton(text='➕ Add vacancy')]
        ],resize_keyboard=True
    )
    await message.answer(f"welcome to our bot {message.from_user.full_name}",reply_markup=key)

@dp.message(F.text == "➕ Add vacancy")
async def s_vacancy(message: Message,state: FSMContext):
    await state.clear()
    await state.set_state(Add_vacancy.title)
    await message.answer("enter your title for add")

@dp.message(Add_vacancy.title)
async def add_title(message: Message,state: FSMContext):
    if not message.text:
        await message.answer("enter title:")
        return

    await state.update_data(title=message.text)
    await state.set_state(Add_vacancy.company)
    await message.answer("enter company name:")

@dp.message(Add_vacancy.company)
async def add_company(message: Message,state: FSMContext):
    if not message.text:
        await message.answer("enter company name:")
        return

    await state.update_data(company=message.text)
    await state.set_state(Add_vacancy.salary)
    await message.answer("enter salary:")

@dp.message(Add_vacancy.salary)
async def add_salary(message: Message,state: FSMContext):
    try:
        salary = float(message.text)

        await state.update_data(salary=salary)
        data = await state.get_data()
        await insert_vac(data["title"],data["company"],data["salary"])
    except Exception as e:
        print(e,'wrong on added')
        await message.answer("error, try again")
        return

    await state.clear()
    await message.answer(f'added success\n\nTitle: {data["title"]}\nCompany: {data["company"]}\nSalary: {data["salary"]} TJS')



@dp.message(F.text == '💼 Vacancies')
async def view_vac(message: Message,state: FSMContext):
    await state.clear()
    try:
        vac = await show_vacancy()
    except Exception as e:
        print(e)
        await message.answer('database error')
        return

    if not vac:
        await message.answer('no vac found.')
        return

    buttons = []
    for event in vac:
        event_id,title,company,salary = event[:4]
        buttons.append([InlineKeyboardButton(text=f'{title} - {salary}tjs',callback_data=f'event:{event_id}')])

    await message.answer('Vacancies:',reply_markup=InlineKeyboardMarkup(inline_keyboard=buttons))



@dp.message(F.text == "📄 My applications")
async def s_vacancy(message: Message,state: FSMContext):

    await message.answer("sory i dont create this opshen")
async def main():
    await connect()
    await create_tables()
    print('bot started')
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())