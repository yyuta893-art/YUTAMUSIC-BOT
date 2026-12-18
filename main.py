import logging

from pyrogram import Client, idle

from config import API_ID, API_HASH, BOT_TOKEN
from handlers import register_handlers
from music.voice import initialize_voice, stop_voice_system


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

if not API_ID or not API_HASH or not BOT_TOKEN:
    raise RuntimeError("Telegram credentials are missing!")


app = Client(
    "YUTA_MUSIC_BOT",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)


async def main():
    logging.info("Starting YUTA MUSIC BOT...")

    register_handlers(app)

    await app.start()

    try:
        try:
            await initialize_voice(app)
            logging.info("Voice system initialized successfully.")

        except Exception:
            logging.exception("Voice system failed to initialize.")

        logging.info("YUTA MUSIC BOT IS ONLINE!")

        await idle()

    finally:
        await stop_voice_system()
        await app.stop()

        logging.info("YUTA MUSIC BOT STOPPED.")


if __name__ == "__main__":
    app.run(main())
