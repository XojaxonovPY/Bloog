import asyncio
import logging
import sys
from aiogram import Bot
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import BotCommand

from bot.hanlers.main_handler import CustomMiddleware
from utils.env_data import BotConfig
from bot.hanlers import *
from db import db

# db.init()
# asyncio.run(db.create_all())

TOKEN = BotConfig.TOKEN


async def set_bot_commands(bot: Bot):
    commands = [BotCommand(command="/start", description="Starting bot.")]
    await bot.set_my_commands(commands=commands)


async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp.message.outer_middleware(CustomMiddleware())
    await set_bot_commands(bot)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
