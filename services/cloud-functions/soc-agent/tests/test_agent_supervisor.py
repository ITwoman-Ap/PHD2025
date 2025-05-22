import json
import pytest
from unittest.mock import patch, MagicMock

from agent_supervisor import create_agent_supervisor, handler


@patch('agent_supervisor.create_agent_supervisor')
def test_handler_message_success(mock_create_agent):
    mock_agent = MagicMock()
    mock_agent.invoke.return_value = {
        "messages": [MagicMock(content="Test supervisor response")]
    }
    mock_create_agent.return_value = mock_agent

    event = {
        'body': json.dumps({
            "message": "Please analyze the IP 192.168.1.1"
        })
    }

    result = handler(event, None)

    assert result["statusCode"] == 200
    response_body = json.loads(result["body"])
    assert response_body["message"] == "Test supervisor response"


@patch('agent_supervisor.create_agent_supervisor')
def test_handler_message_exception(mock_create_agent):
    mock_create_agent.side_effect = Exception("Test error")

    event = {
        'body': json.dumps({
            "message": "Please analyze the IP 192.168.1.1"
        })
    }

    result = handler(event, None)

    assert result["statusCode"] == 500
    response_body = json.loads(result["body"])
    assert response_body["error"] == "Test error"


@patch('agent_supervisor.create_agent_supervisor')
def test_handler_empty_body(mock_create_agent):
    mock_agent = MagicMock()
    mock_agent.invoke.return_value = {
        "messages": [MagicMock(content="Test response for empty body")]
    }
    mock_create_agent.return_value = mock_agent

    event = {'body': None}

    result = handler(event, None)

    assert result["statusCode"] == 200
    response_body = json.loads(result["body"])
    assert "message" in response_body
