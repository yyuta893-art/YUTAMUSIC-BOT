# =====================================
#          YUTA MUSIC BOT
#            OWNER SYSTEM
# =====================================

from pyrogram import filters
from config import OWNER_ID, BOT_NAME, BOT_VERSION


def register_owner_handlers(app):

    @app.on_message(filters.command("owner"))
    async def owner_command(client, message):

        if not message.from_user:
            return

        if message.from_user.id != OWNER_ID:
            return await message.reply_text(
                "⛔ This command is only for the bot owner."
            )

        await message.reply_text(
            f"""
𓆩 {BOT_NAME} 𓆪

👑 OWNER CONTROL PANEL

Owner ID: {OWNER_ID}
Version: {BOT_VERSION}

⚙️ Owner System: Active
🛡 Permissions: Owner

𓆩 POWERED BY YUTA 𓆪
"""
        )

    @app.on_message(filters.command("stats"))
    async def stats_command(client, message):

        if not message.from_user:
            return

        if message.from_user.id != OWNER_ID:
            return

        await message.reply_text(
            "📊 YUTA MUSIC BOT\n\n"
            "Bot Status: Online\n"
            "Owner System: Active"
        )
