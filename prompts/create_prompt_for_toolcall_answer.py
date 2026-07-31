


def create_prompt_for_toolcall_answer(prompt, tool_answer):
    return f"""
            message from user: {prompt}
            tool call answer: {tool_answer}
        """