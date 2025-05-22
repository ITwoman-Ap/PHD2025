import json
import pytest
from unittest.mock import patch, MagicMock

from agent_soar import create_agent_soar, handler


@patch('agent_soar.create_agent_soar')
def test_handler_success(mock_create_agent):
    mock_agent = MagicMock()
    mock_agent.invoke.return_value = {
        "messages": [MagicMock(content="Test recommendation")]
    }
    mock_create_agent.return_value = mock_agent

    test_event = {
        "alert_type": "Suspicious Cloud Activity",
        "source": "AWS GuardDuty",
        "severity": "Medium",
        "timestamp": "2025-05-18T03:27:18Z",
        "affected_user": "finance-data-bot"
    }

    event = {
        'body': json.dumps({
            "message": f'Please give me recommendations for the event:\n{json.dumps(test_event, indent=2)}'
        })
    }

    result = handler(event, None)

    assert result["statusCode"] == 200
    response_body = json.loads(result["body"])
    assert response_body["recommendation"] == "Test recommendation"


@patch('agent_soar.create_agent_soar')
def test_handler_exception(mock_create_agent):
    mock_create_agent.side_effect = Exception("Test error")

    event = {
        'body': json.dumps({
            "message": "Please give me recommendations for the event"
        })
    }

    result = handler(event, None)

    assert result["statusCode"] == 500
    response_body = json.loads(result["body"])
    assert response_body["error"] == "Test error"


@patch('agent_soar.create_agent_soar')
def test_handler_empty_body(mock_create_agent):
    mock_agent = MagicMock()
    mock_agent.invoke.return_value = {
        "messages": [MagicMock(content="Test recommendation for empty body")]
    }
    mock_create_agent.return_value = mock_agent

    event = {'body': None}

    result = handler(event, None)

    assert result["statusCode"] == 200
    response_body = json.loads(result["body"])
    assert "recommendation" in response_body
