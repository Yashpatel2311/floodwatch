from src.dedupe import keep_latest


def reading(fetched_at, level, time="10:00"):
    return {
        "station_id": "TEST001",
        "reading_time": time,
        "fetched_at": fetched_at,
        "level_m": level,
    }


ARRIVALS = [
    reading("10:15", 1.20),
    reading("11:15", 1.20),
    reading("12:15", 1.35),
    reading("13:15", 1.35),
    reading("14:15", 1.32),
]


def test_five_arrivals_with_two_corrections_become_one_row():
    rows = keep_latest(ARRIVALS)

    assert len(rows) == 1
    assert rows[0]["level_m"] == 1.32


def test_order_of_files_does_not_matter():
    assert keep_latest(ARRIVALS[::-1]) == keep_latest(ARRIVALS)


def test_different_times_are_both_kept():
    rows = keep_latest([reading("11:15", 1.20), reading("11:15", 1.25, "10:05")])

    assert len(rows) == 2
