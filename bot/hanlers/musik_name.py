import os

import yt_dlp
from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, FSInputFile

from bot.states import States

music_bot = Router()


@music_bot.message(F.text == '🔎 Searching')
async def start(message: Message, state: FSMContext):
    await state.set_state(States.name)
    await message.answer(text='Musiqa nomini kiriting:')


@music_bot.message(States.name)
async def download_music(message: Message):
    search_query = message.text.strip()
    await message.answer(f"🔎 \"{search_query}\" qo‘shig‘ini qidirmoqdaman...")

    try:
        output_path = "downloads/music.%(ext)s"
        options = {
            'format': 'bestaudio/best',
            'outtmpl': output_path,
            'ffmpeg_location': r"C:\ffmpeg\bin",
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        }

        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(f"ytsearch:{search_query}", download=True)
            video = info['entries'][0]
            song_title = video["title"]
        downloaded_file = "downloads/music.mp3"
        final_file = f"downloads/{song_title}.mp3"
        os.rename(downloaded_file, final_file)
        audio = FSInputFile(final_file)
        await message.answer_audio(audio, caption=f"🎶 {song_title}")
        os.remove(final_file)
    except Exception as e:
        await message.answer(f"❌ Xatolik yuz berdi: {str(e)}")
