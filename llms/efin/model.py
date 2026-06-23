
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
        model="gemini-3-flash-preview",
        google_api_key="",
        temperature=0.2
    )

# llm = ChatOpenAI(
#         api_key="",
#         base_url="",
#         model="qwen3.5-35b-a3b"
#     )
