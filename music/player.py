# =====================================
#          YUTA MUSIC BOT
#            MUSIC PLAYER
# =====================================

from pyrogram import Client


class MusicPlayer:

    def __init__(self):

        self.queues = {}
        self.current = {}
        self.is_playing = {}

    def get_queue(self, chat_id):

        if chat_id not in self.queues:
            self.queues[chat_id] = []

        return self.queues[chat_id]

    def add_to_queue(self, chat_id, track):

        queue = self.get_queue(chat_id)
        queue.append(track)

        return len(queue)

    def get_next_track(self, chat_id):

        queue = self.get_queue(chat_id)

        if queue:
            return queue.pop(0)

        return None

    def clear_queue(self, chat_id):

        self.queues[chat_id] = []
        self.current[chat_id] = None
        self.is_playing[chat_id] = False

    def get_current_track(self, chat_id):

        return self.current.get(chat_id)

    def set_current_track(self, chat_id, track):

        self.current[chat_id] = track
        self.is_playing[chat_id] = True


music_player = MusicPlayer()
