
from langchain_google_genai import ChatGoogleGenerativeAI

# Initialiser le modèle Gemini 2.5 Flash
llm = ChatGoogleGenerativeAI(
    # model="gemini-2.5-flash",  # Version mise à jour
    model="gemini-3.5-flash",
    # model="gemini-2.5-flash-lite",
    api_key="",
    temperature=0.2,
    max_tokens=None,
    timeout=None,
    max_retries=2,
)