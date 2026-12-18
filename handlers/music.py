
import asyncio

from pyrogram import filters

from music import voice
from music.player import music_player
from music.controls import (
    pause_music,
    resume_music,
    stop_music,
    skip_music,
)
from music.stream import get_audio_stream


def register_music_handlers(app):

    @app.on_message(filters.command("play") & filters.group)
    async def play_command(client, message):

        if len(message.command) < 2:
            return await message.reply_text(
                "Usage: /play song name"
            )

        if voice.voice_call is None:
            return await message.reply_text(
                "❌ Music system is not ready yet."
            )

        query = " ".join(message.command[1:])

        status = await message.reply_text(
            "🔎 Searching for your music..."
        )

        try:
            track = await asyncio.to_thread(
                get_audio_stream, query
            )

            chat_id = message.chat.id

            if music_player.get_current_track(chat_id):
                position = music_player.add_to_queue(
                    chat_id, track
                )

                return await status.edit_text(
                    f"🎵 Added to queue!\n\n"
                    f"Title: {track['title']}\n"
                    f"Position: {position}"
                )

            music_player.set_current_track(chat_id, track)

            try:
                await voice.play_stream(
                    chat_id, track["url"]
                )
            except Exception:
                music_player.clear_queue(chat_id)
                raise

            await status.edit_text(
                f"🎶 Now Playing!\n\n"
                f"Title: {track['title']}"
            )

        except Exception as error:
            print(f"Play error: {error}")

            await status.edit_text(
                "❌ Playback failed.\n"
                "Check that the Assistant is in the group "
                "and a voice chat is active."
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
            f"⏭ Now Playing: {result['title']}"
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
        chat_id = message.chat.id
        queue = music_player.get_queue(chat_id)
        current = music_player.get_current_track(chat_id)

        if not current and not queue:
            return await message.reply_text(
                "📭 Queue is empty."
            )

        text = "🎵 YUTA MUSIC QUEUE\n\n"

        if current:
            text += f"▶️ Now Playing: {current['title']}\n\n"

        for number, track in enumerate(queue, start=1):
            text += f"{number}. {track['title']}\n"

        await message.reply_text(text)

    @app.on_message(filters.command("volume") & filters.group)
    async def volume_command(client, message):
        await message.reply_text(
            "🔊 Volume control will be added later."
        )
