import pytest
from unittest.mock import patch, MagicMock

from agent_supervisor import create_agent_supervisor
from agent_csirt import create_agent_csirt


@patch('agent_supervisor.create_agent_csirt')
@patch('agent_supervisor.create_agent_soar')
@patch('agent_supervisor.create_agent_enrich')
@patch('agent_supervisor.create_react_agent')
def test_supervisor_graph_includes_csirt(mock_react_agent, mock_enrich, mock_soar, mock_csirt):
    mock_react_agent.return_value = MagicMock()
    mock_enrich.return_value = MagicMock()
    mock_soar.return_value = MagicMock()
    mock_csirt.return_value = MagicMock()

    graph = create_agent_supervisor()

    mock_csirt.assert_called_once()
    mock_enrich.assert_called_once()
    mock_soar.assert_called_once()
    assert mock_react_agent.call_count >= 1
