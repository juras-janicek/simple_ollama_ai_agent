
from ollama_client import OllamaClient
from tool_registry import TOOLS

class Agent:
    def __init__(self):
        self.client = OllamaClient()
        self.tools = TOOLS

    def run_tool(self, tool_for_use, expression):
        tool = self.tools[tool_for_use]["function"]
        answer = tool(expression)
        return answer

    