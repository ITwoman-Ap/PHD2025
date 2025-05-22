# End-to-End Testing for SOC Agent

This directory contains scripts for end-to-end testing of the SOC Agent API endpoints.

## QA Comparison Test

The `test_qa_comparison.py` script loads questions and expected answers from a YAML file, sends each question to the API, and compares the expected answer with the actual response using a text similarity algorithm.

### Usage

```bash
make tests
```

Or run directly:

```bash
uv run tests_e2e/test_qa_comparison.py --yaml tests_e2e/qa_database.yaml
```

Optional parameters:
- `--answer-len`: Maximum length of answer string to display (default: 300)
- `--yaml`: Path to YAML database file (default: tests_e2e/qa_database.yaml)

### YAML Database Format

The YAML database should have the following structure:

```yaml
- id: "unique_id"
  question: "Question text"
  answer: "Expected answer"
  url: "API endpoint URL"
  method: "HTTP method (GET or POST)"

- id: "another_id"
  question: "Another question"
  answer: "Another expected answer"
  url: "API endpoint URL"
  method: "HTTP method (GET or POST)"
```

For GET requests, the question should be formatted as a query parameter string (e.g., "ip=192.168.1.1").
For POST requests, the question is sent as the "message" field in the JSON body.

### Response Handling

The script handles different response formats:
- JSON responses with a "recommendation" field
- JSON responses with a "message" field
- Plain text responses
- Other JSON responses (returned as formatted JSON)

### Comparison Algorithm

The script uses a text similarity algorithm to compare expected and actual answers:
- Exact matches receive a 100% score
- Partial matches (one text contains the other) receive an 80% score
- Other matches are scored based on the percentage of common words
- A score of 50% or higher is considered a PASS

### Output Format

The script uses the logging system to output results. For each question, it logs one line in the following format:

```
[STATUS] [SCORE%] [ID] Question text (truncated if too long)
```

Where:
- STATUS: PASS or FAIL
- SCORE: Percentage score from the comparison
- ID: Question ID from the YAML file

Successful tests are logged at INFO level, while failed tests are logged at WARNING level with additional details including the reason for failure and snippets of the expected and actual answers.

## Test Cases

The default qa_database.yaml includes test cases for:
- IP address analysis
- SOAR recommendations for security events
- Domain analysis
- Hash analysis
- CSIRT incident investigation and timeline creation

### Testing the CSIRT Agent

To test the CSIRT Agent, add test cases to the qa_database.yaml file with the following structure:

```yaml
- id: "csirt_test_1"
  question: "С адреса 192.168.1.1 была выполнена атака. Проведи расследование и создай таймлайн атаки."
  answer: |
    'Expected timeline response with investigation details...'
  api_config:
    api_type: "agents"
    path: "/v1/agent/csirt/"
  method: "POST"
```

The CSIRT Agent specializes in incident investigation and timeline creation. It analyzes security incidents, extracts and enriches indicators of compromise (IOCs), and builds detailed chronological timelines of security incidents.
