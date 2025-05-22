import json
import pytest
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import handler

def test_handler_with_query_params():
    test_ip = "192.168.1.1"
    event = {
        "queryStringParameters": {
            "ip": test_ip
        }
    }

    result = handler(event, None)

    assert result["statusCode"] == 200
    body = json.loads(result["body"])
    assert body["ip"] == test_ip
    assert body["fqdn"] == "host.domain.ru"
    assert body["reputation"] == "suspicious"
    assert body["country"] == "Unknown"
    assert body["asn"] == "AS12345"
    assert body["known_threats"] == ["malware distribution", "scanning"]
    assert body["last_seen"] == "2025-05-10"

def test_handler_with_body():
    test_ip = "10.0.0.1"
    event = {
        "body": json.dumps({
            "ip": test_ip
        })
    }

    result = handler(event, None)

    assert result["statusCode"] == 200
    body = json.loads(result["body"])
    assert body["ip"] == test_ip

def test_handler_with_no_ip():
    event = {}

    result = handler(event, None)

    assert result["statusCode"] == 500
