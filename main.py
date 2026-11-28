from aiogram import Bot, Dispatcher, F
import asyncio
from aiogram.types import( Message, ReplyKeyboardMarkup, KeyboardButton, CallbackQuery,InlineKeyboardButton, InlineKeyboardMarkup)
from dotenv  import load_dotenv
import os

load_dotenv()

bot = Bot(token=os.getenv("BOT_TOKEN"))
ADMIN_ID = int(os.getenv("ADMIN_ID"))
dp = Dispatcher()

@dp.message(F.text == '/start')
async def start_bot(message: Message):
    user = message.from_user
    buttons = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='🎞 Genres'), KeyboardButton(text='🔥 Top 3')],
            [KeyboardButton(text='✍️ Feedback'), KeyboardButton(text='❓ Help')],
        ], resize_keyboard=True
    )
    await message.answer(f'Welcome to our bot <b>{user.full_name}</b> ', reply_markup=buttons,parse_mode='HTML')
    await bot.send_message(chat_id=ADMIN_ID ,text=f'new user startded bot {user.full_name} @{user.username}')




@dp.message(F.text == '🎞 Genres')
async def genres(message: Message):
    buttons = InlineKeyboardMarkup(
       inline_keyboard=[
           [InlineKeyboardButton(text='😂 Comedy', callback_data='comedy')],
           [InlineKeyboardButton(text='👻 Horror', callback_data='horror')],
           [InlineKeyboardButton(text='🚀 Sci-Fi', callback_data='schifi')],
           [InlineKeyboardButton(text='🧸 Cartoons', callback_data='cartoon')]
       ]
   )

    await message.answer(f'choise  genres', reply_markup=buttons)


@dp.callback_query(F.data=='comedy')
async def comedy_movie(call: CallbackQuery ):

    buttons = InlineKeyboardMarkup(
       inline_keyboard=[
           [InlineKeyboardButton(text='Home Alone (1990) ⭐ 7.7', callback_data='movie_home_alone')],
           [InlineKeyboardButton(text='scary movie 8.8', callback_data='scary_movie')],
           [InlineKeyboardButton(text='tom and jery in new york', callback_data='tom_and_jery')],
           [InlineKeyboardButton(text='nemodon', callback_data='nemodon_v1')]
       ]
   )
    await call.message.delete()
    await call.message.answer(f'choice your movie ', reply_markup=buttons)
    await call.answer()
    
    

@dp.callback_query(F.data=='movie_home_alone')
async def comedy_mo1(call: CallbackQuery ):
    await call.message.delete()
    await call.message.answer_photo('AgACAgIAAxkBAAIBG2sKo6C1wR9y10OuYPObEoO03QOZAAJMJGsbhOxRSOd0F1mk0Yy9AQADAgADeQADPQQ', 
                                    caption=f'Home Alone (1990) ⭐ 7.7\nАмериканское семейство отправляется из Чикаго в Европу, '
                                    f'но в спешке сборов бестолковые родители забывают дома… одного из своих детей'
                                    f'. Юное создание, однако, не теряется и демонстрирует чудеса изобретательности.'
                                     f' И когда в дом залезают грабители, им приходится не раз пожалеть о встрече с милым крошкой. ')
    await call.answer()
    
@dp.callback_query(F.data=='scary_movie')
async def comedy_mo2(call: CallbackQuery ):
    await call.message.delete()
    await call.message.answer_photo('AgACAgIAAxkBAAIBG2sKo6C1wR9y10OuYPObEoO03QOZAAJMJGsbhOxRSOd0F1mk0Yy9AQADAgADeQADPQQ', 
                                    caption=f'sacary movie\nАмериканское семейство отправляется из Чикаго в Европу, '
                                    f'но в спешке сборов бестолковые родители забывают дома… одного из своих детей'
                                    f'. Юное создание, однако, не теряется и демонстрирует чудеса изобретательности.'
                                     f' И когда в дом залезают грабители, им приходится не раз пожалеть о встрече с милым крошкой. ')
    await call.answer()

@dp.callback_query(F.data=='tom_and_jery')
async def comedy_mo3(call: CallbackQuery ):
    await call.message.delete()
    await call.message.answer_photo('AgACAgIAAxkBAAIBG2sKo6C1wR9y10OuYPObEoO03QOZAAJMJGsbhOxRSOd0F1mk0Yy9AQADAgADeQADPQQ', 
                                    caption=f'tom and jery\nАмериканское семейство отправляется из Чикаго в Европу, '
                                    f'но в спешке сборов бестолковые родители забывают дома… одного из своих детей'
                                    f'. Юное создание, однако, не теряется и демонстрирует чудеса изобретательности.'
                                     f' И когда в дом залезают грабители, им приходится не раз пожалеть о встрече с милым крошкой. ')
    await call.answer()
