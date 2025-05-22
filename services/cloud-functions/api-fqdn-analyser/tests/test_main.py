import json
import pytest
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import handler

def test_handler_with_query_params():
    test_domain = "test.com"
    event = {
        "queryStringParameters": {
            "domain": test_domain
        }
    }

    result = handler(event, None)

    assert result["statusCode"] == 200
    body = json.loads(result["body"])
    assert body["domain"] == test_domain
    assert body["reputation"] == "malicious"
    assert body["registrar"] == "Example Registrar"
    assert body["creation_date"] == "2024-01-15"
    assert body["known_threats"] == ["phishing", "malware"]
    assert body["related_ips"] == ["192.168.1.1"]

def test_handler_with_no_domain():
    event = {}

    result = handler(event, None)

    assert result["statusCode"] == 500
