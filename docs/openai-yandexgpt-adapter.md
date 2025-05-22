# OpenAI-YandexGPT Adapter

The OpenAI-YandexGPT Adapter is a serverless container that provides compatibility between the OpenAI API and Yandex Cloud's Foundation Models (YandexGPT). This adapter allows applications built for OpenAI's API to seamlessly use YandexGPT models.

## Architecture

The adapter is implemented as a FastAPI application that:
1. Receives requests in OpenAI API format
2. Transforms them to Yandex Cloud Foundation Models API format
3. Sends the transformed requests to Yandex Cloud
4. Transforms the responses back to OpenAI API format
5. Returns the transformed responses to the client

```
┌───────────────┐    ┌───────────────────────┐    ┌───────────────┐
│               │    │                       │    │               │
│  Application  │───►│  OpenAI-YandexGPT     │───►│  Yandex Cloud │
│  (OpenAI SDK) │    │      Adapter          │    │  Foundation   │
│               │◄───│                       │◄───│  Models API   │
└───────────────┘    └───────────────────────┘    └───────────────┘
```

## Components

### Main Application

**Path:** `services/serverless-containers/openai-yandexgpt-adapter/main.py`

The main FastAPI application that initializes the server and includes the API routes.

### API Routes

**Path:** `services/serverless-containers/openai-yandexgpt-adapter/app/index.py`

Defines the API endpoints that mirror the OpenAI API:
- `/v1/chat/completions`: For chat completions (equivalent to OpenAI's chat completions)
- `/v1/embeddings`: For generating text embeddings

### Yandex Cloud Integration

**Path:** `services/serverless-containers/openai-yandexgpt-adapter/app/yandex/`

Contains modules for interacting with Yandex Cloud's Foundation Models API:
- `completions.py`: Handles chat completions
- `embeddings.py`: Handles text embeddings
- `models.py`: Defines data models for requests and responses
- `classification.py`: Handles text classification (if implemented)

## Authentication

The adapter uses a special authentication format that combines Yandex Cloud folder ID and API key:

```
Authorization: Bearer <folder_id>@<yandex_api_key>
```

This format allows the adapter to route requests to the correct Yandex Cloud folder and authenticate with the appropriate API key.

## Model Mapping

The adapter maps OpenAI model names to YandexGPT model names using an environment variable:

```
YC_COMPLETIONS_MODEL_MAP=gpt-4o:yandexgpt/latest,gpt-4o-mini:yandexgpt-lite/latest,gpt-3.5:yandexgpt/latest,gpt-3.5-turbo:yandexgpt/latest,gpt-5:yandexgpt/latest
```

This allows applications to use familiar OpenAI model names while actually using YandexGPT models.

## Features

### Chat Completions

The adapter supports:
- Non-streaming responses
- Streaming responses
- Tool calling (equivalent to OpenAI's function calling)
- Temperature control
- Maximum token limits

### Embeddings

The adapter supports generating text embeddings for:
- Single strings
- Batches of strings

## Deployment

The adapter is deployed as a serverless container in Yandex Cloud using Terraform:

**Path:** `terraform/modules/serverless-containers/openai-yandexgpt-adapter.tf`

## Configuration

The adapter is configured using environment variables:

```
YC_COMPLETIONS_MODEL_MAP=gpt-4o:yandexgpt/latest,gpt-4o-mini:yandexgpt-lite/latest,...
YC_FOMO_LOG_POLICY=True
YC_SERVICE_URL=https://llm.api.cloud.yandex.net
YC_COMPLETION_RETRIES=True
```

## Usage Example

```bash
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

## Error Handling

The adapter provides detailed error messages for various scenarios:
- Authentication errors
- Invalid request format
- Yandex Cloud API errors
- Timeout errors

## Logging

The adapter uses structured logging to track:
- Request details
- Response details
- Error information
- Performance metrics

## Health Checks

The adapter provides several endpoints for health monitoring:
- `/health`: Basic health check
- `/readyz`: Readiness probe
- `/livez`: Liveness probe
- `/badge`, `/badge-sha`, `/badge-ref`: Status badges for monitoring dashboards
