# Original files, exactly as downloaded. Never changed.
resource "aws_s3_bucket" "raw" {
  bucket_prefix = "${var.project}-raw-"

  lifecycle {
    prevent_destroy = true
  }
}

resource "aws_s3_bucket_public_access_block" "raw" {
  bucket = aws_s3_bucket.raw.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

# One row per reading. Can be rebuilt from the raw bucket.
resource "aws_s3_bucket" "clean" {
  bucket_prefix = "${var.project}-clean-"
}

resource "aws_s3_bucket_public_access_block" "clean" {
  bucket = aws_s3_bucket.clean.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
