data "archive_file" "zip-api-ipanalyser" {
  type                          = "zip"
  source_dir                    = "../services/cloud-functions/api-ip-analyser"
  output_path                   = "${var.artifacts_path}/api-ipanalyser.zip"
  excludes                      = ["tests", "__pycache__"]
}

resource "yandex_function" "api-ipanalyser" {
  name                          = "api-ipanalyser"
  folder_id                     = var.folder_id
  description                   = "IP Security Analysis Simulator"
  user_hash                     = data.archive_file.zip-api-ipanalyser.output_sha256
  runtime                       = "python312"
  entrypoint                    = "main.handler"
  memory                        = "128"
  execution_timeout             = "10"

  content {
    zip_filename                = data.archive_file.zip-api-ipanalyser.output_path
  }
}

output "api_ipanalyser_function_id" {
  value                         = yandex_function.api-ipanalyser.id
  description                   = "ID of the IP Analyser function"
}

output "api_ipanalyser_function_name" {
  value                         = yandex_function.api-ipanalyser.name
  description                   = "Name of the IP Analyser function"
}
