# =====================================
#          YUTA MUSIC BOT
#           VOICE SYSTEM
# =====================================

from pytgcalls import PyTgCalls
from pytgcalls.types import MediaStream

from music.player import music_player


voice_call = None


async def initialize_voice(client):

    global voice_call

    voice_call = PyTgCalls(client)

    await voice_call.start()

    print("[YUTA] Voice system initialized.")

    return voice_call


async def join_voice_chat(chat_id):

    if voice_call is None:
        raise RuntimeError("Voice system is not initialized.")

    return await voice_call.play(
        chat_id,
        MediaStream(
            "https://example.com/audio.mp3"
        )
    )


async def leave_voice_chat(chat_id):

    if voice_call is None:
        return False

    await voice_call.leave_call(chat_id)

    music_player.clear_queue(chat_id)

    return True
