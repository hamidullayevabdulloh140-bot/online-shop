from  aiogram.types import Message
from aiogram import Router, F
from aiogram.filters import Command, CommandStart
from buttons import REG_TEXT

user_router = Router()

@user_router.message(CommandStart("start"))
async def start(message:Message):

    await message.answer(REG_TEXT)