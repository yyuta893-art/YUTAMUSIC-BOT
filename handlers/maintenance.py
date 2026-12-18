# =====================================
#          YUTA MUSIC BOT
#        MAINTENANCE HANDLER
# =====================================

from pyrogram import filters
from config import OWNER_ID

maintenance_mode = False


def register_maintenance_handlers(app):

    @app.on_message(filters.command("maintenance") & filters.private)
    async def maintenance_command(client, message):

        global maintenance_mode

        if not message.from_user:
            return

        if message.from_user.id != OWNER_ID:
            return

        if len(message.command) < 2:
            status = "ON" if maintenance_mode else "OFF"

            return await message.reply_text(
                f"Maintenance Mode: {status}\n\n"
                "Use /maintenance on or /maintenance off"
            )

        option = message.command[1].lower()

        if option == "on":
            maintenance_mode = True
            text = "🔧 Maintenance Mode Enabled."

        elif option == "off":
            maintenance_mode = False
            text = "✅ Maintenance Mode Disabled."

        else:
            text = "Use /maintenance on or /maintenance off"

        await message.reply_text(text)
