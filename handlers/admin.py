# =====================================
#          YUTA MUSIC BOT
#           ADMIN HANDLER
# =====================================

from pyrogram import filters


def register_admin_handlers(app):

    @app.on_message(filters.command("admin") & filters.group)
    async def admin_command(client, message):

        member = await client.get_chat_member(
            message.chat.id,
            message.from_user.id
        )

        if member.status not in ("administrator", "owner"):
            return await message.reply_text(
                "You must be a group admin to use this command."
            )

        await message.reply_text(
            """
𓆩 YUTA MUSIC ADMIN PANEL 𓆪

Available commands:

/admin - Admin panel
/pause - Pause music
/resume - Resume music
/skip - Skip track
/end - Stop music

More admin features coming soon.
"""
        )
