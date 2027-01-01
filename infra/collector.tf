# Put the Python file in a zip, which is how Lambda receives code.
data "archive_file" "collector" {
  type        = "zip"
  source_file = "${path.module}/../src/collector.py"
  output_path = "${path.module}/build/collector.zip"
}

resource "aws_cloudwatch_log_group" "collector" {
  name              = "/aws/lambda/${var.project}-collector"
  retention_in_days = 14
}

# Let the collector write to its own log only.
data "aws_iam_policy_document" "collector_logs" {
  statement {
    actions   = ["logs:CreateLogStream", "logs:PutLogEvents"]
    resources = ["${aws_cloudwatch_log_group.collector.arn}:*"]
  }
}

resource "aws_iam_role_policy" "collector_logs" {
  name   = "write-logs"
  role   = aws_iam_role.collector.id
  policy = data.aws_iam_policy_document.collector_logs.json
}

resource "aws_lambda_function" "collector" {
  function_name    = "${var.project}-collector"
  role             = aws_iam_role.collector.arn
  runtime          = "python3.14"
  architectures    = ["arm64"]
  handler          = "collector.lambda_handler"
  filename         = data.archive_file.collector.output_path
  source_code_hash = data.archive_file.collector.output_base64sha256
  timeout          = 30
  memory_size      = 256

  environment {
    variables = {
      FEED_URL   = var.feed_url
      PROVINCE   = "NS"
      RAW_BUCKET = aws_s3_bucket.raw.id
    }
  }

  depends_on = [aws_cloudwatch_log_group.collector]
}
