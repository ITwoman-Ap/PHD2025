resource "yandex_serverless_container" "openai_yandexgpt_adapter" {
  folder_id                     = var.folder_id
  name                          = "openai-yandexgpt-adapter"
  description                   = "Serverless container for OpenAI YandexGPT Adapter"
  service_account_id            = yandex_iam_service_account.openai_yandexgpt_adapter_sa.id

  concurrency                   = 10

  runtime {
    type                        = "http"
  }

  image {
    url                         = "cr.yandex/${var.registry_id}/openai-yandexgpt-adapter:latest"
    environment = {
      LOG_TYPE                  = "yc"
      LOG_LEVEL                 = "DEBUG"
      YC_FOMO_LOG_POLICY        = "false"
      YC_EMBEDDINGS_RATE_LIMIT  = 10
      YC_COMPLETIONS_MODEL_MAP  = "gpt-4o:yandexgpt/latest,gpt-4o-mini:yandexgpt-lite/latest,gpt-3.5:yandexgpt/latest,gpt-3.5-turbo:yandexgpt/latest,gpt-5:yandexgpt/latest,llama-3.1-8b-instruct:llama-lite/latest,llama-3.1-70b-instruct:llama/latest"
      YC_EMBEDDINGS_MODEL_MAP   = "text-embedding-3-large:text-search-doc/latest,text-embedding-3-small:text-search-doc/latest,text-embedding-ada-002:text-search-doc/latest"
    }
  }

  memory                        = 128
  cores                         = 1

  execution_timeout             = "60s"
}

resource "yandex_api_gateway" "openai_yandexgpt_adapter_gateway" {
  folder_id                     = var.folder_id
  name                          = "openai-yandexgpt-adapter-gateway"
  description                   = "openaid adapter"

  spec = <<EOF
openapi: 3.0.0
info:
  title: OpenAI YandexGPT Adapter API
  version: 1.0.0
servers:
  - url: https://${var.folder_name}.apigw.yandexcloud.net
paths:
  /{proxy+}:
    x-yc-apigateway-any-method:
      x-yc-apigateway-integration:
        type: serverless_containers
        container_id: ${yandex_serverless_container.openai_yandexgpt_adapter.id}
        service_account_id: ${yandex_iam_service_account.openai_yandexgpt_adapter_sa.id}
      parameters:
      - explode: false
        in: path
        name: proxy
        required: false
        schema:
          default: '-'
          type: string
        style: simple
EOF
}

resource "yandex_iam_service_account" "openai_yandexgpt_adapter_sa" {
  folder_id                     = var.folder_id
  name                          = "sa-openai-yandexgpt-adapter"
}

resource "yandex_iam_service_account_key" "openai_yandexgpt_adapter_sa_key" {
  service_account_id            = yandex_iam_service_account.openai_yandexgpt_adapter_sa.id
}

resource "yandex_resourcemanager_folder_iam_member" "openai_yandexgpt_adapter_sa_invoker" {
  folder_id                     = var.folder_id
  role                          = "serverless.containers.invoker"
  member                        = "serviceAccount:${yandex_iam_service_account.openai_yandexgpt_adapter_sa.id}"
}

resource "yandex_container_registry_iam_binding" "openai_yandexgpt_adapter_puller" {
  registry_id                   = var.registry_id
  role                          = "container-registry.images.puller"

  members                       = [
    "serviceAccount:${yandex_iam_service_account.openai_yandexgpt_adapter_sa.id}"
  ]
}

output "openai_adapter_domain" {
  value                         = yandex_api_gateway.openai_yandexgpt_adapter_gateway.domain
  description                   = "Domain of the OpenAI adapter service"
}
