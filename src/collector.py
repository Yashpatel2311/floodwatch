"""Download the water level file and save the original in S3."""

import hashlib
import os
import urllib.request
from datetime import datetime, timezone


def build_key(province, content, now):
    """Same content on the same day always gives the same file name."""
    digest = hashlib.sha256(content).hexdigest()[:16]
    return f"{province}/{now:%Y-%m-%d}/{digest}.csv"


def save_if_new(s3, bucket, key, content):
    """Save the file. Return False if it was already there."""
    try:
        s3.put_object(Bucket=bucket, Key=key, Body=content, IfNoneMatch="*")
    except s3.exceptions.ClientError as error:
        if error.response["Error"]["Code"] == "PreconditionFailed":
            return False
        raise
    return True


def lambda_handler(event, context):
    """AWS runs this function each time the collector starts."""
    import boto3  # already installed inside AWS Lambda

    with urllib.request.urlopen(os.environ["FEED_URL"], timeout=20) as response:
        content = response.read()

    key = build_key(os.environ["PROVINCE"], content, datetime.now(timezone.utc))
    saved = save_if_new(boto3.client("s3"), os.environ["RAW_BUCKET"], key, content)
    return {"key": key, "saved": saved}
