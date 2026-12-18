# =====================================
#          YUTA MUSIC BOT
#             MAIN FILE
# =====================================

import time

from pyrogram import Client

from config import API_ID, API_HASH, BOT_TOKEN
from handlers import register_handlers


if not API_ID or not API_HASH or not BOT_TOKEN:
    raise RuntimeError("Telegram credentials are missing!")


app = Client(
    "YUTA_MUSIC_BOT",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)


START_TIME = time.time()


async def main():

    print("Starting YUTA MUSIC BOT...")

    register_handlers(app)

    await app.start()

    print("YUTA MUSIC BOT is now ONLINE!")

    await app.idle()


if __name__ == "__main__":
    app.run(main())
