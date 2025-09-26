from aiogram.types import Message, ReplyKeyboardMarkup, ReplyKeyboardRemove
from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext


from states import Register
from buttons import REG_TEXT
from buttons import Register_kb, phone_kb
from filters import validate_fullname, validate_phone
user_router = Router()

@user_router.message(CommandStart())
async def start(message: Message):
    await message.answer(REG_TEXT, reply_markup=Register_kb)

@user_router.message(F.text == "Ro'yxatdan o'tish")
async def start_register(message: Message, state: FSMContext): 
    await state.set_state(Register.name)
    await message.answer(
        text="✏️ Iltimos, ismingiz va familiyangizni kiriting (Masalan: Ali Valiyev):",
        reply_markup=ReplyKeyboardRemove()
    )

@user_router.message(Register.name)
async def get_name(message: Message, state: FSMContext):
    if validate_fullname(message.text):
        await state.update_data(name=message.text)
        await state.set_state(Register.phone)
        await message.answer(
            text="📞 Iltimos, telefon raqamingizni kiriting.\nMasalan: +998901234567",
            reply_markup=phone_kb
        )
    else:
        await message.answer("Iltimos, ism va familiyani to'g'ri formatda kiriting! (Masalan: Ali Valiyev)")

@user_router.message(Register.phone)
async def get_phone(message: Message, state: FSMContext):
    if message.contact:
        phone = message.contact.phone_number
    else:
        if validate_phone(message.text):
            phone = message.text
        else:
            await message.answer("Iltimos, telefon raqamingizni to'g'ri formatda kiriting!")

    
    await state.update_data(phone=phone)
    await message.answer("Ro'yxatdan o'tish muvaffaqiyatli yakunlandi!", reply_markup=ReplyKeyboardRemove())
    await state.clear()
