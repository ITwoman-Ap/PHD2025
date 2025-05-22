# SOC-Agent Documentation

Welcome to the SOC-Agent documentation. This documentation provides comprehensive information about the SOC-Agent platform, its components, and how to use them.

## Overview

SOC-Agent is a comprehensive Security Operations Center (SOC) automation platform built on Yandex Cloud. It provides a suite of tools for security analysis, enrichment, and automated response using AI-powered agents.

## Table of Contents

### Core Components

- [Cloud Functions](functions.md) - Documentation for the security analysis API functions
- [SOC Agent](soc-agent.md) - Documentation for the SOC Agent components and architecture
- [OpenAI-YandexGPT Adapter](openai-yandexgpt-adapter.md) - Documentation for the OpenAI API compatibility layer

### Infrastructure

- [Infrastructure](infrastructure.md) - Documentation for the Terraform-managed infrastructure

### Testing

- [End-to-End Testing](../tests_e2e/README.md) - Documentation for the end-to-end testing framework

## Getting Started

To get started with the SOC-Agent platform, follow these steps:

1. Clone the repository
2. Set up the environment variables in `.env` file
3. Bootstrap the infrastructure with `make bootstrap_infrastructure`
4. Test the deployment with `make tests`

For detailed setup instructions, see the [main README](../README.md).

## Architecture

The SOC-Agent platform consists of several interconnected components:

```
┌─────────────────────┐
│                     │
│    API Gateway      │
│                     │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│                     │
│   Cloud Functions   │◄────┐
│                     │     │
└─────────┬───────────┘     │
          │                 │
          ▼                 │
┌─────────────────────┐     │
│                     │     │
│     SOC Agent       │─────┘
│    (Supervisor,     │
│  Enrichment, SOAR,  │
│      CSIRT)         │
└─────────────────────┘

┌─────────────────────┐
│                     │
│  OpenAI-YandexGPT   │
│      Adapter        │
│                     │
└─────────────────────┘
```

## API Reference

The SOC-Agent platform exposes several API endpoints:

- `/v1/cti/ip-analyse` - IP address analysis
- `/v1/cti/fqdn-analyse` - Domain/FQDN analysis
- `/v1/cti/hash-analyse` - File hash analysis
- `/v1/soar/events` - SOAR events
- `/v1/agent/enrich` - Enrichment Agent
- `/v1/agent/soar` - SOAR Agent
- `/v1/agent/csirt` - CSIRT Agent
- `/v1/agent/supervisor` - Supervisor Agent

For detailed API documentation, see the [Cloud Functions](functions.md) and [SOC Agent](soc-agent.md) documentation.

## Contributing

To contribute to the SOC-Agent platform:

1. Set up the development environment
2. Make your changes
3. Run tests with `make tests`
4. Submit a pull request

## License

This project is licensed under the terms specified in the LICENSE file.
