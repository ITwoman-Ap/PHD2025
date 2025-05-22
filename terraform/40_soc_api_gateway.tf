resource "yandex_api_gateway" "soc-api-tools" {
  name                          = "soc-api-tools"
  description                   = "API Gateway for SOC API Tools"
  folder_id                     = yandex_resourcemanager_folder.soc-agent.id

  spec = <<-EOT
    openapi: 3.0.0
    info:
      title: SOC API Tools
      version: 1.0.0
    paths:
      /v1/cti/ip-analyse:
        get:
          summary: Analyse IP security
          operationId: ipAnalyse
          parameters:
            - name: ip
              in: query
              description: IP address to analyse
              required: true
              schema:
                type: string
          x-yc-apigateway-integration:
            type: cloud_functions
            function_id: ${module.cloud-functions.api_ipanalyser_function_id}
            service_account_id: ${yandex_iam_service_account.api-gateway-invoker.id}
      /v1/cti/fqdn-analyse:
        get:
          summary: Analyse FQDN security
          operationId: fqdnAnalyse
          parameters:
            - name: domain
              in: query
              description: Domain to analyse
              required: true
              schema:
                type: string
          x-yc-apigateway-integration:
            type: cloud_functions
            function_id: ${module.cloud-functions.api_fqdnanalyser_function_id}
            service_account_id: ${yandex_iam_service_account.api-gateway-invoker.id}
      /v1/cti/hash-analyse:
        get:
          summary: Analyse hash security
          operationId: hashAnalyse
          parameters:
            - name: hash
              in: query
              description: Hash to analyse
              required: true
              schema:
                type: string
          x-yc-apigateway-integration:
            type: cloud_functions
            function_id: ${module.cloud-functions.api_hashanalyser_function_id}
            service_account_id: ${yandex_iam_service_account.api-gateway-invoker.id}
      /v1/soar/events:
        get:
          summary: Get SOAR events
          operationId: soarEvents
          x-yc-apigateway-integration:
            type: cloud_functions
            function_id: ${module.cloud-functions.api_soar_function_id}
            service_account_id: ${yandex_iam_service_account.api-gateway-invoker.id}
  EOT
}

resource "yandex_function_iam_binding" "api-ipanalyser-invoker-binding" {
  function_id                   = module.cloud-functions.api_ipanalyser_function_id
  role                          = "serverless.functions.invoker"
  members                       = [
    "serviceAccount:${yandex_iam_service_account.api-gateway-invoker.id}",
  ]
}

resource "yandex_function_iam_binding" "api-fqdnanalyser-invoker-binding" {
  function_id                   = module.cloud-functions.api_fqdnanalyser_function_id
  role                          = "serverless.functions.invoker"
  members                       = [
    "serviceAccount:${yandex_iam_service_account.api-gateway-invoker.id}",
  ]
}

resource "yandex_function_iam_binding" "api-hashanalyser-invoker-binding" {
  function_id                   = module.cloud-functions.api_hashanalyser_function_id
  role                          = "serverless.functions.invoker"
  members                       = [
    "serviceAccount:${yandex_iam_service_account.api-gateway-invoker.id}",
  ]
}

resource "yandex_function_iam_binding" "api-soar-invoker-binding" {
  function_id                   = module.cloud-functions.api_soar_function_id
  role                          = "serverless.functions.invoker"
  members                       = [
    "serviceAccount:${yandex_iam_service_account.api-gateway-invoker.id}",
  ]
}

output "soc_api_tools_domain" {
  value                         = yandex_api_gateway.soc-api-tools.domain
  description                   = "Domain of the SOC API Tools Gateway"
}
