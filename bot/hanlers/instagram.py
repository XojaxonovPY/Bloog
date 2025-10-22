import os
import subprocess
from pathlib import Path

import yt_dlp
from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, FSInputFile
from shazamio import Shazam

from bot.states import States

instagram = Router()


@instagram.message(F.text == '📷 Instagram')
async def insta_handler(message: Message, state: FSMContext):
    await state.set_state(States.instagram)
    await message.answer(text='Instagram link tashlang:')


@instagram.message(States.instagram)
async def get_instagram_audio(message: Message, state: FSMContext):
    url = message.text.strip()
    if not url.startswith("https://www.instagram.com/p/"):
        await message.answer(text='Iltimos, Instagram linkini yuboring.')
        return
    await message.answer("🔄 Musiqa yuklanmoqda...")
    try:
        audio_path = "downloads/music.mp3"
        options = {
            'format': 'bestaudio/best',
            'outtmpl': 'downloads/music.%(ext)s',
            'ffmpeg_location': r"C:\ffmpeg\bin",
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        }

        with yt_dlp.YoutubeDL(options) as ydl:
            ydl.extract_info(url, download=True)

        # 2. Shazam orqali aniqlash (faqat qisqa parcha yuboramiz)
        short_audio = "downloads/sample.mp3"
        subprocess.run([
            r"C:\ffmpeg\bin\ffmpeg", "-y", "-i", audio_path,
            "-t", "15", short_audio
        ])

        await message.answer("🎶 Shazam orqali to‘liq musiqa qidirilmoqda...")

        shazam = Shazam()
        out = await shazam.recognize(short_audio)
        track = out['track']
        title = track['title']
        artist = track['subtitle']
        music_title = f"{artist} - {title}"

        await message.answer(f"✅ Topildi: {music_title}\nYouTube’dan yuklanmoqda...")

        yt_opts = {
            'format': 'bestaudio/best',
            'outtmpl': 'downloads/%(title)s.%(ext)s',
            'ffmpeg_location': r"C:\ffmpeg\bin",
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        }

        with yt_dlp.YoutubeDL(yt_opts) as ydl:
            info = ydl.extract_info(f"ytsearch1:{music_title}", download=True)
            file_name = ydl.prepare_filename(info["entries"][0]).replace(".webm", ".mp3").replace(".m4a", ".mp3")

        audio = FSInputFile(file_name)
        await message.answer_audio(audio, caption=f"🎵 {music_title}")

        Path(audio_path).unlink(missing_ok=True)
        Path(short_audio).unlink(missing_ok=True)
        Path(file_name).unlink(missing_ok=True)

    except Exception as e:
        await message.answer(f"❌ Xatolik yuz berdi mavjud musiqa topilmadi")

    finally:
        await state.clear()


# Papka yaratish
if not os.path.exists("downloads"):
    os.makedirs("downloads")
