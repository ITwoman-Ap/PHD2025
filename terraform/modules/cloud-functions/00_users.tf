resource "yandex_iam_service_account" "sa-llm-user" {
  folder_id                     = var.folder_id
  name                          = "sa-llm-user"
  description                   = "Service account for accessing LLM(GPT) API token in Lockbox"
}

resource "yandex_resourcemanager_folder_iam_member" "sa-gpt_binding" {
  folder_id                     = var.folder_id
  role                          = "ai.languageModels.user"
  member                        = "serviceAccount:${yandex_iam_service_account.sa-llm-user.id}"
}

resource "yandex_iam_service_account_api_key" "sa-llm-key" {
  service_account_id            = yandex_iam_service_account.sa-llm-user.id
  description                   = "Key for GPT access"
  scopes                        = ["yc.ai.languageModels.execute"]
  output_to_lockbox {
    entry_for_secret_key        = "token"
    secret_id                   = yandex_lockbox_secret.llm_api_token.id
  }
}
