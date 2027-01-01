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

variable "feed_url" {
  description = "Water level file to download"
  type        = string
  default     = "https://dd.weather.gc.ca/today/hydrometric/csv/NS/hourly/NS_hourly_hydrometric.csv"
}
