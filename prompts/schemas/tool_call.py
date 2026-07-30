
TOOL_CALL_SCHEMA = {
    "type": "object",
    "properties": {
        "action": {
            "type": "string"
        },
        "tool": {
            "type": "object"
        }
    },
    "required": ["action"]
}
