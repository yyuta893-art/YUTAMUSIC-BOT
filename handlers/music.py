
# =====================================
#          YUTA MUSIC BOT
#          MUSIC HANDLER
# =====================================

import asyncio
from pyrogram import filters

from music.player import music_player
from music.controls import (
    pause_music,
    resume_music,
    stop_music,
    skip_music
)
from music.stream import get_audio_stream


def register_music_handlers(app):

    @app.on_message(filters.command("play") & filters.group)
    async def play_command(client, message):

        if len(message.command) < 2:
            return await message.reply_text(
                "Usage: /play song name"
            )

        query = " ".join(message.command[1:])

        status = await message.reply_text(
            "🔎 Searching for your music..."
        )

        try:
            track = await asyncio.to_thread(
                get_audio_stream, query
            )

            position = music_player.add_to_queue(
                message.chat.id, track
            )

            await status.edit_text(
                f"🎵 Added to queue!\n\n"
                f"Title: {track['title']}\n"
                f"Position: {position}"
            )

        except Exception as error:
            print(f"Play error: {error}")

            await status.edit_text(
                "❌ Could not find music. Please try again."
            )

    @app.on_message(filters.command("pause") & filters.group)
    async def pause_command(client, message):

        result = await pause_music(message.chat.id)

        await message.reply_text(
            "⏸ Music paused."
            if result else "No active voice chat."
        )

    @app.on_message(filters.command("resume") & filters.group)
    async def resume_command(client, message):

        result = await resume_music(message.chat.id)

        await message.reply_text(
            "▶️ Music resumed."
            if result else "No active voice chat."
        )

    @app.on_message(filters.command("skip") & filters.group)
    async def skip_command(client, message):

        result = await skip_music(message.chat.id)

        await message.reply_text(
            "⏭ Next track selected."
            if result else "Queue is empty."
        )

    @app.on_message(filters.command("end") & filters.group)
    async def end_command(client, message):

        await stop_music(message.chat.id)

        await message.reply_text(
            "⏹ Music stopped and queue cleared."
        )

    @app.on_message(filters.command("queue") & filters.group)
    async def queue_command(client, message):

        queue = music_player.get_queue(message.chat.id)

        if not queue:
            return await message.reply_text(
                "📭 Queue is empty."
            )

        text = "🎵 YUTA MUSIC QUEUE\n\n"

        for number, track in enumerate(queue, start=1):
            text += f"{number}. {track['title']}\n"

        await message.reply_text(text)

    @app.on_message(filters.command("volume") & filters.group)
    async def volume_command(client, message):

        await message.reply_text(
            "🔊 Volume control is not connected yet."
        )
