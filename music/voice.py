
from pytgcalls import PyTgCalls

voice_call = None


async def initialize_voice(client):
    global voice_call

    if voice_call is not None:
        return voice_call

    voice_call = PyTgCalls(client)
    await voice_call.start()

    print("[YUTA] Voice system initialized.")

    return voice_call


async def play_stream(chat_id, stream_url):
    if voice_call is None:
        raise RuntimeError("Voice system is not initialized.")

    if not stream_url:
        raise ValueError("Audio stream URL is missing.")

    await voice_call.play(chat_id, stream_url)
    return True


async def pause_stream(chat_id):
    if voice_call is None:
        return False

    await voice_call.pause(chat_id)
    return True


async def resume_stream(chat_id):
    if voice_call is None:
        return False

    await voice_call.resume(chat_id)
    return True


async def leave_voice_chat(chat_id):
    if voice_call is None:
        return False

    await voice_call.leave_call(chat_id)
    return True


async def stop_voice_system():
    global voice_call

    if voice_call is None:
        return

    try:
        await voice_call.stop()
    finally:
        voice_call = None
