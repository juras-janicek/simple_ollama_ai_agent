
import asyncio
from ollama_client import OllamaClient
from prompts.schemas.tool_call import TOOL_CALL_SCHEMA


async def main(prompt: str):
    client = OllamaClient()
    
    answer = await client.ask(prompt, TOOL_CALL_SCHEMA)
    print(answer)



if __name__ == "__main__":
    prompt = input("Enter a question: ")
    asyncio.run(main(prompt))