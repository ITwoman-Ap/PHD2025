variable "iam_token" {
  sensitive                     = true
  description                   = "IAM token for authentication"
}

variable "cloud_id" {
  type                          = string
  description                   = "Cloud ID where resources will be created"
}

variable "folder_name" {
  type                          = string
  description                   = "Name of the folder to create"
}
