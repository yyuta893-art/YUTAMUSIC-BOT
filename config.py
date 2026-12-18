
import os

# Telegram Bot Configuration
API_ID = int(os.getenv("API_ID", "0"))
API_HASH = os.getenv("API_HASH", "")
BOT_TOKEN = os.getenv("BOT_TOKEN", "")

# Assistant Account Configuration
STRING_SESSION = os.getenv("STRING_SESSION", "")
ASSISTANT_API_ID = int(os.getenv("ASSISTANT_API_ID", "0"))
ASSISTANT_API_HASH = os.getenv("ASSISTANT_API_HASH", "")

# Owner Configuration
OWNER_ID = int(os.getenv("OWNER_ID", "0"))
CO_OWNER_ID = int(os.getenv("CO_OWNER_ID", "0"))
OWNER_USERNAME = "Vxczy_x"

# Bot Information
BOT_NAME = "YUTA MUSIC BOT"
BOT_VERSION = "1.0"

# Telegram Links
SUPPORT_LINK = os.getenv("SUPPORT_LINK", "")
GROUP_LINK = os.getenv("GROUP_LINK", "")

# Welcome Media
WELCOME_PHOTO = os.getenv("WELCOME_PHOTO", "")
WELCOME_VIDEO = os.getenv("WELCOME_VIDEO", "")
WELCOME_STICKER = os.getenv("WELCOME_STICKER", "")

# Database
MONGO_URL = os.getenv("MONGO_URL", "")

# Runtime
START_TIME = None
