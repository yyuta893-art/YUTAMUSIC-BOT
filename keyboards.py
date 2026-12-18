# =====================================
#          YUTA MUSIC BOT
#             KEYBOARDS
# =====================================

from pyrogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton
)


def start_keyboard():

    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "👑 『 ᴏᴡɴᴇʀ 』",
                callback_data="owner"
            ),
            InlineKeyboardButton(
                "⚜️ 『 ᴄᴏ-ᴏᴡɴᴇʀ 』",
                callback_data="co_owner"
            )
        ],
        [
            InlineKeyboardButton(
                "💜 『 ꜱᴜᴘᴘᴏʀᴛ 』",
                callback_data="support"
            ),
            InlineKeyboardButton(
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
