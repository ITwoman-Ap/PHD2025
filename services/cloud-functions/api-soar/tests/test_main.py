import json
import pytest
import sys
import os
import yaml

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import handler

def test_handler_returns_soar_events():
    result = handler({}, None)

    assert result["statusCode"] == 200
    body = json.loads(result["body"])
    assert isinstance(body, list)
    assert len(body) > 0

    # Check structure of first event
    first_event = body[0]
    assert "alert_type" in first_event
    assert "source" in first_event
    assert "severity" in first_event
    assert "timestamp" in first_event
    assert "affected_user" in first_event
    assert "region" in first_event
    assert "activity" in first_event
    assert "anomaly" in first_event
    assert "description" in first_event
    assert "recommendation" in first_event

    # Check activity structure
    activity = first_event["activity"]
    assert "api_calls" in activity
    assert "ip_address" in activity
    assert "location" in activity
    assert "user_agent" in activity

    # Check anomaly structure
    anomaly = first_event["anomaly"]
    assert "geo_deviation" in anomaly
    assert "outside_business_hours" in anomaly
    assert "first_time_country" in anomaly

def test_handler_matches_yaml_data():
    # Get the expected data from the YAML file
    current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_file_path = os.path.join(current_dir, 'data.yaml')

    with open(data_file_path, 'r') as file:
        expected_data = yaml.safe_load(file)

    # Get the actual data from the handler
    result = handler({}, None)
    actual_data = json.loads(result["body"])

    # Compare the data
    assert actual_data == expected_data
