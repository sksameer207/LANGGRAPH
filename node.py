from dotenv import load_dotenv
from langgraph.prebuilt import ToolNode
from react import llm,tools
from langgraph.graph import MessagesState
SystemMessage=" you are an helpful ai assistant and can use tools to answer"


def run_react_agent(state:MessagesState)->MessagesState:

    "run the react agent node"
    systemMessage="" \
    "you  are "
    response=llm.invoke([{"role":"system","content":SystemMessage},*state["messages"]])
    return {"messages",response}
tool_node=ToolNode(tools)
