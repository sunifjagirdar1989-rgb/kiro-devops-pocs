variable "region" {
  type = string
  default = "ap-south-1"
}

variable "project" {
  type = string
  default = "kiro-poc"
}

variable "environment" {
  type = string
  default = "dev"
}

variable "cluster_public_access_cidrs" {
  type = list(string)
  default = ["203.0.113.0/32"]
}

# Replace 203.0.113.0/32 (TEST-NET-3 documentation range) with your own IP /32.
