#!/bin/bash

TERRAFORM_DIR="terraform"

if [ ! -d "$TERRAFORM_DIR" ]; then
  echo "Error: Terraform directory '$TERRAFORM_DIR' not found."
  exit 1
fi

cd "$TERRAFORM_DIR"
terraform init -backend=false
terraform validate

if [ $? -ne 0 ]; then
  echo "Terraform validation failed. Please fix the issues before pushing."
  exit 1
else
  echo "Terraform validation succeeded."
fi

exit 0
