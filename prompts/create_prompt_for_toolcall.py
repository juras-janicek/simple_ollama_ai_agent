from tool_registry import TOOLS


def create_prompt_for_toolcall(user_prompt: str) -> str:
    tool_descriptions = []

    for name, tool in TOOLS.items():
        tool_descriptions.append(
            f"""
                Tool: {name}
                Description:
                {tool["description"]}
                Parameters:
                {tool["parameters"]}
            """
        )

    tools = "\n".join(tool_descriptions)

    return f"""
            You are an AI Agent.
            Available tools:
            {tools}
            User message:
            {user_prompt}
        """