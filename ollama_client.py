
import httpx
import json


class OllamaClient:
    def __init__(self):
        self.url = "http://localhost:11434/api/chat"
        self.timeout = 120.0
        self.model = "qwen3:latest"

    async def ask(  self,
                    prompt: str,
                    schema: dict | None = None,
                ):
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.post(
                self.url,
                json={
                    "model": self.model,
                    "messages": [
                        {
                            "role": "user",
                            "content": prompt,
                        }
                    ],
                    "format": schema,
                    "stream": False,

                },
            )
        response.raise_for_status()

        data = response.json()
        return json.loads(data["message"]["content"])

