import json
from typing import Dict, List, Any, Callable, Optional

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

from langgraph.prebuilt import create_react_agent

from llm import small_model as llm_model
from tools import analyze_ip, analyze_fqdn, analyze_hash
from prompts import ENRICH_AGENT_SYSTEM_PROMPT


def create_agent_enrich() -> Callable:
    tools = [
        analyze_ip,
        analyze_fqdn,
        analyze_hash
    ]

    return create_react_agent(
        model=llm_model,
        tools=tools,
        prompt=ENRICH_AGENT_SYSTEM_PROMPT,
    )


def handler(event: Dict[str, Any], context: Optional[Any] = None) -> Dict[str, Any]:
    try:
        payload = json.loads(event.get('body') or '{}')
        message = payload.get('message', 'No message provided')

        agent = create_agent_enrich()

        result = agent.invoke({"messages": [HumanMessage(content=message)]})

        final_message = result["messages"][-1].content if result["messages"] else "No response generated"

        response = {
            "message": final_message,
        }

        return {
            "statusCode": 200,
            "body": json.dumps(response),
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

    print(f"{'=' * 20}DIRECT TEST{'=' * 20}")

    agent = create_agent_enrich()
    for chunk in agent.stream(
        {"messages": [{"role": "user", "content": "Проверь адрес 192.168.1.1"}]}
    ):
        pretty_print_messages(chunk)

    print(f"{'=' * 20}HANDLER TEST{'=' * 20}")

    event = {
        'body': '{"message": "Please analyze the IP 192.168.1.1"}'
    }
    result = handler(event, None)
    print(json.dumps(json.loads(result["body"]), indent=2))
