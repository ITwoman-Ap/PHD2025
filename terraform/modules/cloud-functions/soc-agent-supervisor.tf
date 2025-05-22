data "archive_file" "zip-soc-agent-supervisor" {
  type                          = "zip"
  source_dir                    = "../services/cloud-functions/soc-agent"
  output_path                   = "${var.artifacts_path}/soc-agent-supervisor.zip"
  excludes                      = ["tests", "__pycache__"]
}

resource "yandex_function" "soc-agent-supervisor" {
  name                          = "soc-agent-supervisor"
  folder_id                     = var.folder_id
  description                   = "Supervisor Agent for orchestrating SOC agents"
  user_hash                     = data.archive_file.zip-soc-agent-supervisor.output_sha256
  runtime                       = "python312"
  entrypoint                    = "agent_supervisor.handler"
  memory                        = "256"
  execution_timeout             = "300"
  service_account_id            = yandex_iam_service_account.sa-llm-user.id

  content {
    zip_filename                = data.archive_file.zip-soc-agent-supervisor.output_path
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

output "soc_agent_supervisor_function_id" {
  value                         = yandex_function.soc-agent-supervisor.id
  description                   = "ID of the Supervisor Agent function"
}

output "soc_agent_supervisor_function_name" {
  value                         = yandex_function.soc-agent-supervisor.name
  description                   = "Name of the Supervisor Agent function"
}
