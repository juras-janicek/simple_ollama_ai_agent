import httpx
import json


class OllamaClient:
    def __init__(self):
        self.url = "http://localhost:11434/api/chat"
        self.timeout = 120.0
        self.model = "qwen3:latest"

    async def ask(self, prompt: str, schema: dict | None = None):
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.post(
                    self.url,
                    json={
                        "model": self.model,
                        "messages": [{"role": "user", "content": prompt}],
                        "format": schema,
                        "stream": False,
                    },
                )
            response.raise_for_status()

            data = response.json()
            content = data["message"]["content"]
            return json.loads(content)

        except httpx.HTTPError as e:
            raise RuntimeError(f"HTTP chyba při volání Ollama API: {e}") from e
        except (json.JSONDecodeError, KeyError, TypeError) as e:
            raise RuntimeError(f"Chyba při zpracování odpovědi od Ollama: {e}") from e
        except Exception as e:
            raise RuntimeError(f"Neočekávaná chyba Ollama klienta: {e}") from e
