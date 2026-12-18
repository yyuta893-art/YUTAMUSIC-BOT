# =====================================
#          YUTA MUSIC BOT
#           VOICE SYSTEM
# =====================================

from pytgcalls import PyTgCalls

voice_call = None


async def initialize_voice(client):

    global voice_call

    voice_call = PyTgCalls(client)

    await voice_call.start()

    print("[YUTA] Voice system initialized.")

    return voice_call


async def leave_voice_chat(chat_id):

    if voice_call is None:
        return False

    await voice_call.leave_call(chat_id)

    return True