@dp.callback_query(F.data=='nemodon_v1')
async def comedy_mo4(call: CallbackQuery ):
    await call.message.delete()
    await call.message.answer_photo('AgACAgIAAxkBAAIBG2sKo6C1wR9y10OuYPObEoO03QOZAAJMJGsbhOxRSOd0F1mk0Yy9AQADAgADeQADPQQ', 
                                    caption=f'nemodon v1\nАмериканское семейство отправляется из Чикаго в Европу, '
                                    f'но в спешке сборов бестолковые родители забывают дома… одного из своих детей'
                                    f'. Юное создание, однако, не теряется и демонстрирует чудеса изобретательности.'
                                     f' И когда в дом залезают грабители, им приходится не раз пожалеть о встрече с милым крошкой. ')
    await call.answer()

@dp.callback_query(F.data=='horror')
async def horor_movies(call: CallbackQuery ):

    buttons = InlineKeyboardMarkup(
       inline_keyboard=[
           [InlineKeyboardButton(text='holowen', callback_data='holowen')],
           [InlineKeyboardButton(text='scary movie 8.8', callback_data='scary_movie')],
           [InlineKeyboardButton(text='7 day', callback_data='one_day')],
           [InlineKeyboardButton(text='two day', callback_data='two day')]
       ]
   )
    await call.message.delete()
    await call.message.answer(f'choice your movie ', reply_markup=buttons)
    await call.answer()
    

@dp.callback_query(F.data=='holowen')
async def horor_m1(call: CallbackQuery ):
    await call.message.delete()
    await call.message.answer_photo('AgACAgIAAxkBAAIBGWsKoj9q-S7iaJY_6eAyiytaQHFBAAJCJGsbhOxRSG2QDiJcNuriAQADAgADeQADPQQ', 
                                    caption=f'holowen\nАмериканское семейство отправляется из Чикаго в Европу, '
                                    f'но в спешке сборов бестолковые родители забывают дома… одного из своих детей'
                                    f'. Юное создание, однако, не теряется и демонстрирует чудеса изобретательности.'
                                     f' И когда в дом залезают грабители, им приходится не раз пожалеть о встрече с милым крошкой. ')
    await call.answer()

@dp.callback_query(F.data=='scary_movie')
async def horor_m2(call: CallbackQuery ):
    await call.message.delete()
    await call.message.answer_photo('AgACAgIAAxkBAAIBGWsKoj9q-S7iaJY_6eAyiytaQHFBAAJCJGsbhOxRSG2QDiJcNuriAQADAgADeQADPQQ', 
                                    caption=f'sacary movie\nАмериканское семейство отправляется из Чикаго в Европу, '
                                    f'но в спешке сборов бестолковые родители забывают дома… одного из своих детей'
                                    f'. Юное создание, однако, не теряется и демонстрирует чудеса изобретательности.'
                                     f' И когда в дом залезают грабители, им приходится не раз пожалеть о встрече с милым крошкой. ')
    await call.answer()
    
@dp.callback_query(F.data=='one_day')
async def horor_m3(call: CallbackQuery ):
    await call.message.delete()
    await call.message.answer_photo('AgACAgIAAxkBAAIBGWsKoj9q-S7iaJY_6eAyiytaQHFBAAJCJGsbhOxRSG2QDiJcNuriAQADAgADeQADPQQ', 
                                    caption=f'one day\nАмериканское семейство отправляется из Чикаго в Европу, '
                                    f'но в спешке сборов бестолковые родители забывают дома… одного из своих детей'
                                    f'. Юное создание, однако, не теряется и демонстрирует чудеса изобретательности.'
                                     f' И когда в дом залезают грабители, им приходится не раз пожалеть о встрече с милым крошкой. ')
    await call.answer()
    
@dp.callback_query(F.data=='two_day')
async def horor_m4(call: CallbackQuery ):
    await call.message.delete()
    await call.message.answer_photo('AgACAgIAAxkBAAIBGWsKoj9q-S7iaJY_6eAyiytaQHFBAAJCJGsbhOxRSG2QDiJcNuriAQADAgADeQADPQQ', 
                                    caption=f'two day\nАмериканское семейство отправляется из Чикаго в Европу, '
                                    f'но в спешке сборов бестолковые родители забывают дома… одного из своих детей'
                                    f'. Юное создание, однако, не теряется и демонстрирует чудеса изобретательности.'
                                     f' И когда в дом залезают грабители, им приходится не раз пожалеть о встрече с милым крошкой. ')
    await call.answer()



@dp.callback_query(F.data=='schifi')
async def schifi_movie(call: CallbackQuery ):

    buttons = InlineKeyboardMarkup(
       inline_keyboard=[
           [InlineKeyboardButton(text='Home live', callback_data='Home_live')],
           [InlineKeyboardButton(text='endgame', callback_data='Home_live2')],
           [InlineKeyboardButton(text='doom', callback_data='Home_live2')],
           
       ]
   )
    await call.message.delete()
    await call.message.answer(f'choice your movie ', reply_markup=buttons)
    await call.answer()
    

