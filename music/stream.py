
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
}


def get_audio_stream(query):

    if not query or not query.strip():
        raise ValueError("Please provide a song name.")

    with yt_dlp.YoutubeDL(YTDL_OPTIONS) as ydl:

        info = ydl.extract_info(query, download=False)

        if not info:
            raise ValueError("No music result found.")

        if "entries" in info:
            info = next(
                (item for item in info["entries"] if item),
                None
            )

        if not info or not info.get("url"):
            raise ValueError("Unable to get audio stream.")

        return {
            "title": info.get("title", "Unknown"),
            "url": info["url"],
            "duration": info.get("duration") or 0,
            "thumbnail": info.get("thumbnail"),
            "webpage_url": info.get("webpage_url"),
        }
