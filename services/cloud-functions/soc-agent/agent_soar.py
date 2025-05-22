import json
from typing import Dict, Any, Optional, Callable
from langchain_core.messages import HumanMessage, AIMessage
from langgraph.prebuilt.chat_agent_executor import AgentState
from langgraph.graph import StateGraph, END

from llm import big_model
from tools import get_soar_events
from prompts import SOAR_SYSTEM_PROMPT


def analyze_and_recommend(state: AgentState) -> Dict[str, Any]:
    history = state["messages"]
    task_message = history[-1].content
    soar_events = get_soar_events.invoke("")

    prompt = f"""
    I need to analyze a suspicious cloud activity and provide recommendations based on similar past incidents.

    Here are similar past incidents for reference:
    {soar_events}

    Based on these similar incidents, provide a detailed recommendation for handling this suspicious event in Russian.
    I need only recommendation, without events.

    Here is the current task:
    {task_message}
    """

    response = big_model.invoke([
        SOAR_SYSTEM_PROMPT,
        HumanMessage(content=prompt)
    ])

    return {
        "messages": history + [AIMessage(content=response.content)]
    }


def create_agent_soar() -> Callable:
    workflow = StateGraph(AgentState)

    workflow.add_node("analyze_and_recommend", analyze_and_recommend)

    workflow.set_entry_point("analyze_and_recommend")
    workflow.add_edge("analyze_and_recommend", END)

    return workflow.compile()


def handler(event: Dict[str, Any], context: Optional[Any] = None) -> Dict[str, Any]:
    try:
        agent = create_agent_soar()

        payload = json.loads(event.get('body') or '{}')
        message = payload.get('message', 'No message provided')

        initial_state = AgentState(messages=[{"role": "user", "content": message}])
        result = agent.invoke(initial_state)
        final_message = result["messages"][-1].content

        return {
            "statusCode": 200,
            "body": json.dumps({"recommendation": final_message}),
            "headers": {
                "Content-Type": "application/json"
            }
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)}),
            "headers": {
                "Content-Type": "application/json"
            }
        }


if __name__ == "__main__":
    from utils import pretty_print_messages

    agent = create_agent_soar()

    test_event = {
        "alert_type": "Suspicious Cloud Activity",
        "source": "AWS GuardDuty",
        "severity": "Medium",
        "timestamp": "2025-05-18T03:27:18Z",
        "affected_user": "finance-data-bot",
        "region": "us-east-1",
        "activity": {
            "api_calls": ["ListBuckets", "GetObject"],
            "ip_address": "91.210.45.90",
            "location": "Serbia",
            "user_agent": "aws-cli/2.12.0"
        },
        "anomaly": {
            "geo_deviation": True,
            "outside_business_hours": True,
            "first_time_country": True
        },
        "description": "Finance-related bot account accessed S3 objects from an unusual country and during off-hours.",
    }

    message = {
        "messages": [
            {"role": "user", "content": f"Please give me recommendations for the event:\n{test_event}"}
        ]
    }

    print(f"{'=' * 20}DIRECT TEST{'=' * 20}")
    for update in agent.stream(message):
        pretty_print_messages(update, last_message=True)

    print(f"{'=' * 20}HANDLER TEST{'=' * 20}")
    event = {
        'body': json.dumps({
            "message": f'Please give me recommendations for the event:\n{json.dumps(test_event, indent=2)}'
        })
    }

    result = handler(event, None)
    print(json.loads(result['body'])['recommendation'])
