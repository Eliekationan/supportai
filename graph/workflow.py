# graph/workflow.py

from langgraph.graph import (
    StateGraph,
    START,
    END
)

from langgraph.checkpoint.memory import MemorySaver

from graph.state import AgentState

from agents.supervisor import supervisor_node
from agents.ticket_agent import ticket_agent_node
from agents.rag_agent import rag_agent_node

from graph.routes import route_after_supervisor


memory = MemorySaver()

builder = StateGraph(AgentState)

#
# Nodes
#

builder.add_node(
    "supervisor",
    supervisor_node
)

builder.add_node(
    "ticket_agent",
    ticket_agent_node
)

builder.add_node(
    "rag_agent",
    rag_agent_node
)

#
# Entry Point
#

builder.add_edge(
    START,
    "supervisor"
)

#
# Routing
#

builder.add_conditional_edges(
    "supervisor",
    route_after_supervisor,
    {
        "ticket_agent": "ticket_agent",
        "rag_agent": "rag_agent",
    }
)

#
# End
#

builder.add_edge(
    "ticket_agent",
    END
)

builder.add_edge(
    "rag_agent",
    END
)

graph = builder.compile(
    checkpointer=memory
)