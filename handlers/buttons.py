# =====================================
#          YUTA MUSIC BOT
#           BUTTON HANDLER
# =====================================

from pyrogram import filters


def register_button_handler(app):

    @app.on_callback_query()
    async def button_callback(client, query):

        data = query.data

        if data == "owner":
            text = "👑 YUTA MUSIC OWNER\n\nOwner: @Vxczy_x"

        elif data == "co_owner":
            text = "⚜️ CO-OWNER\n\nCo-owner details will be updated soon."

        elif data == "support":
            text = "💜 SUPPORT\n\nContact the owner for support."

        elif data == "group":
            text = "🌐 OFFICIAL GROUP\n\nGroup link will be updated soon."

        elif data == "help":
            text = "❖ HELP DESK\n\nUse /help to get assistance."

        elif data == "commands":
            text = "⚙️ COMMANDS\n\nUse /commands to see all commands."

        else:
            text = "Unknown button."

        await query.answer(text, show_alert=True)
