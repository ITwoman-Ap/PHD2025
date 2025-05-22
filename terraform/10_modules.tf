module "serverless-containers" {
  source                        = "./modules/serverless-containers/"
  folder_id                     = yandex_resourcemanager_folder.soc-agent.id
  folder_name                   = yandex_resourcemanager_folder.soc-agent.name
  registry_id                   = yandex_container_registry.registry.id
}

module "cloud-functions" {
  source                        = "./modules/cloud-functions/"
  folder_id                     = yandex_resourcemanager_folder.soc-agent.id
  folder_name                   = yandex_resourcemanager_folder.soc-agent.name
  openai_adapter_domain         = module.serverless-containers.openai_adapter_domain
  soc_api_tools_domain          = yandex_api_gateway.soc-api-tools.domain
  api_gateway_invoker_sa_id     = yandex_iam_service_account.api-gateway-invoker.id
}
