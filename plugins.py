# =====================================
#          YUTA MUSIC BOT
#          PLUGIN MANAGER
# =====================================

PLUGINS = {
    "start": "Start Command",
    "help": "Help Commands",
    "admin": "Admin Commands",
    "music": "Music Player",
    "queue": "Music Queue",
    "settings": "Bot Settings",
    "broadcast": "Broadcast System",
    "sudo": "Sudo System",
}


def get_plugins():
    return list(PLUGINS.keys())


def plugin_info():
    return PLUGINS
