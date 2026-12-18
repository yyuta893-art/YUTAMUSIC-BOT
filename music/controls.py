
# =====================================
#          YUTA MUSIC BOT
#          MUSIC CONTROLS
# =====================================

from music import voice
from music.player import music_player


async def pause_music(chat_id):

    if voice.voice_call is None:
        return False

    try:
        await voice.voice_call.pause_stream(chat_id)
        return True
    except Exception as error:
        print(f"Pause error: {error}")
        return False


async def resume_music(chat_id):

    if voice.voice_call is None:
        return False

    try:
        await voice.voice_call.resume_stream(chat_id)
        return True
    except Exception as error:
        print(f"Resume error: {error}")
        return False


async def stop_music(chat_id):

    if voice.voice_call is None:
        music_player.clear_queue(chat_id)
        return False

    try:
        await voice.voice_call.leave_call(chat_id)
        music_player.clear_queue(chat_id)
        return True
    except Exception as error:
        print(f"Stop error: {error}")
        return False


async def skip_music(chat_id):

    if voice.voice_call is None:
        return False

    next_track = music_player.get_next_track(chat_id)

    if not next_track:
        await stop_music(chat_id)
        return False

    music_player.set_current_track(chat_id, next_track)

    return next_track
