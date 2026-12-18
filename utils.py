# =====================================
#          YUTA MUSIC BOT
#             UTILITIES
# =====================================

import time


def get_readable_time(seconds):

    seconds = int(seconds)

    days, seconds = divmod(seconds, 86400)
    hours, seconds = divmod(seconds, 3600)
    minutes, seconds = divmod(seconds, 60)

    result = []

    if days:
        result.append(f"{days}d")

    if hours:
        result.append(f"{hours}h")

    if minutes:
        result.append(f"{minutes}m")

    result.append(f"{seconds}s")

    return " ".join(result)


def get_uptime(start_time):

    if start_time is None:
        return "Not available"

    return get_readable_time(time.time() - start_time)


def get_ping(start_time):

    return round((time.perf_counter() - start_time) * 1000, 2)
