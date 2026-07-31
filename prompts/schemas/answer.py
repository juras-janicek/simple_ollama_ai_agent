ANSWER_SCHEMA = {
    "type": "object",
    "properties": {
        "response": {
            "type": "string",
            "description": "Final response shown to the user."
        }
    },
    "required": ["response"],
    "additionalProperties": False
}