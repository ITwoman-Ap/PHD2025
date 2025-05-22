# SOC Agent Documentation

The SOC Agent is a core component of the SOC-Agent platform, providing intelligent security analysis and response capabilities using LangGraph and LLM technologies.

## Architecture

The SOC Agent is built using a multi-agent architecture with specialized agents that work together to analyze security data and provide recommendations. The system uses LangGraph to orchestrate the flow of information between agents.

```
                  ┌─────────────────┐
                  │                 │
                  │   Supervisor    │
                  │     Agent       │
                  │                 │
                  └────────┬────────┘
                           │
                           │ (orchestrates)
                           ▼
          ┌────────────────┼────────────────┐
          │                │                │
┌─────────▼──────────┐ ┌───▼────────────┐ ┌─▼──────────────┐
│                    │ │                │ │                │
│    Enrichment      │ │      SOAR      │ │     CSIRT      │
│      Agent         │ │      Agent     │ │     Agent      │
│                    │ │                │ │                │
└────────────────────┘ └────────────────┘ └────────────────┘
```

## Components

### Supervisor Agent

**Path:** `services/cloud-functions/soc-agent/agent_supervisor.py`

The Supervisor Agent is responsible for:
- Receiving initial security analysis requests
- Determining which specialized agent should handle the request
- Orchestrating the flow of information between agents
- Preventing infinite loops by tracking already processed tasks
- Returning final results to the user

The Supervisor Agent uses a StateGraph to manage the workflow between agents and implements a handoff mechanism to transfer tasks to specialized agents.

### Enrichment Agent

**Path:** `services/cloud-functions/soc-agent/agent_enrich.py`

The Enrichment Agent specializes in analyzing security indicators and enriching them with additional context. It can:
- Analyze IP addresses using the IP Analyzer API
- Analyze domain names using the FQDN Analyzer API
- Analyze file hashes using the Hash Analyzer API

The Enrichment Agent uses a ReAct (Reasoning and Acting) pattern to determine which analysis tools to use based on the input.

### SOAR Agent

**Path:** `services/cloud-functions/soc-agent/agent_soar.py`

The SOAR (Security Orchestration, Automation, and Response) Agent provides recommendations for handling security incidents. It:
- Analyzes security events and alerts
- Retrieves similar past incidents from the SOAR API
- Generates detailed recommendations in Russian for handling the security incident
- Includes immediate actions, investigation steps, mitigation measures, and long-term security improvements

### CSIRT Agent

**Path:** `services/cloud-functions/soc-agent/agent_csirt.py`

The CSIRT (Computer Security Incident Response Team) Agent specializes in incident investigation and timeline creation. It:
- Analyzes security incidents using the available analysis tools
- Extracts and enriches indicators of compromise (IOCs) from the incident data
- Builds a detailed chronological timeline of the security incident
- Maintains a set of processed entities to avoid redundant analysis
- Provides comprehensive investigation results in the language of the request

## Tools

**Path:** `services/cloud-functions/soc-agent/tools.py`

The SOC Agent uses several tools to interact with the API functions:
- `analyze_ip`: Calls the IP Analyzer API to analyze IP addresses
- `analyze_fqdn`: Calls the FQDN Analyzer API to analyze domain names
- `analyze_hash`: Calls the Hash Analyzer API to analyze file hashes
- `get_soar_events`: Retrieves SOAR events from the SOAR API

## LLM Integration

**Path:** `services/cloud-functions/soc-agent/llm.py`

The SOC Agent uses two LLM configurations:
- `small_model`: Used by the Enrichment Agent for basic analysis tasks
- `big_model`: Used by the SOAR Agent for generating detailed recommendations

## API Endpoints

The SOC Agent is exposed through several API endpoints:
- `/v1/agent/enrich/`: Endpoint for the Enrichment Agent
- `/v1/agent/soar/`: Endpoint for the SOAR Agent
- `/v1/agent/csirt/`: Endpoint for the CSIRT Agent
- `/v1/agent/supervisor/`: Endpoint for the Supervisor Agent

## Testing

The SOC Agent components are tested using unit tests and end-to-end tests:
- Unit tests: `services/cloud-functions/soc-agent/tests/`
- End-to-end tests: `tests_e2e/`

## Usage Examples

### Enrichment Agent

```bash
curl -X POST https://<api_gateway>/v1/agent/enrich/ \
-H "Authorization: Bearer <token>" \
-H "Content-Type: application/json" \
-d '{
    "message": "Please analyze the IP 192.168.1.1"
}'
```

### SOAR Agent

```bash
curl -X POST https://<api_gateway>/v1/agent/soar/ \
-H "Authorization: Bearer <token>" \
-H "Content-Type: application/json" \
-d '{
    "message": "Please give me recommendations for the event: {\"alert_type\": \"Suspicious Cloud Activity\", ...}"
}'
```

### Supervisor Agent

```bash
curl -X POST https://<api_gateway>/v1/agent/supervisor/ \
-H "Authorization: Bearer <token>" \
-H "Content-Type: application/json" \
-d '{
    "message": "Please analyze the IP 192.168.1.1"
}'
```

### CSIRT Agent

```bash
curl -X POST https://<api_gateway>/v1/agent/csirt/ \
-H "Authorization: Bearer <token>" \
-H "Content-Type: application/json" \
-d '{
    "message": "С адреса 192.168.1.1 была выполнена атака. Проведи расследование и создай таймлайн атаки."
}'
```
