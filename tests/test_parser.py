from datetime import datetime, timezone
from pathlib import Path

from src.parser import parse_csv

SAMPLE = Path(__file__).parent / "fixtures" / "sample.csv"


def test_reads_values_and_converts_time_to_utc():
    first = parse_csv(SAMPLE.read_text())[0]

    assert first["station_id"] == "TEST001"
    assert first["level_m"] == 1.20
    assert first["flow_cms"] == 5.5
    assert first["reading_time"] == datetime(2026, 12, 26, 14, 0, tzinfo=timezone.utc)


def test_missing_level_becomes_none():
    second = parse_csv(SAMPLE.read_text())[1]

    assert second["level_m"] is None
    assert second["flow_cms"] == 5.6


def test_empty_file_returns_no_readings():
    assert parse_csv("") == []


def test_blank_lines_are_skipped():
    text = SAMPLE.read_text() + "\n\n"

    assert len(parse_csv(text)) == 2
