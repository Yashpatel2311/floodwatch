output "raw_bucket_arn" {
  value = aws_s3_bucket.raw.arn
}

output "collector_role_arn" {
  value = aws_iam_role.collector.arn
}
