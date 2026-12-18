# =====================================
#          YUTA MUSIC BOT
#            PING HANDLER
# =====================================

import time
from pyrogram import filters


def register_ping_handler(app):

    @app.on_message(filters.command("ping"))
    async def ping_command(client, message):

        start = time.perf_counter()

        reply = await message.reply_text(
            "⚡ Checking YUTA response speed..."
        )

        end = time.perf_counter()

        ping = (end - start) * 1000

        await reply.edit_text(
            f"""
𓆩 YUTA MUSIC BOT 𓆪

⚡ Response Speed: {ping:.2f} ms

🚀 Status: Online
🎧 Music System: Ready

𓆩 POWERED BY YUTA 𓆪
"""
        )
