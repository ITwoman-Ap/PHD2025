data "archive_file" "zip-soc-agent-enrich" {
  type                          = "zip"
  source_dir                    = "../services/cloud-functions/soc-agent"
  output_path                   = "${var.artifacts_path}/soc-agent-enrich.zip"
  excludes                      = ["tests", "__pycache__"]
}

resource "yandex_function" "soc-agent-enrich" {
  name                          = "soc-agent-enrich"
  folder_id                     = var.folder_id
  description                   = "SOC Agent for entity enrichment"
  user_hash                     = data.archive_file.zip-soc-agent-enrich.output_sha256
  runtime                       = "python312"
  entrypoint                    = "agent_enrich.handler"
  memory                        = "256"
  execution_timeout             = "300"
  service_account_id            = yandex_iam_service_account.sa-llm-user.id

  content {
    zip_filename                = data.archive_file.zip-soc-agent-enrich.output_path
  }

  environment = {
    OPENAI_ADAPTER_URL          = "https://${var.openai_adapter_domain}"
    FOLDER_ID                   = var.folder_id
    SOC_API_URL                 = "https://${var.soc_api_tools_domain}"
  }

  secrets {
    id                          = yandex_lockbox_secret.llm_api_token.id
    version_id                  = data.yandex_lockbox_secret_version.llm_api_token_latest.id
    key                         = "token"
    environment_variable        = "LLM_API_TOKEN"
  }
}

resource "yandex_function_iam_binding" "soc-agent-enrich-invoker-binding" {
  function_id                   = yandex_function.soc-agent-enrich.id
  role                          = "serverless.functions.invoker"
  members                       = [
    "serviceAccount:${var.api_gateway_invoker_sa_id}",
  ]
}

output "soc_agent_enrich_function_id" {
  value                         = yandex_function.soc-agent-enrich.id
  description                   = "ID of the SOC Agent Enrich function"
}

output "soc_agent_enrich_function_name" {
  value                         = yandex_function.soc-agent-enrich.name
  description                   = "Name of the SOC Agent Enrich function"
}
