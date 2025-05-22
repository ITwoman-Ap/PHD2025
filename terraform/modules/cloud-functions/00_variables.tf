variable "folder_id" {
  description                   = "The ID of the folder where resources will be created."
  type                          = string
}

variable "folder_name" {
  description                   = "Name of the folder"
  type                          = string
}

variable "artifacts_path" {
  description                   = "Path where artifacts saved"
  type                          = string
  default                       = ".artifacts"
}

variable "api_gateway_invoker_sa_id" {
  description                   = "ID of the service account used to invoke API Gateway functions"
  type                          = string
}

variable "openai_adapter_domain" {
  description                   = "Domain of the OpenAI adapter service"
  type                          = string
}

variable "soc_api_tools_domain" {
  description                   = "Domain of the SOC API Tools Gateway"
  type                          = string
}
