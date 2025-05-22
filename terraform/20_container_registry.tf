resource "yandex_container_registry" "registry" {
  folder_id                     = yandex_resourcemanager_folder.soc-agent.id
  name                          = "container-registry"
}

resource "yandex_container_repository" "openai-yandexgpt-adapter" {
  name                          = "${yandex_container_registry.registry.id}/openai-yandexgpt-adapter"
}

resource "yandex_container_repository_lifecycle_policy" "openai-yandexgpt-adapter_lifecycle_policy" {
  name                          = "openai-yandexgpt-adapter-policy"
  status                        = "active"
  repository_id                 = yandex_container_repository.openai-yandexgpt-adapter.id

  rule {
    description                 = "only three"
    untagged                    = true
    tag_regexp                  = ".*"
    retained_top                = 3
  }
}

output "docker_registry_id" {
  value                         = yandex_container_registry.registry.id
  description                   = "ID of the Docker container registry"
}
