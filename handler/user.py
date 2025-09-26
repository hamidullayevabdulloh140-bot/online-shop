from  aiogram.types import Message
from aiogram import Router, F
from aiogram.filters import Command, CommandStart

from buttons import REG_TEXT
from buttons import Register_kb
user_router = Router()

@user_router.message(CommandStart())
async def start(message:Message):

    await message.answer(REG_TEXT, reply_markup=Register_kb)