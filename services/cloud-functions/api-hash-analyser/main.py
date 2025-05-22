import json
import logging
from typing import Dict, Any, Optional

def handler(event: Dict[str, Any], context: Optional[Any] = None) -> Dict[str, Any]:
    """
    Simulates security hash analysis and returns a predefined response.
    """
    try:
        if isinstance(event, dict):
            if 'queryStringParameters' in event and event['queryStringParameters']:
                if 'hash' in event['queryStringParameters']:
                    hash_value = event['queryStringParameters']['hash']

            elif 'body' in event:
                try:
                    body = event['body']
                    if isinstance(body, str):
                        body = json.loads(body)
                    if 'hash' in body:
                        hash_value = body['hash']
                except (json.JSONDecodeError, TypeError):
                    pass
        response = {
            "hash": hash_value,
            "type": "SHA-256",
            "verdict": "malicious",
            "confidence": "high",
            "first_seen": "2024-03-20",
            "last_seen": "2025-05-11",
            "malware_family": "Ransomware",
            "detection_rate": "38/64"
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
            "hash": "a94a8fe5ccb19ba61c4c0873d391e987982fbbd3"
        }
    }
    result = handler(test_event, None)
    print(json.dumps(json.loads(result["body"]), indent=2))
