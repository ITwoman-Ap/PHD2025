# Cloud Functions

This document describes the cloud functions used in the SOC-Agent platform. Each function is responsible for a specific security analysis task or agent functionality.

## Directory Structure

```
services/cloud-functions/
  api-ip-analyser/         # IP address analysis API
  api-fqdn-analyser/       # Domain/FQDN analysis API
  api-hash-analyser/       # File hash analysis API
  api-soar/                # Security Orchestration and Response API
  soc-agent/               # SOC Agent components
```

## API Functions

### IP Analyzer

**Path:** `services/cloud-functions/api-ip-analyser/`

Analyzes IP addresses and returns security-related information. The function accepts both GET and POST requests:
- GET: With query parameter `ip=<ip_address>`
- POST: With JSON body containing `{"ip": "<ip_address>"}`

Response includes:
- IP address
- FQDN (if available)
- Reputation score
- Country of origin
- ASN information
- Known threats associated with the IP
- Last seen date

### FQDN Analyzer

**Path:** `services/cloud-functions/api-fqdn-analyser/`

Analyzes domain names and returns security-related information. The function accepts both GET and POST requests:
- GET: With query parameter `domain=<domain_name>`
- POST: With JSON body containing `{"domain": "<domain_name>"}`

Response includes:
- Domain name
- Reputation score
- Registrar information
- Creation date
- Known threats associated with the domain
- Related IP addresses

### Hash Analyzer

**Path:** `services/cloud-functions/api-hash-analyser/`

Analyzes file hashes and returns security-related information. The function accepts both GET and POST requests:
- GET: With query parameter `hash=<hash_value>`
- POST: With JSON body containing `{"hash": "<hash_value>"}`

Response includes:
- Hash value
- Hash type (SHA-256, MD5, etc.)
- Verdict (malicious, suspicious, clean)
- Confidence level
- First and last seen dates
- Malware family (if applicable)
- Detection rate

### SOAR API

**Path:** `services/cloud-functions/api-soar/`

Provides access to Security Orchestration, Automation, and Response (SOAR) events and playbooks. The function returns a collection of SOAR events from a YAML data file that can be used for reference when analyzing security incidents.

## SOC Agent Functions

The SOC Agent is composed of multiple specialized agents that work together to analyze security data and provide recommendations:

- **Supervisor Agent**: Orchestrates the workflow between specialized agents
- **Enrichment Agent**: Analyzes and enriches security indicators with additional context
- **SOAR Agent**: Provides recommendations for handling security incidents
- **CSIRT Agent**: Investigates security incidents and creates detailed timelines

For detailed information about the SOC Agent components, see [SOC Agent Documentation](soc-agent.md).

## API Gateway Integration

All cloud functions are exposed through an API Gateway, making them accessible via HTTP endpoints. The API Gateway configuration is managed through Terraform in the `terraform/40_soc_api_gateway.tf` file.

## Testing

End-to-end tests for these functions are available in the `tests_e2e` directory. For more information on testing, see the [End-to-End Testing Documentation](../tests_e2e/README.md).
