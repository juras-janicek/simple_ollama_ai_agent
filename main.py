import asyncio
from ollama_client import OllamaClient
from prompts.schemas.tool_call import TOOL_CALL_SCHEMA
from prompts.schemas.answer import ANSWER_SCHEMA
from prompts.create_prompt_for_toolcall import create_prompt_for_toolcall
from prompts.create_prompt_for_toolcall_answer import create_prompt_for_toolcall_answer
from agent import Agent


async def main(prompt: str):
    try:
        client = OllamaClient()
        toolcall_prompt = create_prompt_for_toolcall(prompt)
        answer = await client.ask(toolcall_prompt, TOOL_CALL_SCHEMA)

        if answer["action"] == "respond":
            print(answer["response"])

        elif answer["action"] == "tool_call":
            agent = Agent()

            toolCall_answer = agent.run_tool(
                answer["tool_call"]["name"],
                answer["tool_call"]["arguments"]["expression"],
            )
            answer_prompt = create_prompt_for_toolcall_answer(prompt, toolCall_answer)

            answer = await client.ask(answer_prompt, ANSWER_SCHEMA)
            print(answer["response"])
        else:
            print("Neznámá akce v odpovědi:", answer.get("action"))

    except Exception as e:
        print("Došlo k chybě:", e)


if __name__ == "__main__":
    prompt = input("Enter a question: ")
    asyncio.run(main(prompt))