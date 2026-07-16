from aiogram.types import (InlineKeyboardMarkup,
                           InlineKeyboardButton,
                           ReplyKeyboardMarkup,
                           KeyboardButton)

inline_button = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="FOYDALANILGAN", callback_data="FOYDALANILGAN")],
    [InlineKeyboardButton(text="FOYDALANILMAGAN", callback_data="FOYDALANILMAGAN")]
])
chanel_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="1-kanal",url="https://t.me/+m24WFLF4kltmNWMy")]
])