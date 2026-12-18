# =====================================
#          YUTA MUSIC BOT
#           STREAM SYSTEM
# =====================================

import yt_dlp


YTDL_OPTIONS = {
    "format": "bestaudio/best",
    "quiet": True,
    "no_warnings": True,
    "noplaylist": True,
    "default_search": "ytsearch",
}


def get_audio_stream(query):

    with yt_dlp.YoutubeDL(YTDL_OPTIONS) as ydl:

        info = ydl.extract_info(
            query,
            download=False
        )

        if "entries" in info:
            info = info["entries"][0]

        return {
            "title": info.get("title", "Unknown"),
            "url": info.get("url"),
            "duration": info.get("duration", 0),
            "thumbnail": info.get("thumbnail"),
        }
