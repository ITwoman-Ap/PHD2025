import json
import logging
from typing import Dict, Any, Optional

def handler(event: Dict[str, Any], context: Optional[Any] = None) -> Dict[str, Any]:
    """
    Simulates security FQDN analysis and returns a predefined response.
    """
    try:
        if isinstance(event, dict):
            if 'queryStringParameters' in event and event['queryStringParameters']:
                if 'domain' in event['queryStringParameters']:
                    domain = event['queryStringParameters']['domain']

            elif 'body' in event:
                try:
                    body = event['body']
                    if isinstance(body, str):
                        body = json.loads(body)
                    if 'domain' in body:
                        domain = body['domain']
                except (json.JSONDecodeError, TypeError):
                    pass
        response = {
            "domain": domain,
            "reputation": "malicious",
            "registrar": "Example Registrar",
            "creation_date": "2024-01-15",
            "known_threats": ["phishing", "malware"],
            "related_ips": ["192.168.1.1"]
        }

        return {
            "statusCode": 200,
            "body": json.dumps(response),
            "headers": {
                "Content-Type": "application/json"
            }
        }

    except Exception as e:
        logging.exception("Error processing request")
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)}),
            "headers": {
                "Content-Type": "application/json"
            }
        }

if __name__ == "__main__":
    test_event = {
        "queryStringParameters": {
            "domain": "test.com"
        }
    }
    result = handler(test_event, None)
    print(json.dumps(json.loads(result["body"]), indent=2))
