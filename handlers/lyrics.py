# =====================================
#          YUTA MUSIC BOT
#           LYRICS HANDLER
# =====================================

import aiohttp
from pyrogram import filters


def register_lyrics_handler(app):

    @app.on_message(filters.command("lyrics"))
    async def lyrics_command(client, message):

        if len(message.command) < 2:
            return await message.reply_text(
                "Usage: /lyrics song name"
            )

        query = " ".join(message.command[1:])

        status = await message.reply_text(
            "🔎 Searching lyrics..."
        )

        try:
            url = "https://lrclib.net/api/search"

            async with aiohttp.ClientSession() as session:
                async with session.get(
                    url,
                    params={"q": query},
                    timeout=15
                ) as response:

                    if response.status != 200:
                        raise Exception("Lyrics service unavailable.")

                    results = await response.json()

            if not results:
                return await status.edit_text(
                    "❌ Lyrics not found."
                )

            lyrics = results[0].get("plainLyrics")

            if not lyrics:
                return await status.edit_text(
                    "❌ Lyrics are not available for this song."
                )

            await status.edit_text(
                f"🎵 {results[0].get('trackName', query)}\n\n"
                f"{lyrics[:3500]}"
            )

        except Exception:
            await status.edit_text(
                "❌ Unable to fetch lyrics right now."
            )
