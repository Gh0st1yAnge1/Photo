from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


#приветственное сообщение
select_type = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Фотосет", callback_data="photeset"),
    InlineKeyboardButton(text="Мероприятие", callback_data="event")]
])


#сообщение про меро/фотосет
price_plus_back = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Прайс", callback_data="price")],
     [InlineKeyboardButton(text="Написать фотографу", url="https://t.me/Dyniks_help")],
    [InlineKeyboardButton(text="<-- Назад", callback_data="back_to_home")]
])

#сообщение с прайсом
home_plus_back = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="В начало", callback_data="home_message")],
[InlineKeyboardButton(text="Написать фотографу", url="https://t.me/Dyniks_help")]
])