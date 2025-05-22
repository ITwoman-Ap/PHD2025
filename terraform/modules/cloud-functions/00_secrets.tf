resource "yandex_lockbox_secret" "llm_api_token" {
  folder_id                     = var.folder_id
  name                          = "llm_api_token"
  description                   = "API token for LLM (GPT) service"
}


resource "yandex_lockbox_secret_iam_binding" "llm_api_token_accessor" {
  secret_id                     = yandex_lockbox_secret.llm_api_token.id
  role                          = "lockbox.payloadViewer"
  members                       = [
    "serviceAccount:${yandex_iam_service_account.sa-llm-user.id}",
  ]
}

data "yandex_lockbox_secret_version" "llm_api_token_latest" {
  secret_id                     = yandex_lockbox_secret.llm_api_token.id
}
