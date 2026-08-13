from tools.calculator import calculator


TOOLS = {
    "calculator": {
        "function": calculator,
        "description": "Bezpečně vyhodnotí matematický výraz.",
    },
}


OPENAI_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Bezpečně vyhodnotí matematický výraz, například 2+2*4.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "Matematický výraz k výpočtu.",
                    }
                },
                "required": ["expression"],
                "additionalProperties": False,
            },
        },
    }
]
