
from tools.calculator import calculator

TOOLS = {
    "calculator": {
        "function": calculator,
        "description": "Evaluates mathematical expressions.",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "The mathematical expression to evaluate."
                }
            },
            "required": ["expression"]
        }
    },
}
    

    
