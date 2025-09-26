from aiogram import Bot,Dispatcher
from database import env 
from handler import user_router,admin_router

import logging
import asyncio

dp = Dispatcher()

async def main():
    bot = Bot(env.str("TOKEN"))
    dp.include_router(user_router)
    dp.include_router(admin_router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
