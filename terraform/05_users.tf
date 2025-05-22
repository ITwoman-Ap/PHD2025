resource "yandex_iam_service_account" "terraform-deployer" {
  folder_id                     = yandex_resourcemanager_folder.soc-agent.id
  name                          = "terraform-deployer"
  description                   = "Account for deploy infrastructure"
}

resource "yandex_resourcemanager_folder_iam_member" "terraform_deployer_binding" {
  folder_id                     = yandex_resourcemanager_folder.soc-agent.id
  role                          = "admin"  # admin, but not editor to ability to create new iam users and give them rights inside folder
  member                        = "serviceAccount:${yandex_iam_service_account.terraform-deployer.id}"
}

resource "yandex_iam_service_account" "api-gateway-invoker" {
  folder_id                     = yandex_resourcemanager_folder.soc-agent.id
  name                          = "sa-api-gateway-invoker"
  description                   = "Service account for API Gateway to invoke functions"
}
