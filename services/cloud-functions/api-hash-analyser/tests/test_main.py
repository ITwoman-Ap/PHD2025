import json
import pytest
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import handler

def test_handler_with_query_params():
    test_hash = "a94a8fe5ccb19ba61c4c0873d391e987982fbbd3"
    event = {
        "queryStringParameters": {
            "hash": test_hash
        }
    }

    result = handler(event, None)

    assert result["statusCode"] == 200
    body = json.loads(result["body"])
    assert body["hash"] == test_hash
    assert body["type"] == "SHA-256"
    assert body["verdict"] == "malicious"
    assert body["confidence"] == "high"
    assert body["first_seen"] == "2024-03-20"
    assert body["last_seen"] == "2025-05-11"
    assert body["malware_family"] == "Ransomware"
    assert body["detection_rate"] == "38/64"

def test_handler_with_no_hash():
    event = {}

    result = handler(event, None)

    assert result["statusCode"] == 500
