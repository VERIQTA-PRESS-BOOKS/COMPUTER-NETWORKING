variable "aws_region" {
  description = "AWS deployment region"
  type        = string
  default     = "us-east-1"
}

variable "availability_zone" {
  description = "An available zone in the selected region"
  type        = string
}
