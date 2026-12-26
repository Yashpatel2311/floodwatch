"""Turn a hydrometric CSV file into a list of clean readings."""

import csv
import io
from datetime import datetime, timezone

# Column positions. Names like "Grade" appear twice in the header,
# so we read by position instead of by name.
STATION, DATE, LEVEL, FLOW = 0, 1, 2, 6


def to_number(text):
    """Return a float, or None if the value is missing."""
    text = text.strip()
    return float(text) if text else None


def parse_csv(text):
    """Return one dictionary per reading, with the time in UTC."""
    rows = csv.reader(io.StringIO(text))
    next(rows, None)  # skip the header

    readings = []
    for row in rows:
        if not row:
            continue
        local_time = datetime.fromisoformat(row[DATE].strip())
        readings.append(
            {
                "station_id": row[STATION].strip(),
                "reading_time": local_time.astimezone(timezone.utc),
                "level_m": to_number(row[LEVEL]),
                "flow_cms": to_number(row[FLOW]),
            }
        )
    return readings
