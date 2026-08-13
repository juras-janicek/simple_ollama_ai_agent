CONTINUE_ANSWER_SCHEMA = {
    "type": "object",
    "properties": {
        "response": {
            "type": "string",
            "description": "One part of a responce need to do the others."
        }
    },
    "required": ["response"],
    "additionalProperties": False
}
