# =====================================
#          YUTA MUSIC BOT
#           START HANDLER
# =====================================

from pyrogram import filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from config import (
    BOT_NAME,
    BOT_VERSION,
    OWNER_USERNAME,
    SUPPORT_LINK,
    GROUP_LINK
)


def register_start_handler(app):

    @app.on_message(filters.command("start") & filters.private)
    async def start_command(client, message):

        user = message.from_user
        mention = user.mention if user else "User"

        keyboard = InlineKeyboardMarkup([
            [
                InlineKeyboardButton(
                    "👑 『 ᴏᴡɴᴇʀ 』",
                    url=f"https://t.me/{OWNER_USERNAME}"
                ),
                InlineKeyboardButton(
                    "⚜️ 『 ᴄᴏ-ᴏᴡɴᴇʀ 』",
                    callback_data="co_owner"
                )
            ],
            [
                InlineKeyboardButton(
                    "💜 『 ꜱᴜᴘᴘᴏʀᴛ 』",
                    url=SUPPORT_LINK
                ) if SUPPORT_LINK else InlineKeyboardButton(
                    "💜 『 ꜱᴜᴘᴘᴏʀᴛ 』",
                    callback_data="support"
                ),
                InlineKeyboardButton(
                    "🌐 『 ᴏꜰꜰɪᴄɪᴀʟ ɢᴄ 』",
                    url=GROUP_LINK
                ) if GROUP_LINK else InlineKeyboardButton(
                    "🌐 『 ᴏꜰꜰɪᴄɪᴀʟ ɢᴄ 』",
                    callback_data="group"
                )
            ],
            [
                InlineKeyboardButton(
                    "❖ 『 ʜᴇʟᴘ ᴅᴇꜱᴋ 』",
                    callback_data="help"
                ),
                InlineKeyboardButton(
                    "⚙️ 『 ᴄᴏᴍᴍᴀɴᴅꜱ 』",
                    callback_data="commands"
                )
            ]
        ])

        text = f"""
𓆩 WELCOME TO YUTA MUSIC 𓆪

ʜᴇʏ, {mention}! 🌹

Welcome to {BOT_NAME} — Your Ultimate Music Companion.

♬ High Quality Music Streaming
⚡ Lightning Fast Performance
🎧 Smooth Group Voice Chat
🎵 Multiple Music Sources
🛡 Advanced Music Controls

「 ʙᴏᴛ ɪɴꜰᴏʀᴍᴀᴛɪᴏɴ 」

🤖 Bot : {BOT_NAME}
👑 Owner : @{OWNER_USERNAME}
💎 Version : {BOT_VERSION}

➥ Choose an option below.
"""

        await message.reply_text(
            text,
            reply_markup=keyboard
        )
