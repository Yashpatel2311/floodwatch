"""Keep one row per station and time, using the newest correction."""


def keep_latest(readings):
    """If a reading arrives many times, keep the one fetched last."""
    latest = {}
    for reading in readings:
        key = (reading["station_id"], reading["reading_time"])
        if key not in latest or reading["fetched_at"] > latest[key]["fetched_at"]:
            latest[key] = reading
    return list(latest.values())
