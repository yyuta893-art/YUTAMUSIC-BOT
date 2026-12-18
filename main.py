
import logging

from pyrogram import Client, idle

from config import (
    API_ID,
    API_HASH,
    BOT_TOKEN,
    ASSISTANT_API_ID,
    ASSISTANT_API_HASH,
    STRING_SESSION,
)

from handlers import register_handlers
from music.voice import initialize_voice, stop_voice_system


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Check credentials
if not API_ID or not API_HASH or not BOT_TOKEN:
    raise RuntimeError("Bot credentials are missing!")

if not ASSISTANT_API_ID or not ASSISTANT_API_HASH or not STRING_SESSION:
    raise RuntimeError("Assistant credentials are missing!")


# Main Bot Client
app = Client(
    "YUTA_MUSIC_BOT",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)


# Assistant User Client
assistant = Client(
    "YUTA_ASSISTANT",
    api_id=ASSISTANT_API_ID,
    api_hash=ASSISTANT_API_HASH,
    session_string=STRING_SESSION
)


async def main():

    bot_started = False
    assistant_started = False

    logging.info("Starting YUTA MUSIC BOT...")

    try:
        # Register Bot Handlers
        register_handlers(app)

        # Start Assistant
        await assistant.start()
        assistant_started = True

        logging.info("Assistant account started.")

        # Start Main Bot
        await app.start()
        bot_started = True

        logging.info("Main bot started.")

        # Initialize Voice System with Assistant
        await initialize_voice(assistant)

        logging.info("YUTA MUSIC BOT IS ONLINE!")

        await idle()

    except Exception:
        logging.exception("Bot startup error.")

    finally:
        await stop_voice_system()

        if bot_started:
            await app.stop()

        if assistant_started:
            await assistant.stop()

        logging.info("YUTA MUSIC BOT STOPPED.")


if __name__ == "__main__":
    app.run(main())
