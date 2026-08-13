import asyncio
import sys

from agent import Agent


async def main(prompt: str):
    try:
        agent = Agent()
        answer = await agent.run(prompt)
        print(answer)
    except Exception as exc:
        print("Došlo k chybě:", exc)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        prompt = " ".join(sys.argv[1:])
    else:
        prompt = input("Enter a question: ").strip()

    if not prompt:
        prompt = "Spočítej 2 + 2."

    asyncio.run(main(prompt))
