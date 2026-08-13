import os

from openai import AsyncOpenAI, APIError, APIConnectionError


def _sanitize_proxy_env() -> None:
    for name in (
        "HTTP_PROXY",
        "HTTPS_PROXY",
        "ALL_PROXY",
        "http_proxy",
        "https_proxy",
        "all_proxy",
    ):
        value = os.getenv(name)
        if value and value.lower().startswith("socks"):
            os.environ.pop(name, None)


class OllamaClient:
    def __init__(self):
        _sanitize_proxy_env()
        self.model = os.getenv("OLLAMA_MODEL", "qwen3:latest")
        self.base_url = os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11435/v1")
        self.api_key = os.getenv("OLLAMA_API_KEY", "ollama")
        self.timeout = 120.0
        self.client = AsyncOpenAI(base_url=self.base_url, api_key=self.api_key)

    async def ask(self, messages: list[dict], tools: list[dict] | None = None):
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=tools,
                temperature=0,
                stream=False,
            )
            return response.choices[0].message
        except (APIConnectionError, APIError) as exc:
            raise RuntimeError(f"Ollama API se nepodařilo kontaktovat: {exc}") from exc
        except Exception as exc:
            raise RuntimeError(f"Neočekávaná chyba Ollama klienta: {exc}") from exc
