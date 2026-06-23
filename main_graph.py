import asyncio
import time

from langchain_core.messages import HumanMessage

from graph.workflow import graph
from utils import extract_text


async def main():

    config = {
        "configurable": {
            "thread_id": "user_1"
        }
    }

    print("🚀 CreditFlow Support AI")
    print("Tapez 'exit' pour quitter.\n")

    while True:

        question = input("Toi: ")

        if question.lower() in [
            "exit",
            "quit",
            "q"
        ]:
            print("👋 Fermeture du programme...")
            break

        response = await graph.ainvoke(
            {
                "messages": [
                    HumanMessage(
                        content=question
                    )
                ]
            },
            config=config
        )

        last_message = response["messages"][-1]

        # message = str(
        #     last_message.content
        # )
        message = extract_text(last_message)

        print("🤖 Bot: ", end="", flush=True)

        for caractere in message:
            print(
                caractere,
                end="",
                flush=True
            )
            time.sleep(0.02)

        print("\n")


if __name__ == "__main__":
    asyncio.run(main())