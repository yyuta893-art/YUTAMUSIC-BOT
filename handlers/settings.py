# =====================================
#          YUTA MUSIC BOT
#          SETTINGS HANDLER
# =====================================

from pyrogram import filters
from config import OWNER_ID


def register_settings_handlers(app):

    @app.on_message(filters.command("settings") & filters.private)
    async def settings_command(client, message):

        if not message.from_user:
            return

        if message.from_user.id != OWNER_ID:
            return await message.reply_text(
                "⛔ Only the owner can access bot settings."
            )

        await message.reply_text(
            """
𓆩 YUTA MUSIC SETTINGS 𓆪

⚙️ Bot Settings

/start - Start bot
/settings - Open settings
/stats - Bot statistics

More settings will be added soon.
"""
        )
