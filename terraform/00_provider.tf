terraform {
  required_providers {
    yandex = {
      source = "yandex-cloud/yandex"
    }
  }

  backend "s3" {
    endpoints = {
      s3 = "https://storage.yandexcloud.net"
    }
    key                         = "state.tfstate"
    region                      = "ru-central1"
    skip_region_validation      = true
    skip_credentials_validation = true
    skip_requesting_account_id  = true
    skip_s3_checksum            = true
  }
}

provider "yandex" {
  token                         = var.iam_token
  zone                          = "ru-central1-a"
}

resource "yandex_resourcemanager_folder" "soc-agent" {
  cloud_id                      = var.cloud_id
  name                          = var.folder_name
  description                   = "folder for soc-agent"
}

output "folder_id" {
  value                         = yandex_resourcemanager_folder.soc-agent.id
}
