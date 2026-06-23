from typing import Optional, Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages


class AgentState(TypedDict):

    messages: Annotated[list, add_messages]
    
    user: dict

    selected_agent: Optional[str]

    reason: Optional[str]