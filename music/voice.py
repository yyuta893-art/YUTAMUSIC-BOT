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


async def leave_voice_chat(chat_id):
    if voice_call is None:
        return False

    try:
        await voice_call.leave_call(chat_id)
        return True
    except Exception as error:
        print(f"Leave voice chat error: {error}")
        return False


async def stop_voice_system():
    global voice_call

    if voice_call is None:
        return

    try:
        await voice_call.stop()
    except Exception as error:
        print(f"Voice shutdown error: {error}")
    finally:
        voice_call = None
