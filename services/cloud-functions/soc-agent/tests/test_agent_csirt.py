import json
import pytest
from unittest.mock import patch, MagicMock

from agent_csirt import create_agent_csirt, handler


@patch('agent_csirt.create_agent_csirt')
def test_handler_success(mock_create_agent):
    mock_agent = MagicMock()
    mock_agent.invoke.return_value = {
        "messages": [
            {"role": "user", "content": "Test message"},
            {"role": "assistant", "content": "Test response"}
        ]
    }
    mock_create_agent.return_value = mock_agent

    event = {
        'body': json.dumps({"message": "Test message"})
    }
    result = handler(event, None)

    assert result["statusCode"] == 200
    response_body = json.loads(result["body"])
    assert response_body["message"] == "Test response"
    mock_agent.invoke.assert_called_once()


@patch('agent_csirt.create_agent_csirt')
def test_handler_exception(mock_create_agent):
    mock_create_agent.side_effect = Exception("Test error")

    event = {
        'body': json.dumps({"message": "Test message"})
    }
    result = handler(event, None)

    assert result["statusCode"] == 500
    response_body = json.loads(result["body"])
    assert response_body["error"] == "Test error"


@patch('agent_csirt.create_agent_csirt')
def test_handler_empty_body(mock_create_agent):
    mock_agent = MagicMock()
    mock_agent.invoke.return_value = {
        "messages": [
            {"role": "user", "content": "No message provided"},
            {"role": "assistant", "content": "Default response"}
        ]
    }
    mock_create_agent.return_value = mock_agent

    event = {
        'body': None
    }
    result = handler(event, None)

    assert result["statusCode"] == 200
    response_body = json.loads(result["body"])
    assert response_body["message"] == "Default response"


@patch('agent_csirt.create_agent_csirt')
def test_handler_no_messages(mock_create_agent):
    mock_agent = MagicMock()
    mock_agent.invoke.return_value = {
        "messages": []
    }
    mock_create_agent.return_value = mock_agent

    event = {
        'body': json.dumps({"message": "Test message"})
    }
    result = handler(event, None)

    assert result["statusCode"] == 200
    response_body = json.loads(result["body"])
    assert response_body["message"] == "No response generated"
