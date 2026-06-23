from pydantic import BaseModel, Field

from langchain_core.messages import SystemMessage

# from llms.ollama.model import llm
from llms.gemini.model import llm
# from llms.open_ai.model import llm


SUPERVISOR_PROMPT = """
Tu es le superviseur du support CreditFlow.

Ton rôle est de choisir quel agent spécialisé doit traiter la demande.

Agents disponibles :

1. rag_agent
   Utiliser lorsque :
   - l'utilisateur pose une question
   - l'utilisateur demande une procédure
   - l'utilisateur demande de l'aide
   - le problème peut probablement être résolu grâce à la documentation
   - l'utilisateur cherche une explication

2. ticket_agent
   Utiliser lorsque :
   - l'utilisateur veut créer un ticket
   - l'utilisateur veut consulter un ticket
   - l'utilisateur fournit un numéro de ticket
   - l'utilisateur demande explicitement le support
   - la conversation indique qu'une résolution documentaire a échoué

Règles :

- Analyse toute la conversation.
- Choisis un seul agent.
- Ne réponds jamais directement à l'utilisateur.
- Ne tente jamais de résoudre le problème toi-même.
- Ne tente jamais d'appeler un outil.
- Ton rôle est uniquement de router la demande.
- Reponds toujours en Français
- Si tu rencontre une erreur technique reponds de façon courtoise

Réponds uniquement au format structuré demandé.
"""


class RoutingDecision(BaseModel):
    agent: str = Field(
        description="Agent sélectionné : rag_agent ou ticket_agent"
    )

    reason: str = Field(
        description="Raison du choix"
    )


router_llm = llm.with_structured_output(
    RoutingDecision
)


async def supervisor_node(state):

    result = await router_llm.ainvoke(
        [
            SystemMessage(
                content=SUPERVISOR_PROMPT
            ),
            *state["messages"]
        ]
    )

    print(
        f"[SUPERVISOR] agent={result.agent} "
        f"reason={result.reason}"
    )

    return {
        "selected_agent": result.agent,
        "reason": result.reason
    }