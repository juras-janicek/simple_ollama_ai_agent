import json
from typing import Any

from ollama_client import OllamaClient
from tool_registry import OPENAI_TOOLS, TOOLS

from prompts.prompt.system_prompt import SYSTEM_PROMPT


class Agent:
    def __init__(self, max_turns: int = 5) -> None:
        self.client = OllamaClient()
        self.tools = TOOLS
        self.max_turns = max_turns

    @staticmethod
    def _extract_message_parts(message: Any) -> tuple[str | None, list[Any]]:
        if isinstance(message, dict):
            content = message.get("content")
            tool_calls = message.get("tool_calls") or []
            return content, tool_calls

        content = getattr(message, "content", None)
        tool_calls = getattr(message, "tool_calls", None) or []
        return content, tool_calls

    async def run(self, user_prompt: str) -> str:
        """Spouští model a nástroje opakovaně, dokud model nedá konečnou odpověď."""
        messages: list[dict[str, Any]] = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt.strip()},
        ]

        for _ in range(self.max_turns):
            message = await self.client.ask(messages, OPENAI_TOOLS)
            content, tool_calls = self._extract_message_parts(message)

            if tool_calls:
                for tool_call in tool_calls:
                    result = self.run_tool(tool_call.function.name, tool_call.function.arguments)
                    messages.append(
                        {
                            "role": "tool",
                            "tool_call_id": tool_call.id,
                            "content": json.dumps({"result": result}, ensure_ascii=False),
                        }
                    )

                assistant_reply = {
                    "role": "assistant",
                    "content": content or "",
                    "tool_calls": tool_calls,
                }
                messages.append(assistant_reply)
                continue

            if content:
                return content.strip()

            raise RuntimeError(
                "Model nevrátil textovou odpověď ani volání nástroje. "
                "Zkontroluj, že běží Ollama server a model qwen3:latest."
            )

        raise RuntimeError(
            f"Agent nedokončil úkol ani po {self.max_turns} krocích."
        )

    def run_tool(self, tool_name: str, arguments_json: str | dict) -> Any:
        try:
            if tool_name not in self.tools:
                raise ValueError(f"Neznámý nástroj: {tool_name}")

            if isinstance(arguments_json, str):
                arguments = json.loads(arguments_json)
            elif isinstance(arguments_json, dict):
                arguments = arguments_json
            else:
                raise TypeError("Argumenty nástroje musí být JSON string nebo dict.")

            expression = arguments.get("expression")
            if not isinstance(expression, str):
                raise TypeError("Argument 'expression' musí být text.")

            return self.tools[tool_name]["function"](expression)
        except Exception as error:
            raise RuntimeError(
                f"Chyba při spuštění nástroje '{tool_name}': {error}"
            ) from error
