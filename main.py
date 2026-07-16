import logging 
import asyncio
from aiogram import Bot,Dispatcher,F
from aiogram.filters import Command,CommandStart,StateFilter
from aiogram.fsm.state import StatesGroup,State
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.context import FSMContext
from information import *
from config import *
from buttons import *
dp = Dispatcher()
chanel_id = -1003824574630
logging.basicConfig(level=logging.INFO)
class Register(StatesGroup):
    login = State()
    parol = State()
    ism = State()
    coin = State()
    group = State()

async def is_user_in_chanel(user_id: int):
    try:
        member = await bot.get_chat_member(chat_id=chanel_id, user_id=user_id)
        return member.status in ["member","adminstrator","creator"]
    except Exception:
        return False
@dp.message(CommandStart())
async def hello_handler(msg:Message):
    if not await is_user_in_chanel(msg.from_user.id):
        await msg.answer("siz kanalga obuna bo'lmagansiz",reply_markup=chanel_keyboard)
        return
    else:
        await msg.answer(f"Salom {msg.from_user.full_name}\nBotimizga hushkelibsiz Bu botdan to'liq foydalanish uchun /register o'ting va login va parolingizni kiriting!")

@dp.message(Command("register"))
async def register_handler(msg:Message):
    await msg.answer("Siz avval bu botdan ro'yhatdan o'tganmisiz?",reply_markup=inline_button)

@dp.callback_query()
async def in_button_handler(call: CallbackQuery,    state:FSMContext):
    word = call.data
    if word =="FOYDALANILMAGAN":
        await call.message.answer("Salom Ro'yhatdan o'tish boshlandi\Ismingizni kiriting kiriting")
    elif word =="FOYDALANILGAN":
        await call.message.answer("login kiriting:")
        await state.set_state(Register.login)


@dp.message(StateFilter(Register.login))
async def pasword_handler(msg:Message, state: FSMContext):
    list_login = msg.text.strip()

    for ism, malumot in old_users.items():
        if malumot[0]["ID"] == list_login:
            await state.update_data(login=ism)
            await msg.answer("Login to'g'ri. Endi parolni kiriting.")
            await state.set_state(Register.parol)
            return

    await msg.answer(
        "Bunday ID topilmadi.\nIltimos, qaytadan ro'yxatdan o'ting.",
        reply_markup=inline_button
    )

@dp.message(StateFilter(Register.parol))
async def pasword_handler(msg:Message, state: FSMContext):
    data = await state.get_data()
    login = data["login"]   
    parol = msg.text
    if old_users[login][0]["Parol"] == parol:
        await state.update_data(parol=parol)
        data = await state.get_data()
        await msg.answer("✅ Parol to'g'ri.")
        await msg.answer("Akkauntga kirildi.")
        await msg.answer(f"Siz haqingizdagi  malumotlar\nIsmingiz: {data['login']}\nYoshingiz: {old_users[data['login']][0]["yoshi"]}\nCoin: {old_users[data['login']][0]["coin"]}\nGuruh: {old_users[data['login']][0]["guruh"]}")
    else:
        await msg.answer("❌ Parol noto'g'ri.",reply_markup=inline_button)

if __name__ =="__main__":
    asyncio.run(dp.start_polling(bot))