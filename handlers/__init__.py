# =====================================
#          YUTA MUSIC BOT
#          HANDLERS PACKAGE
# =====================================

from .start import register_start_handler
from .help import register_help_handler
from .ping import register_ping_handler
from .buttons import register_button_handler
from .music import register_music_handlers
from .admin import register_admin_handlers
from .lyrics import register_lyrics_handler
from .owner import register_owner_handlers
from .sudo import register_sudo_handlers
from .broadcast import register_broadcast_handlers
from .settings import register_settings_handlers


def register_handlers(app):

    register_start_handler(app)
    register_help_handler(app)
    register_ping_handler(app)
    register_button_handler(app)
    register_music_handlers(app)
    register_admin_handlers(app)
    register_lyrics_handler(app)
    register_owner_handlers(app)
    register_sudo_handlers(app)
    register_broadcast_handlers(app)
    register_settings_handlers(app)

    print("[YUTA] All handlers registered successfully.")
