terraform {
  required_providers {
    yandex = {
      source                    = "yandex-cloud/yandex"
    }
  }
}

output "openai_yandexgpt_adapter_gateway_domain" {
  value                         = yandex_api_gateway.openai_yandexgpt_adapter_gateway.domain
  description                   = "Domain of the OpenAI YandexGPT Adapter API Gateway"
}
