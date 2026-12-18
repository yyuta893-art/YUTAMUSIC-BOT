import os

# ==============================
#       YUTA MUSIC BOT CONFIG
# ==============================

API_ID = int(os.getenv("API_ID", "0"))
API_HASH = os.getenv("API_HASH", "")
BOT_TOKEN = os.getenv("BOT_TOKEN", "")

# Owner details
OWNER_ID = int(os.getenv("OWNER_ID", "0"))
CO_OWNER_ID = int(os.getenv("CO_OWNER_ID", "0"))

# Bot links
OWNER_USERNAME = "Vxczy_x"

SUPPORT_LINK = os.getenv(
    "SUPPORT_LINK",
    "https://t.me/YOUR_SUPPORT"
)

GROUP_LINK = os.getenv(
    "GROUP_LINK",
    "https://t.me/YOUR_GROUP"
)

# Welcome settings
BOT_NAME = "YUTA MUSIC BOT"
BOT_VERSION = "1.0"

WELCOME_PHOTO = os.getenv("WELCOME_PHOTO", "")

# Database
MONGO_URL = os.getenv("MONGO_URL", "")

# Runtime
START_TIME = None
