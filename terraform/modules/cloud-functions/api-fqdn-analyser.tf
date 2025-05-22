data "archive_file" "zip-api-fqdnanalyser" {
  type                          = "zip"
  source_dir                    = "../services/cloud-functions/api-fqdn-analyser"
  output_path                   = "${var.artifacts_path}/api-fqdnanalyser.zip"
  excludes                      = ["tests", "__pycache__"]
}

resource "yandex_function" "api-fqdnanalyser" {
  name                          = "api-fqdnanalyser"
  folder_id                     = var.folder_id
  description                   = "FQDN Security Analysis Simulator"
  user_hash                     = data.archive_file.zip-api-fqdnanalyser.output_sha256
  runtime                       = "python312"
  entrypoint                    = "main.handler"
  memory                        = "128"
  execution_timeout             = "10"

  content {
    zip_filename                = data.archive_file.zip-api-fqdnanalyser.output_path
  }
}

output "api_fqdnanalyser_function_id" {
  value                         = yandex_function.api-fqdnanalyser.id
  description                   = "ID of the FQDN Analyser function"
}

output "api_fqdnanalyser_function_name" {
  value                         = yandex_function.api-fqdnanalyser.name
  description                   = "Name of the FQDN Analyser function"
}