@dp.callback_query(F.data=='Home_live')
async def schifi_m1(call: CallbackQuery ):
    await call.message.answer_photo('AgACAgIAAxkBAAIBGmsKowWRJ5DMNGNJZ7Pxs8Bg8ENRAAJHJGsbhOxRSGnmFNFX8f7aAQADAgADeQADPQQ', 
                                    caption=f'Home live\nАмериканское семейство отправляется из Чикаго в Европу, '
                                    f'но в спешке сборов бестолковые родители забывают дома… одного из своих детей'
                                    f'. Юное создание, однако, не теряется и демонстрирует чудеса изобретательности.'
                                     f' И когда в дом залезают грабители, им приходится не раз пожалеть о встрече с милым крошкой. ')
    await call.answer()                                    
@dp.callback_query(F.data=='Home_live1')
async def schifi_m1(call: CallbackQuery ):
    await call.message.answer_photo('AgACAgIAAxkBAAIBGmsKowWRJ5DMNGNJZ7Pxs8Bg8ENRAAJHJGsbhOxRSGnmFNFX8f7aAQADAgADeQADPQQ', 
                                    caption=f'Home live\nАмериканское семейство отправляется из Чикаго в Европу, '
                                    f'но в спешке сборов бестолковые родители забывают дома… одного из своих детей'
                                    f'. Юное создание, однако, не теряется и демонстрирует чудеса изобретательности.'
                                     f' И когда в дом залезают грабители, им приходится не раз пожалеть о встрече с милым крошкой. ')
    await call.answer()
@dp.callback_query(F.data=='Home_live2')
async def schifi_m1(call: CallbackQuery ):
    await call.message.answer_photo('AgACAgIAAxkBAAIBGmsKowWRJ5DMNGNJZ7Pxs8Bg8ENRAAJHJGsbhOxRSGnmFNFX8f7aAQADAgADeQADPQQ', 
                                    caption=f'Home live\nАмериканское семейство отправляется из Чикаго в Европу, '
                                    f'но в спешке сборов бестолковые родители забывают дома… одного из своих детей'
                                    f'. Юное создание, однако, не теряется и демонстрирует чудеса изобретательности.'
                                     f' И когда в дом залезают грабители, им приходится не раз пожалеть о встрече с милым крошкой. ')
    await call.answer()



@dp.callback_query(F.data=='cartoon')
async def cartoon_movie(call: CallbackQuery ):

    buttons = InlineKeyboardMarkup(
       inline_keyboard=[
           [InlineKeyboardButton(text='Kung Fu Panda (2008) ⭐ 7.6', callback_data='kung')],
           [InlineKeyboardButton(text='Cars (2006) ⭐ 7.3', callback_data='iam_kid')],
           
       ]
   )
    await call.message.delete()
    await call.message.answer(f'choice your movie ', reply_markup=buttons)
    
    

@dp.callback_query(F.data=='kung')
async def cartoon_m1(call: CallbackQuery ):
    await call.message.answer_photo('AgACAgIAAxkBAAIBGGsKogHUnWof3uze7_F2apusPIZGAAJAJGsbhOxRSCYtq6Am0mKTAQADAgADeQADPQQ', 
                                    caption=f'Kung Fu Panda (2008) ⭐ 7.6\nАмериканское семейство отправляется из Чикаго в Европу, '
                                    f'но в спешке сборов бестолковые родители забывают дома… одного из своих детей'
                                    f'. Юное создание, однако, не теряется и демонстрирует чудеса изобретательности.'
                                     f' И когда в дом залезают грабители, им приходится не раз пожалеть о встрече с милым крошкой. ')
    await call.answer()
    
@dp.callback_query(F.data=='iam_kid')
async def cartoon_m2(call: CallbackQuery ):
    await call.message.answer_photo('AgACAgIAAxkBAAIBGGsKogHUnWof3uze7_F2apusPIZGAAJAJGsbhOxRSCYtq6Am0mKTAQADAgADeQADPQQ', 
                                    caption=f'Cars (2006) ⭐ 7.3\n best cartoon ')
    await call.answer()
    
    



@dp.message(F.text == '🔥 Top 3')
async def top_3(message: Message):
    buttons = InlineKeyboardMarkup(
       inline_keyboard=[
           [InlineKeyboardButton(text='Home Alone (1990) ⭐ 7.7', callback_data='movie_home_alone')],
           [InlineKeyboardButton(text='holowen', callback_data='holowen')],
           [InlineKeyboardButton(text='Home live', callback_data='Home_live')],
       ]
   )
    await message.answer(f'choise  top movies', reply_markup=buttons)
    

@dp.message(F.text == '✍️ Feedback')
async def feedback(message: Message):
    await message.answer(f'Write your feedback, start with the word feedback:')


@dp.message(F.text == '❓ Help')
async def help(message: Message):
    await message.answer(f'start bot /start or get out of my bot')    
    
@dp.message(F.text.lower().startswith('feedback:'))
async def feedback(message: Message):
    await message.forward(chat_id=ADMIN_ID)

    await message.answer(f'Thank you! ❤️')
    
    
    
@dp.message(F.photo)
async def photo(message: Message):
    print(message.photo[-1].file_id)
    

@dp.message()
async def help(message: Message):
    await message.answer(f'I don t understand 🤷 Use the buttons.')  

async def main():
    print('Bot started ')
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())

