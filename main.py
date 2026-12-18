import os
import time

from pyrogram import Client, filters
from pyrogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

# =====================================
#          YUTA MUSIC BOT
# =====================================

API_ID = int(os.getenv("API_ID", "0"))
API_HASH = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")
OWNER_ID = int(os.getenv("OWNER_ID", "0"))

if not API_ID or not API_HASH or not BOT_TOKEN:
    raise RuntimeError("Missing Telegram environment variables!")

app = Client(
    "YUTA_MUSIC_BOT",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

START_TIME = time.monotonic()


# =====================================
#             START COMMAND
# =====================================

@app.on_message(filters.command("start") & filters.private)
async def start_command(client, message):

    user = message.from_user
    mention = user.first_name if user else "User"

    keyboard = InlineKeyboardMarkup([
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

    text = f"""
𓆩 WELCOME TO YUTA MUSIC 𓆪

ʜᴇʏ, {mention}! 🌹

Welcome to YUTA MUSIC BOT — Your Ultimate Music Companion.

Enjoy a powerful and seamless music experience with high-quality streaming, fast responses and advanced music controls.

┏━━「 ᴡʜʏ ʏᴜᴛᴀ? 」━━┓

♬ High Quality Music Streaming
⚡ Lightning Fast Performance
🎧 Smooth Group Voice Chat
🎵 Multiple Music Sources
🛡 Advanced Music Controls

┗━━━━━━━━━━━━━━━━━━┛

「 ʙᴏᴛ ɪɴꜰᴏʀᴍᴀᴛɪᴏɴ 」

🤖 Bot : Yuta Music Bot
👑 Owner : @Vxczy_x
💎 Version : 1.0

➥ Choose an option below to explore my features.

𓆩 POWERED BY YUTA 𓆪
"""

    await message.reply_text(
        text,
        reply_markup=keyboard
    )


# =====================================
#             HELP COMMAND
# =====================================

@app.on_message(filters.command("help"))
async def help_command(client, message):

    await message.reply_text(
        "𓆩 YUTA MUSIC HELP 𓆪\n\n"
        "Use /commands to view public commands.\n"
        "More music features are coming soon."
    )


# =====================================
#           COMMANDS LIST
# =====================================

@app.on_message(filters.command("commands"))
async def commands_command(client, message):

    await message.reply_text(
        "𓆩 PUBLIC COMMANDS 𓆪\n\n"
        "/start - Start the bot\n"
        "/help - Help menu\n"
        "/commands - Command list\n"
        "/ping - Check bot response\n"
        "\nMore music commands will be added."
    )


# =====================================
#              PING
# =====================================

@app.on_message(filters.command("ping"))
async def ping_command(client, message):

    start = time.perf_counter()

    reply = await message.reply_text("Checking speed...")

    ping = (time.perf_counter() - start) * 1000

    await reply.edit_text(
        f"⚡ YUTA MUSIC BOT\n\n"
        f"Response Speed: {ping:.2f} ms"
    )


# =====================================
#           BUTTON HANDLER
# =====================================

@app.on_callback_query()
async def button_handler(client, query):

    data = query.data

    if data == "owner":
        await query.answer(
            "Owner: @Vxczy_x",
            show_alert=True
        )

    elif data == "co_owner":
        await query.answer(
            "Co-Owner details coming soon!",
            show_alert=True
        )

    elif data == "support":
        await query.answer(
            "Support link will be configured soon.",
            show_alert=True
        )

    elif data == "group":
        await query.answer(
            "Official group link will be configured soon.",
            show_alert=True
        )

    elif data == "help":
        await query.answer(
            "Use /help to get assistance.",
            show_alert=True
        )

    elif data == "commands":
        await query.answer(
            "Use /commands to see public commands.",
            show_alert=True
        )


# =====================================
#             BOT START
# =====================================

if __name__ == "__main__":
    print("Starting YUTA MUSIC BOT...")
    app.run()
