import json
import base64
from typing import Annotated, Set, Dict, Any, Optional, Callable, Union
from hashlib import sha256

from langgraph.prebuilt import create_react_agent, InjectedState
from langgraph.prebuilt.chat_agent_executor import AgentState
from langgraph.graph import StateGraph, END, START
from langchain_core.tools import tool
from langgraph.types import Command, Send
from langchain_core.messages import HumanMessage

from agent_enrich import create_agent_enrich
from agent_soar import create_agent_soar
from agent_csirt import create_agent_csirt

from llm import big_model
from prompts import SUPERVISOR_SYSTEM_PROMPT


class SupervisorState(AgentState):
    seen_tasks: Set[str]


def create_task_description_handoff_tool(
    *, agent_name: str, description: Optional[str] = None
) -> Callable:
    name = f"transfer_to_{agent_name}"
    description = description or f"Ask {agent_name} for help."

    @tool(name, description=description)
    def handoff_tool(
        task_description: Annotated[
            str,
            "Description of what the next agent should do, including all of the relevant context.",
        ],
        state: Annotated[AgentState, InjectedState],
    ) -> Command:

        # control seen tasks
        task_fingerprint = sha256(f"{agent_name}:{task_description}".encode()).hexdigest()
        seen = state.get("seen_tasks", set())
        if task_fingerprint in seen:
            return Command(goto=[], graph=Command.PARENT)

        seen.add(task_fingerprint)

        task_description_message = {"role": "user", "content": task_description}
        agent_input = {**state, "messages": [task_description_message]}
        return Command(
            goto=[Send(agent_name, agent_input)],
            graph=Command.PARENT,
        )

    return handoff_tool

def create_agent_supervisor() -> Callable:

    assign_to_enrich_agent_with_description = create_task_description_handoff_tool(
        agent_name="enrich_agent",
        description="Assign task to an enrichment agent.",
    )

    assign_to_soar_agent_with_description = create_task_description_handoff_tool(
        agent_name="soar_agent",
        description="Assign task to a SOAR agent.",
    )

    assign_to_csirt_agent_with_description = create_task_description_handoff_tool(
        agent_name="csirt_agent",
        description="Assign task to a CSIRT agent for incident investigation and timeline creation.",
    )

    supervisor_agent_with_description = create_react_agent(
        model=big_model,
        tools=[
            assign_to_enrich_agent_with_description,
            assign_to_soar_agent_with_description,
            assign_to_csirt_agent_with_description,
        ],
        prompt=SUPERVISOR_SYSTEM_PROMPT,
        name="supervisor",
    )

    enrich_agent = create_agent_enrich()
    soar_agent = create_agent_soar()
    csirt_agent = create_agent_csirt()

    return (
        StateGraph(AgentState)
        .add_node("supervisor", supervisor_agent_with_description, destinations=("enrich_agent", "soar_agent", "csirt_agent"))
        .add_node("enrich_agent", enrich_agent)
        .add_node("soar_agent", soar_agent)
        .add_node("csirt_agent", csirt_agent)
        .add_edge(START, "supervisor")
        .add_edge("enrich_agent", "supervisor")
        .add_edge("soar_agent", "supervisor")
        .add_edge("csirt_agent", "supervisor")
        .compile()
    )

def handler(event: Dict[str, Any], context: Optional[Any] = None) -> Dict[str, Any]:
    try:
        agent = create_agent_supervisor()
        payload = json.loads(event.get('body') or '{}')
        message = payload.get('message', 'No message provided')
        result = agent.invoke({"messages": [{"role": "user", "content": message}]})
        final_message = result["messages"][-1].content if result.get("messages") else "No response generated"

        response = {
            "message": final_message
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

    print(f"{'=' * 20}DIRECT AGENT TEST{'=' * 20}")
    agent = create_agent_supervisor()

    for chunk in agent.stream(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "Please analyze the IP 192.168.1.1",
                }
            ]
        },
        subgraphs=True,
    ):
        pretty_print_messages(chunk, last_message=True)

    print(f"{'=' * 20}HANDLER AGENT TEST{'=' * 20}")
    test_cases = [
        "Please analyze the IP 192.168.1.1",
        "Please give me recommendations for a suspicious login from China at 3 AM",
        "С адреса 192.168.1.1 была выполнена атака. Проведи расследование и создай таймлайн атаки."
    ]

    for test_message in test_cases:
        print(f"\nTesting with message: {test_message}")
        event = {
            'body': json.dumps({"message": test_message})
        }
        result = handler(event, None)
        print(f"Status code: {result['statusCode']}")
        if result['statusCode'] == 200:
            print(json.dumps(json.loads(result["body"]), indent=2))
        else:
            print(f"Error: {result['body']}")
