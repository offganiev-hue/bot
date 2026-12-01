from aiogram import Bot,Dispatcher,F
from aiogram.types import Message,ReplyKeyboardMarkup,KeyboardButton,InlineKeyboardMarkup,InlineKeyboardButton
from dotenv import load_dotenv
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
import asyncio
import os
from model import connect,add_db,create_tables,get_events
load_dotenv()

bot = Bot(token=os.getenv('BOT_TOKEN'))

dp = Dispatcher()

class state_event(StatesGroup):
    title = State()
    description = State()
    price = State()


@dp.message(F.text == '/start')
async def start_bot(message: Message):
    buttons = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='📅 View Events'),KeyboardButton(text='🎟 My Bookings')],
            [KeyboardButton(text='➕ Add Event')]
            
        ],resize_keyboard=True
    )
    await message.answer(f'hi welcome our bot {message.from_user.full_name}', reply_markup=buttons)

@dp.message(F.text == '➕ Add Event')
async def add_item(message: Message, state: FSMContext):

    await message.answer(f'send title: ')
    await state.set_state(state_event.title)


@dp.message(F.text == '📅 View Events')
async def view_events(message: Message):
    events = await get_events()
    if not events:
        await message.answer('No events found.')
        return

    buttons = []
    for event in events:
        event_id, title, description, price = event[:4]
        buttons.append([InlineKeyboardButton(text=f'{title} - {price}tjs',callback_data=f'event:{event_id}')])

    await message.answer('Available events:',reply_markup=InlineKeyboardMarkup(inline_keyboard=buttons))



@dp.message(state_event.title)  
async def get_item_title(message: Message, state: FSMContext):
    await state.update_data(title=message.text)
    await message.answer(f'send description: ')
    await state.set_state(state_event.description)  


@dp.message(state_event.description)
async def get_item_title(message: Message, state: FSMContext):
    await state.update_data(description=message.text)
    await message.answer(f'send peice')
    await state.set_state(state_event.price)    

@dp.message(state_event.price) 
async def get_item_title(message: Message, state: FSMContext):
    price = float(message.text)
    await state.update_data(price=price)
    data = await state.get_data()

    result = await add_db(
        data['title'], data['description'], data['price'], None
    )
    if result:
        await message.answer('aded success')
    else:
        await message.answer('not added.')
    await state.clear()

async def main():
    print('bot started')
    await connect()
    await create_tables()
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())