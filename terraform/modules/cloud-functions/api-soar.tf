data "archive_file" "zip-api-soar" {
  type                          = "zip"
  source_dir                    = "../services/cloud-functions/api-soar"
  output_path                   = "${var.artifacts_path}/api-soar.zip"
  excludes                      = ["tests", "__pycache__"]
}

resource "yandex_function" "api-soar" {
  name                          = "api-soar"
  folder_id                     = var.folder_id
  description                   = "SOAR Events Provider"
  user_hash                     = data.archive_file.zip-api-soar.output_sha256
  runtime                       = "python312"
  entrypoint                    = "main.handler"
  memory                        = "128"
  execution_timeout             = "10"

  content {
    zip_filename                = data.archive_file.zip-api-soar.output_path
  }
}

output "api_soar_function_id" {
  value                         = yandex_function.api-soar.id
  description                   = "ID of the SOAR Events function"
}

output "api_soar_function_name" {
  value                         = yandex_function.api-soar.name
  description                   = "Name of the SOAR Events function"
}
