# =====================================
#          YUTA MUSIC BOT
#          STREAM SYSTEM
# =====================================

import yt_dlp


YTDL_OPTIONS = {
    "format": "bestaudio/best",
    "quiet": True,
    "no_warnings": True,
    "noplaylist": True,
    "default_search": "ytsearch",
    "extract_flat": False,
}


def get_audio_stream(query):

    with yt_dlp.YoutubeDL(YTDL_OPTIONS) as ydl:

        info = ydl.extract_info(
            query,
            download=False
        )

        if "entries" in info:
            info = next(
                (item for item in info["entries"] if item),
                None
            )

        if not info:
            raise ValueError("No music result found.")

        return {
            "title": info.get("title", "Unknown"),
            "url": info.get("url"),
            "duration": info.get("duration") or 0,
            "thumbnail": info.get("thumbnail"),
            "webpage_url": info.get("webpage_url"),
        }
