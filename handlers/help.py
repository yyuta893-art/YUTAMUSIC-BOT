# =====================================
#          YUTA MUSIC BOT
#            HELP HANDLER
# =====================================

from pyrogram import filters


def register_help_handler(app):

    @app.on_message(filters.command("help"))
    async def help_command(client, message):

        text = """
𓆩 YUTA MUSIC — HELP DESK 𓆪

Welcome to YUTA Music Bot!

Use the following commands to control the bot.

🎵 MUSIC COMMANDS

/play - Play a song
/pause - Pause music
/resume - Resume music
/skip - Skip current song
/end - Stop music
/queue - Show music queue
/volume - Adjust volume
/lyrics - Get song lyrics

⚙️ GENERAL COMMANDS

/start - Start the bot
/help - Open help menu
/commands - Show all commands
/ping - Check bot speed

𓆩 POWERED BY YUTA 𓆪
"""

        await message.reply_text(text)

    @app.on_message(filters.command("commands"))
    async def commands_command(client, message):

        text = """
𓆩 YUTA MUSIC — COMMAND LIST 𓆪

🎧 MUSIC
/play
/pause
/resume
/skip
/end
/queue
/volume
/lyrics

⚙️ GENERAL
/start
/help
/commands
/ping

More features coming soon!
"""

        await message.reply_text(text)
