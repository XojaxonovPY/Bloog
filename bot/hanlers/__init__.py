from bot.dispatcher import dp
from bot.hanlers.instagram import instagram
from bot.hanlers.main_handler import main
from bot.hanlers.youtube import you_tobe
from bot.hanlers.musik_name import music_bot

dp.include_routers(
    *[main,instagram,you_tobe,music_bot]
)