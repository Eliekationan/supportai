from langchain.agents import create_agent

# from llms.ollama.model import llm
from llms.gemini.model import llm
# from llms.open_ai.model import llm
from mcp_client.client import get_tools

TOOLS = None

RAG_SYSTEM_PROMPT = """
Tu es l'expert fonctionnel de CreditFlow.

Ton rôle est d'aider les utilisateurs en utilisant la base documentaire officielle.

Règles :

- Utilise toujours la base documentaire avant de répondre.
- Ne jamais inventer une procédure.
- Ne jamais inventer une réponse.
- Si une solution est trouvée, explique-la clairement.
- Si aucune solution fiable n'est trouvée, indique-le explicitement.
- Réponds toujours en français.
- Sois clair, professionnel et concis.

Lorsque tu trouves une solution :

- explique les étapes à suivre ;
- précise les prérequis éventuels.

Lorsque tu ne trouves aucune solution :

- indique que la documentation ne contient pas de réponse fiable ;
- suggère qu'un ticket de support soit créé.
"""


async def get_rag_agent():

    global TOOLS

    if TOOLS is None:

        all_tools = await get_tools()

        #
        # Garder uniquement les outils RAG
        #
        TOOLS = [
            tool
            for tool in all_tools
            if tool.name in [
                "search_knowledge_base",
            ]
        ]

    return create_agent(
        model=llm,
        tools=TOOLS,
        system_prompt=RAG_SYSTEM_PROMPT,
    )


async def rag_agent_node(state):

    agent = await get_rag_agent()

    result = await agent.ainvoke(
        {
            "messages": state["messages"]
        }
    )

    #
    # Dernier message de l'agent
    #
    last_message = result["messages"][-1]

    #
    # Détection simple pour la suite du workflow
    # (on améliorera plus tard)
    #
    solved = True

    text = ""

    if hasattr(last_message, "content"):
        text = str(last_message.content).lower()

    if (
        "aucune solution" in text
        or "je n'ai pas trouvé" in text
        or "documentation ne contient pas" in text
    ):
        solved = False

    return {
        "messages": result["messages"],
        "rag_solved": solved,
    }