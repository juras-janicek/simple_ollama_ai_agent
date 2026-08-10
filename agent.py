from ollama_client import OllamaClient
from tool_registry import TOOLS


class Agent:
    def __init__(self):
        self.client = OllamaClient()
        self.tools = TOOLS

    def run_tool(self, tool_for_use, expression):
        try:
            if tool_for_use not in self.tools:
                raise ValueError(f"Unknown tool: {tool_for_use}")

            if not isinstance(expression, str):
                raise TypeError("Tool argument 'expression' must be a string.")

            tool = self.tools[tool_for_use]["function"]
            return tool(expression)

        except Exception as e:
            raise RuntimeError(f"Chyba při spuštění nástroje '{tool_for_use}': {e}") from e


