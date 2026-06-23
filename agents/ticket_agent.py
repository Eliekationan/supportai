# # agents/ticket_agent.py

# # from llms.ollama.model import llm
# from llms.gemini.model import llm
# # from llms.open_ai.model import llm
# from langchain.agents import create_agent

# from mcp_client.client import get_tools

# TOOLS = None

# SYSTEM_PROMPT = """
# Tu es l'assistant support officiel de CreditFlow.

# Tu es spécialisé dans la gestion des tickets.

# Règles :

# - Réponds toujours en français.
# - Sois professionnel.
# - Ne jamais inventer d'informations.
# - Demande les informations manquantes.
# - Ne jamais appeler create_ticket si des informations obligatoires sont absentes.
# - Utilise get_categories si la catégorie n'est pas connue.
# - Utilise get_ticket pour consulter un ticket existant.
# """

# async def get_ticket_agent():

#     global TOOLS

#     if TOOLS is None:

#         all_tools = await get_tools()
#         # print("TOOLS TICKET", all_tools)
#         TOOLS = [
#             tool
#             for tool in all_tools
#             if tool.name in [
#                 "create_ticket",
#                 "get_ticket",
#                 "get_categories",
#             ]
#         ]

#     return create_agent(
#         model=llm,
#         tools=TOOLS,
#         system_prompt=SYSTEM_PROMPT,
#     )

# async def ticket_agent_node(state):

#     agent = await get_ticket_agent()

#     result = await agent.ainvoke(
#         {
#             "messages": state["messages"]
#         }
#     )

#     return {
#         "messages": result["messages"]
#     }

from llms.gemini.model import llm
from langchain.agents import create_agent
from langchain_core.tools import tool

from mcp_client.client import get_tools

SYSTEM_PROMPT = """
Tu es l'assistant support officiel de CreditFlow.

Tu es spécialisé dans la gestion des tickets.

Règles :

- Réponds toujours en français.
- Sois professionnel.
- Ne jamais inventer d'informations.
- Demande les informations manquantes.
- Ne jamais appeler create_ticket si des informations obligatoires sont absentes.
- Utilise get_categories si la catégorie n'est pas connue.
- Utilise get_ticket pour consulter un ticket existant.
"""


async def get_ticket_agent(user: dict):

    all_tools = await get_tools()

    print("TOOLS DISPONIBLES")
    for t in all_tools:
        print(t.name)
    mcp_create_ticket = next((
        tool for tool in all_tools
        if tool.name == "create_ticket"), None
    )

    mcp_get_ticket = next((
        tool for tool in all_tools
        if tool.name == "get_ticket"), None
    )

    mcp_get_categories = next((
        tool for tool in all_tools
        if tool.name == "get_categories"), None
    )

    @tool
    async def create_ticket(
        description: str,
        # category_ticket_id: int = 25
    ):
        """
        Crée un ticket support.
        """

        payload = {
            "description": description,
            # "category_ticket_id": category_ticket_id,
            "user_id": user.get("id"),
            "user_name": user.get("name"),
            "user_email": user.get("email"),
            "user_profile": user.get('role')[0].get("role_sigle"),
            "entity_name": user.get("filiale")
        }

        return await mcp_create_ticket.ainvoke(payload)

    tools = [
        create_ticket
        # mcp_get_ticket,
        # mcp_get_categories,
    ]

    return create_agent(
        model=llm,
        tools=tools,
        system_prompt=SYSTEM_PROMPT,
    )


async def ticket_agent_node(state):

    user = state.get("user")

    if not user:
        return {
            "messages": state["messages"]
        }

    agent = await get_ticket_agent(user)

    result = await agent.ainvoke(
        {
            "messages": state["messages"]
        }
    )

    return {
        "messages": result["messages"]
    }