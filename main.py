# import asyncio
# from agents.support import create_agent_ai
# from langchain_core.messages import AIMessage

# async def main():
    
#     agent = await create_agent_ai()
#     config = {
#         "configurable": {
#             "thread_id": "great-gatsby-lc",
#             "debug": True,
#         }, 
#         "recursion_limit": 10
#     }

#     while True:
#         question = input("Toi: ")
        
#         if question.lower() in ["exit", "quit", "q"]:
#             print("👋 Fermeture du programme...")
#             break
        
#         response = await agent.ainvoke({"messages": [{"role": "user", "content": f"{question}"}]}, config=config)
        
#         message = response["messages"][-1].content_blocks[0]['text']
        
#         print("🤖 Bot: ", end="", flush=True)

#         for caractere in message:
#             print(caractere, end="", flush=True)
#             time.sleep(0.02)

#         print("\n")

        
# if __name__ == "__main__":
#     asyncio.run(main())


# main.py

import asyncio
import time
from langchain_core.messages import HumanMessage
from graph.workflow import graph



async def main():
    
    config = {
        "configurable": {
            "thread_id": "user_1"
        }
    }
    while True:
        question = input("Toi: ")
        if question.lower() in ["exit", "quit", "q"]:
            print("👋 Fermeture du programme...")
            break
        
        response = await graph.ainvoke(
            {
                "messages": [
                    HumanMessage(
                        content=f"{question}"
                    )
                ],
                
            },
            config=config
        )
        message = response["messages"][-1].content
        print("🤖 Bot: ", end="", flush=True)
        for caractere in message:
            print(caractere, end="", flush=True)
            time.sleep(0.02)

        print("\n")
        

asyncio.run(main())