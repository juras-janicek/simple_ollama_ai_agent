
TOOL_CALL_SCHEMA = {
    "type": "object",
    "properties": {
        "action": {
            "type": "string",
            "enum": ["respond", "tool_call"],
            "description": "Determines whether the agent should respond directly or call a tool."
        },
        "response": {
            "type": "string",
            "description": "The response to return to the user when action is 'respond'."
        },
        "tool_call": {
            "type": "object",
            "description": "The tool that should be executed.",
            "properties": {
                "name": {
                    "type": "string",
                    "enum": [
                        "calculator"
                    ],
                    "description": "The name of the tool to execute."
                },
                "arguments": {
                    "type": "object",
                    "properties": {
                        "expression": {
                            "type": "string",
                            "description": "Mathematical expression to evaluate."
                        }
                    },
                    "required": ["expression"],
                    "additionalProperties": False
                }
            },
            "required": ["name", "arguments"],
            "additionalProperties": False
        }
    },
    "required": ["action"],
    "additionalProperties": False
}
