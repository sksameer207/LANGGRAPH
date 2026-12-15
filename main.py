from dotenv import load_dotenv
from langgraph.graph import END, START, MessagesState, StateGraph

from langchain_core.messages import AIMessage
from node import run_react_agent, tool_node
load_dotenv()

AGENT_REASON = "run_agent"
ACT = "act"


def should_continue(state: MessagesState) -> str:
    messages = state["messages"]
    if messages and isinstance(messages[-1], AIMessage) and messages[-1].tool_calls:
        return ACT
    return END


flow = StateGraph(MessagesState)
flow.add_node(AGENT_REASON, run_react_agent)
flow.add_node(ACT, tool_node)
flow.add_edge(START, AGENT_REASON)

flow.add_conditional_edges(
    AGENT_REASON,
    should_continue,
    {
        END: END,
        ACT: ACT,
    },
)
flow.add_edge(ACT, AGENT_REASON)
app = flow.compile()
app.get_graph().draw_mermaid_png(output_file_path="flow.png")

