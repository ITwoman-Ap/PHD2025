data "archive_file" "zip-api-hashanalyser" {
  type                          = "zip"
  source_dir                    = "../services/cloud-functions/api-hash-analyser"
  output_path                   = "${var.artifacts_path}/api-hashanalyser.zip"
  excludes                      = ["tests", "__pycache__"]
}

resource "yandex_function" "api-hashanalyser" {
  name                          = "api-hashanalyser"
  folder_id                     = var.folder_id
  description                   = "Hash Security Analysis Simulator"
  user_hash                     = data.archive_file.zip-api-hashanalyser.output_sha256
  runtime                       = "python312"
  entrypoint                    = "main.handler"
  memory                        = "128"
  execution_timeout             = "10"

  content {
    zip_filename                = data.archive_file.zip-api-hashanalyser.output_path
  }
}

output "api_hashanalyser_function_id" {
  value                         = yandex_function.api-hashanalyser.id
  description                   = "ID of the Hash Analyser function"
}

output "api_hashanalyser_function_name" {
  value                         = yandex_function.api-hashanalyser.name
  description                   = "Name of the Hash Analyser function"
}
