# Infrastructure Documentation

The SOC-Agent platform is deployed on Yandex Cloud using Terraform for infrastructure as code. This document describes the infrastructure components and their configuration.

## Directory Structure

```
terraform/
  ├── 00_provider.tf          # Terraform provider configuration
  ├── 00_variables.tf         # Global variables
  ├── 05_users.tf             # IAM users and permissions
  ├── 10_modules.tf           # Module imports
  ├── 20_container_registry.tf # Container registry configuration
  ├── 40_soc_api_gateway.tf   # API Gateway configuration
  └── modules/
      ├── cloud-functions/    # Cloud Functions module
      │   ├── 00_main.tf      # Module configuration
      │   ├── 00_secrets.tf   # Secrets management
      │   ├── 00_users.tf     # Service accounts
      │   ├── 00_variables.tf # Module variables
      │   ├── api-fqdn-analyser.tf # FQDN Analyzer function
      │   ├── api-hash-analyser.tf # Hash Analyzer function
      │   ├── api-ip-analyser.tf   # IP Analyzer function
      │   ├── api-soar.tf          # SOAR API function
      │   ├── soc-agent-enrich.tf  # Enrichment Agent function
      │   ├── soc-agent-soar.tf    # SOAR Agent function
      │   ├── soc-agent-csirt.tf   # CSIRT Agent function
      │   └── soc-agent-supervisor.tf # Supervisor Agent function
      └── serverless-containers/ # Serverless Containers module
          ├── 00_main.tf        # Module configuration
          ├── 00_variables.tf   # Module variables
          └── openai-yandexgpt-adapter.tf # OpenAI-YandexGPT Adapter
```

## Main Components

### Provider Configuration

**Path:** `terraform/00_provider.tf`

Configures the Yandex Cloud provider for Terraform, including:
- Provider version
- Authentication method
- Backend configuration for storing Terraform state

### Variables

**Path:** `terraform/00_variables.tf`

Defines global variables used across the Terraform configuration, including:
- Cloud ID
- Folder name
- Service account names
- Region settings

### Users and Permissions

**Path:** `terraform/05_users.tf`

Configures IAM users and service accounts with appropriate permissions for:
- Deploying and managing cloud functions
- Accessing container registry
- Managing API Gateway
- Accessing secrets

### Container Registry

**Path:** `terraform/20_container_registry.tf`

Configures the container registry for storing Docker images, including:
- Registry creation
- Access permissions
- Lifecycle policies

### API Gateway

**Path:** `terraform/40_soc_api_gateway.tf`

Configures the API Gateway that exposes the cloud functions and serverless containers, including:
- Gateway creation
- Domain configuration
- Route definitions
- Security settings

## Modules

### Cloud Functions Module

**Path:** `terraform/modules/cloud-functions/`

Manages the deployment of cloud functions, including:
- Function creation
- Environment variables
- Memory and CPU allocation
- Trigger configuration
- Service account assignment

Each cloud function has its own configuration file:
- `api-fqdn-analyser.tf`: FQDN Analyzer function
- `api-hash-analyser.tf`: Hash Analyzer function
- `api-ip-analyser.tf`: IP Analyzer function
- `api-soar.tf`: SOAR API function
- `soc-agent-enrich.tf`: Enrichment Agent function
- `soc-agent-soar.tf`: SOAR Agent function
- `soc-agent-csirt.tf`: CSIRT Agent function
- `soc-agent-supervisor.tf`: Supervisor Agent function

### Serverless Containers Module

**Path:** `terraform/modules/serverless-containers/`

Manages the deployment of serverless containers, including:
- Container creation
- Image configuration
- Resource allocation
- Scaling settings
- Environment variables

Currently includes:
- `openai-yandexgpt-adapter.tf`: OpenAI-YandexGPT Adapter container

## Deployment

The infrastructure is deployed using the following commands:

```bash
# Initialize Terraform
make infra_init

# Validate Terraform configuration
make infra_validate

# Plan infrastructure changes
make infra_plan

# Apply infrastructure changes
make infra_apply
```

## Secrets Management

Secrets are managed using Yandex Cloud Lockbox and GitHub Secrets:

1. Local secrets are stored in the `.env` file
2. GitHub secrets are created using the `make env_to_github` command
3. Terraform uses these secrets to configure the infrastructure

## Cleanup

To destroy the infrastructure, use:

```bash
make destroy
```

This will prompt for confirmation before destroying all resources.

## CI/CD Integration

The infrastructure deployment is integrated with GitHub Actions for CI/CD:

1. Pre-commit and pre-push hooks ensure code quality
2. GitHub Actions workflows deploy the infrastructure on changes
3. Terraform state is stored in Yandex Object Storage for collaboration
