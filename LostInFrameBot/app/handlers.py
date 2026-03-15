from aiogram import F, Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart

import app.keyboards as kb

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
        await message.answer(
            "<b><i>Hey, bro!</i></b>🎭\n\n"
            
                "<b>Ты счастливчик, потому что попал в руки к одному из лучших молодёжных фотографов <u>Тюмени</u>! Можешь на меня положиться!</b>\n\n"
            
                "<b>За спиной много съёмок, репортажей и других мероприятий, so that опыта много)</b>\n\n"
            
                "<b>Выбери, что тебя интересует:</b>\n\n"
            
                "<b><i>— фотосет</i></b>\n\n"
            
                "<b><i>— мероприятие</i></b>",
            reply_markup=kb.select_type
        )

@router.callback_query((F.data == "home_message") | (F.data == "back_to_home"))
async def home_message(callback:CallbackQuery):

    await callback.message.edit_text(
            "<b><i>Hey, bro!</i></b>🎭\n\n"
            
                "<b>Ты счастливчик, потому что попал в руки к одному из лучших молодёжных фотографов <u>Тюмени</u>! Можешь на меня положиться!</b>\n\n"
            
                "<b>За спиной много съёмок, репортажей и других мероприятий, so that опыта много)</b>\n\n"
            
                "<b>Выбери, что тебя интересует:</b>\n\n"
            
                "<b><i>— фотосет</i></b>\n\n"
            
                "<b><i>— мероприятие</i></b>",
        reply_markup=kb.select_type
    )

@router.callback_query(F.data == "photeset")
async def show_photoset(callback: CallbackQuery):

    await callback.message.edit_text(
            "<b><i>Твой choice — <u>фотосет</u>!</i></b>\n\n"
            
                "<b>Мне от тебя нужна небольшая анкета:</b>\n\n"
            
                "<b>1. <i>кто по масти</i>♟:</b>\n"
                "<tg-spoiler><b>как тебя <u>зовут</u>, чем <u>занимаешься</u>, какие у тебя <u>увлечения</u>?</b></tg-spoiler>\n"
                "<tg-spoiler><b>так мне будет легче предложить тематику фотосета!</b></tg-spoiler>\n\n"
            
                "<b>2. <i>опиши что хочет твоя душа</i>🩸:</b>\n"
                "<tg-spoiler><b>стиль, настроение, <u>идеи</u>💡</b></tg-spoiler>\n"
                "<tg-spoiler><b><i>(если их нет — не переживай, найдем то, что подойдет именно тебе)</i></b></tg-spoiler>\n\n"
            
                "<b>3. <i>был(а) ли ты на фотосетах до этого?</i></b>\n" 
                "<tg-spoiler><b>если да, то будет отлично, если покажешь и укажешь на то, что тебе понравилось, а что нет</b></tg-spoiler>\n\n"
            
                "<b>Если несколько человек, то заполнить должен каждый из участников. Второй пункт можно не заполнять в таком случае</b>\n\n"
            
                "<b>Ответь на все вопросы и перешли в личку ✉️↓</b>\n"  
                "<tg-spoiler><b>Отвечу as soon as possible</b></tg-spoiler>\n\n"
            
                "<b>Если интересует цена:</b>\n\n"
            
                "<b><i>— прайс 💶</i></b>",
        reply_markup=kb.price_plus_back
    )

@router.callback_query(F.data == "event")
async def show_event(callback: CallbackQuery):

    await callback.message.edit_text(
            "<b><i>Твой choice - <u>мероприятие</u>!</i></b>\n\n"
            
                "<b>Мне от тебя нужна небольшая анкета:</b>\n\n"
            
                "<b>1. <i>кто по масти ♟:</i> -> <tg-spoiler>как зовут</tg-spoiler></b>\n\n"
            
                "<b>2. <i>расскажи что за мероприятие📀</i></b>\n\n"
            
                "<b>3. <i>опиши, какие photos нужны, уточни детали и пришли примеры</i></b>\n\n"
            
                "<b>Ответь на все вопросы и перешли в личку ✉️↓</b>\n"  
                "<tg-spoiler><b>Отвечу as soon as possible</b></tg-spoiler>\n\n"
            
                "<b>Если интересует цена:</b>\n\n"
            
                "<b><i>— прайс 💶</i></b>",
        reply_markup=kb.price_plus_back
    )

@router.callback_query(F.data == "price")
async def get_price(callback: CallbackQuery):

    await callback.message.edit_text(
            "<b><i>ПРАЙС 💶</i></b>\n\n"
            
                "<b>Вся сумма складывается из <i><u>3 факторов</u>:</i></b>\n\n"
            
                "<b><i>— 2500 за работу 🦺</i></b>\n" 
                "<b><i>— 600 за каждого доп человека</i></b>\n" 
                "<b><i>— закрытие услуг по технике 🏗</i></b>\n\n"
            
                "<b>Если фотосет от 6+ человек — скидка 10%</b>\n\n"
            
                "<b>Перед продумкой идеи делается <u>первичный взнос</u></b>\n\n" 
            
                "<b>Предоплата — 35% 👻</b>\n\n"
            
                "<b>Цена может меняться в зависимости от твоего запроса 📸</b>",
        reply_markup=kb.home_plus_back
    )