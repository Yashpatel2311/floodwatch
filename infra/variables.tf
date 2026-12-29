variable "region" {
  description = "AWS region for all resources"
  type        = string
  default     = "us-east-2"
}

variable "project" {
  description = "Name used for resources and tags"
  type        = string
  default     = "floodwatch"
}
