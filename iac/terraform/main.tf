# Exemple Terraform simple (IaC) : déploie notre application dans Docker
# Lancer en local (si Terraform est installé) :
#   terraform init
#   terraform plan
#   terraform apply

terraform {
  required_version = ">= 1.5.0"
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

variable "app_image" {
  description = "Image Docker de l'application (à figer par tag ou digest)"
  type        = string
  default     = "devsecops-demo-app:1.0.0"
}

variable "app_port" {
  description = "Port local exposé"
  type        = number
  default     = 5000
}

# Réseau Docker isolé pour l'application
resource "docker_network" "app_net" {
  name = "devsecops-demo-network"
}

# Volume persistant pour la base SQLite
resource "docker_volume" "app_data" {
  name = "devsecops-demo-data"
}

# Conteneur durci (non-root déjà défini dans le Dockerfile)
resource "docker_container" "web" {
  name  = "devsecops-demo-app-tf"
  image = var.app_image

  restart           = "unless-stopped"
  read_only         = true
  must_run          = true
  privileged        = false
  security_opts     = ["no-new-privileges:true"]

  capabilities {
    drop = ["ALL"]
  }

  env = [
    "DB_PATH=/data/tasks.db"
  ]

  ports {
    internal = 5000
    external = var.app_port
    ip       = "127.0.0.1"
  }

  volumes {
    volume_name    = docker_volume.app_data.name
    container_path = "/data"
  }

  networks_advanced {
    name = docker_network.app_net.name
  }
}
