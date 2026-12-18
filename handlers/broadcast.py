# =====================================
#          YUTA MUSIC BOT
#         BROADCAST HANDLER
# =====================================

from pyrogram import filters
from config import OWNER_ID


def register_broadcast_handlers(app):

    @app.on_message(filters.command("broadcast") & filters.private)
    async def broadcast_command(client, message):

        if not message.from_user or message.from_user.id != OWNER_ID:
            return

        if not message.reply_to_message:
            return await message.reply_text(
                "Reply to a message with /broadcast to send an announcement."
            )

        await message.reply_text(
            "Broadcast system is being configured. No messages have been sent."
        )
