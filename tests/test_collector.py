from datetime import datetime, timezone

from src.collector import build_key, save_if_new

NOW = datetime(2026, 12, 30, 4, 0, tzinfo=timezone.utc)


class FakeS3:
    """Pretends to be S3, so the test needs no AWS account."""

    class exceptions:
        class ClientError(Exception):
            response = {"Error": {"Code": "PreconditionFailed"}}

    def __init__(self):
        self.files = {}

    def put_object(self, Bucket, Key, Body, IfNoneMatch):
        if Key in self.files:
            raise self.exceptions.ClientError()
        self.files[Key] = Body


def test_key_depends_on_content():
    assert build_key("NS", b"a", NOW) == build_key("NS", b"a", NOW)
    assert build_key("NS", b"a", NOW) != build_key("NS", b"b", NOW)
    assert build_key("NS", b"a", NOW).startswith("NS/2026-12-30/")


def test_unchanged_file_is_saved_once():
    s3 = FakeS3()

    assert save_if_new(s3, "raw", "NS/file.csv", b"a") is True
    assert save_if_new(s3, "raw", "NS/file.csv", b"a") is False
    assert len(s3.files) == 1
