
terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.6"
    }
  }
}

provider "docker" {}

resource "docker_network" "student_network" {
  name = var.network_name
}

resource "docker_volume" "student_data" {
  name = var.volume_name
}
