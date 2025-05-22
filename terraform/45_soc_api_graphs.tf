resource "yandex_api_gateway" "soc-api-agents" {
  name                          = "soc-api-agents"
  description                   = "API Gateway for SOC API Agents"
  folder_id                     = yandex_resourcemanager_folder.soc-agent.id

  spec = <<-EOT
    openapi: 3.0.0
    info:
      title: SOC API Agents
      version: 1.0.0
    paths:
      /v1/agent/enrich:
        post:
          requestBody:
            content:
              application/json:
                schema:
                  type: object
          x-yc-apigateway-integration:
            type: cloud_functions
            function_id: ${module.cloud-functions.soc_agent_enrich_function_id}
            service_account_id: ${yandex_iam_service_account.api-gateway-invoker.id}
      /v1/agent/soar:
        post:
          requestBody:
            content:
              application/json:
                schema:
                  type: object
          x-yc-apigateway-integration:
            type: cloud_functions
            function_id: ${module.cloud-functions.soc_agent_soar_function_id}
            service_account_id: ${yandex_iam_service_account.api-gateway-invoker.id}
      /v1/agent/csirt:
        post:
          requestBody:
            content:
              application/json:
                schema:
                  type: object
          x-yc-apigateway-integration:
            type: cloud_functions
            function_id: ${module.cloud-functions.soc_agent_csirt_function_id}
            service_account_id: ${yandex_iam_service_account.api-gateway-invoker.id}
      /v1/agent/supervisor:
        post:
          requestBody:
            content:
              application/json:
                schema:
                  type: object
          x-yc-apigateway-integration:
            type: cloud_functions
            function_id: ${module.cloud-functions.soc_agent_supervisor_function_id}
            service_account_id: ${yandex_iam_service_account.api-gateway-invoker.id}
  EOT

  depends_on = [
    module.cloud-functions
  ]
}

resource "yandex_function_iam_binding" "soc-agent-soar-invoker-binding" {
  function_id                   = module.cloud-functions.soc_agent_soar_function_id
  role                          = "serverless.functions.invoker"
  members                       = [
    "serviceAccount:${yandex_iam_service_account.api-gateway-invoker.id}",
  ]
}

resource "yandex_function_iam_binding" "soc-agent-supervisor-invoker-binding" {
  function_id                   = module.cloud-functions.soc_agent_supervisor_function_id
  role                          = "serverless.functions.invoker"
  members                       = [
    "serviceAccount:${yandex_iam_service_account.api-gateway-invoker.id}",
  ]
}

resource "yandex_function_iam_binding" "soc-agent-enrich-invoker-binding" {
  function_id                   = module.cloud-functions.soc_agent_enrich_function_id
  role                          = "serverless.functions.invoker"
  members                       = [
    "serviceAccount:${yandex_iam_service_account.api-gateway-invoker.id}",
  ]
}

resource "yandex_function_iam_binding" "soc-agent-csirt-invoker-binding" {
  function_id                   = module.cloud-functions.soc_agent_csirt_function_id
  role                          = "serverless.functions.invoker"
  members                       = [
    "serviceAccount:${yandex_iam_service_account.api-gateway-invoker.id}",
  ]
}

output "soc_api_agents_domain" {
  value                         = yandex_api_gateway.soc-api-agents.domain
  description                   = "Domain of the SOC API Agents Gateway"
}
