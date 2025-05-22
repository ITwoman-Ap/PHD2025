# SOC-Agent: SOC Automation Platform

Agent is a comprehensive Security Operations Center (SOC) automation platform built on Yandex Cloud. It provides a suite of tools for security analysis, enrichment, and automated response using AI-powered agents.

## Project Components

### SOC Agent System
- **Supervisor Agent**: Orchestrates tasks between specialized agents
- **Enrichment Agent**: Analyzes security indicators (IP, FQDN, hash) and enriches alerts with context
- **SOAR Agent**: Provides Security Orchestration, Automation and Response capabilities
- **CSIRT Agent**: Investigates security incidents and creates detailed chronological timelines

### Cloud Functions
- **API Analyzers**: Specialized functions for analyzing different types of security indicators:
  - IP Analyzer
  - FQDN Analyzer
  - Hash Analyzer
- **SOAR API**: Provides access to security orchestration and response system

### OpenAI-YandexGPT Adapter
A serverless container that adapts the OpenAI SDK interface to work with Yandex Cloud's Foundation Models, allowing the use of YandexGPT with tools built for OpenAI.

## Getting Started

### Prerequisites
- Yandex Cloud account
- GitHub account with repository for CI/CD
- `yc` CLI tool installed and configured

### Project Setup
1. Clone this repository
2. Copy `.env.example` to `.env` and fill in the required variables:
   ```sh
   cp .env.example .env
   ```
3. Configure GitHub access:
   * Go to your GitHub account settings
   * Navigate to Developer settings -> Personal access tokens -> Fine-grained tokens
   * Generate a new token with `repo` scope and `Secrets` read/write permissions
   * Copy the token to `GITHUB_PAT` in your `.env` file
   * Set `GITHUB_OWNER` to your GitHub username
   * Set `GITHUB_REP` to your repository name

4. Configure Yandex Cloud settings in `.env`:
   * `TF_VAR_sa_name`: Service account name for cloud management with admin rights
   * `TF_VAR_cloud_id`: Your Yandex Cloud ID
   * `TF_VAR_folder_name`: Project folder name in Yandex Cloud
   * `TF_VAR_backend_*`: Parameters for Terraform backend storage

5. Set up Git hooks (optional):
   ```sh
   make _set_hooks
   ```

6. Bootstrap the infrastructure twice to create secrets:
   ```sh
   make _bootstrap_infrastructure
   ```

## Development

### Running Tests
```sh
make tests
```

### Infrastructure Management
- Initialize Terraform:
  ```sh
  make infra_init
  ```
- Validate Terraform configuration:
  ```sh
  make infra_validate
  ```
- Plan infrastructure changes:
  ```sh
  make infra_plan
  ```
- Apply infrastructure changes:
  ```sh
  make infra_apply
  ```
- Destroy infrastructure:
  ```sh
  make destroy
  ```

### Managing Secrets
Upload environment variables to GitHub secrets:
```sh
make env_to_github
```

## Testing the OpenAI-YandexGPT Adapter

```sh
curl -X POST https://<your_adapter>.apigw.yandexcloud.net/v1/chat/completions \
-H "Authorization: Bearer <folder_id>@<yandex_api_key>" \
-H "Content-Type: application/json" \
-d '{
    "model": "yandexgpt/latest",
    "messages": [
        {"role": "user", "content": "В каком году Гагарин полетел в космос?"},
        {"role": "assistant", "content": "В 1961."},
        {"role": "user", "content": "Как назывался корабль?"}
    ]
}'
```

## Documentation
- [Project Overview](docs/index.md)
- [Cloud Functions](docs/functions.md)
- [SOC Agent](docs/soc-agent.md)
- [Infrastructure](docs/infrastructure.md)
- [OpenAI-YandexGPT Adapter](docs/openai-yandexgpt-adapter.md)
- [End-to-End Testing](tests_e2e/README.md)
- [Yandex Terraform Provider](https://terraform-provider.yandexcloud.net/)
