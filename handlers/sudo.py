# =====================================
#          YUTA MUSIC BOT
#            SUDO SYSTEM
# =====================================

from pyrogram import filters
from config import OWNER_ID

SUDO_USERS = set()


def register_sudo_handlers(app):

    @app.on_message(filters.command("addsudo"))
    async def add_sudo(client, message):

        if not message.from_user or message.from_user.id != OWNER_ID:
            return

        if not message.reply_to_message:
            return await message.reply_text(
                "Reply to a user's message with /addsudo."
            )

        user = message.reply_to_message.from_user

        if not user:
            return

        SUDO_USERS.add(user.id)

        await message.reply_text(
            f"✅ {user.mention} added to Sudo Users."
        )

    @app.on_message(filters.command("delsudo"))
    async def del_sudo(client, message):

        if not message.from_user or message.from_user.id != OWNER_ID:
            return

        if not message.reply_to_message:
            return await message.reply_text(
                "Reply to a user's message with /delsudo."
            )

        user = message.reply_to_message.from_user

        if not user:
            return

        SUDO_USERS.discard(user.id)

        await message.reply_text(
            f"✅ {user.mention} removed from Sudo Users."
        )
