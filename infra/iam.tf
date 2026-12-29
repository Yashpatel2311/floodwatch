# Who can use the role: only AWS Lambda.
data "aws_iam_policy_document" "lambda_trust" {
  statement {
    actions = ["sts:AssumeRole"]

    principals {
      type        = "Service"
      identifiers = ["lambda.amazonaws.com"]
    }
  }
}

resource "aws_iam_role" "collector" {
  name               = "${var.project}-collector"
  assume_role_policy = data.aws_iam_policy_document.lambda_trust.json
}

# What the role can do: only save files in the raw bucket.
data "aws_iam_policy_document" "collector" {
  statement {
    actions   = ["s3:PutObject"]
    resources = ["${aws_s3_bucket.raw.arn}/*"]
  }
}

resource "aws_iam_role_policy" "collector" {
  name   = "write-raw-files"
  role   = aws_iam_role.collector.id
  policy = data.aws_iam_policy_document.collector.json
}
