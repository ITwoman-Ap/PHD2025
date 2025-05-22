import json
import logging
from typing import Dict, Any, Optional

def handler(event: Dict[str, Any], context: Optional[Any] = None) -> Dict[str, Any]:
    """
    Simulates security IP analysis and returns a predefined response.
    """
    try:
        if isinstance(event, dict):
            if 'queryStringParameters' in event and event['queryStringParameters']:
                if 'ip' in event['queryStringParameters']:
                    ip = event['queryStringParameters']['ip']

            elif 'body' in event:
                try:
                    body = event['body']
                    if isinstance(body, str):
                        body = json.loads(body)
                    if 'ip' in body:
                        ip = body['ip']
                except (json.JSONDecodeError, TypeError):
                    pass
        response = {
            "ip": ip,
            "fqdn": "host.domain.ru",
            "reputation": "suspicious",
            "country": "Unknown",
            "asn": "AS12345",
            "known_threats": ["malware distribution", "scanning"],
            "last_seen": "2025-05-10"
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
            "ip": "192.168.1.1"
        }
    }
    result = handler(test_event, None)
    print(json.dumps(json.loads(result["body"]), indent=2))
