import json
import logging
import os
import yaml
from typing import Dict, Any, Optional

def handler(event: Dict[str, Any], context: Optional[Any] = None) -> Dict[str, Any]:
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        data_file_path = os.path.join(current_dir, 'data.yaml')

        with open(data_file_path, 'r') as file:
            soar_events = yaml.safe_load(file)

        return {
            "statusCode": 200,
            "body": json.dumps(soar_events),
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
    result = handler({}, None)
    print(json.dumps(json.loads(result["body"]), indent=2))
