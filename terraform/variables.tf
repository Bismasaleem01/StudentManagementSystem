
variable "network_name" {
  description = "Docker network for Student Management System"
  type        = string
  default     = "student-network"
}

variable "volume_name" {
  description = "Docker volume for persistent student data"
  type        = string
  default     = "student-data"
}
