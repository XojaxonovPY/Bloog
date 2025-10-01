from aiogram import Router, BaseMiddleware
from aiogram.filters import CommandStart
from aiogram.types import Message, InlineKeyboardButton

from bot.buttons.inline import build_inline_buttons
from bot.buttons.reply import reply_button_builder
from db.modele import User, Channels

main = Router()


async def save_user(**kwargs):
    user = await User.get(User.user_id, kwargs.get('user_id'))
    if not user:
        await User.create(**kwargs)


@main.message(CommandStart())
async def start(message: Message):
    user = {
        'user_id': message.chat.id,
        'first_name': message.chat.first_name,
        'last_name': message.chat.last_name,
        'username': message.chat.username,
    }
    await save_user(**user)
    text = ['▶️ You tobe', ' 📷 Instagram', '🔎 Searching']
    markup = await reply_button_builder(text, (2, 1))
    await message.answer("Musiqa botga hush kelibsiz:", reply_markup=markup)


class CustomMiddleware(BaseMiddleware):
    async def __call__(self, handler, event: Message, data: dict):
        user_id = event.chat.id
        channels: list = await Channels.get_all()
        not_join_channels = []
        if channels:
            for channel in channels:
                response = await data.get('bot').get_chat_member(channel.chat_id, user_id)
                if not response.status in ["member", "creator", 'admin']:
                    not_join_channels.append(channel)

        if not_join_channels:
            buttons = [InlineKeyboardButton(text=f"channel {i}", url=channel.link) for i, channel in
                       enumerate(not_join_channels, 1)]
            markup = await build_inline_buttons(buttons)
            await data.get('bot').send_message(user_id, "Quydagi kannalarga obuna bo'l", reply_markup=markup)
        else:
            return await handler(event, data)
