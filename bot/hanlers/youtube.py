import os
import re

import yt_dlp
from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, FSInputFile

from bot.states import States

you_tobe = Router()


@you_tobe.message(F.text == '▶️ You tobe')
async def you_tobe_handler(message: Message, state: FSMContext):
    await state.set_state(States.you_tobe)
    await message.answer(text='YouTube link tashlang:')


def clean_filename(name: str) -> str:
    return re.sub(r'[\\/*?:"<>|]', "", name)


@you_tobe.message(States.you_tobe)
async def download_music_by_url(message: Message, state: FSMContext):
    url = message.text.strip()
    if not url.startswith("https://www.youtube.com/watch?v="):
        await message.answer(text='Iltimos, YouTube linkini yuboring.')
        return
    await message.answer("🔎 Musiqa yuklanmoqda, biroz kuting...")

    try:
        options = {
            'format': 'bestaudio/best',
            'outtmpl': 'downloads/music.%(ext)s',
            'noplaylist': True,
            'merge_output_format': 'mp3',
            'hls_prefer_native': True,
            'ffmpeg_location': r"C:\ffmpeg\bin",  # shu yerda ffmpeg.exe va ffprobe.exe turibdi
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        }

        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=True)
            song_title = clean_filename(info.get("title", "Unknown Song"))
            file_path = ydl.prepare_filename(info).rsplit(".", 1)[0] + ".mp3"

        new_file = f"downloads/{song_title}.mp3"
        os.rename(file_path, new_file)

        await message.answer_audio(FSInputFile(new_file))
        os.remove(new_file)

    except Exception as e:
        await message.answer(f"❌ Xatolik yuz berdi musiqa topilmadi")

    finally:
        await state.clear()
