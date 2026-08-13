# Simple Ollama AI Agent

Jednoduchý AI agent v Pythonu. Používá oficiální `OpenAI SDK` (knihovna pro
volání OpenAI-compatible API) připojené na lokální `Ollama` server a model
`qwen3:latest`. Agent spouští `tool calling` (model vybere funkci, kterou má
program spustit) v loopu, dokud nedostane finální odpověď.

## Co agent umí

Při výpočtu model zavolá nástroj `calculator`. Ten bezpečně vyhodnotí jen
matematický výraz — například `2+2*4` vrátí `10`; nespouští libovolný Python
kód.

## Instalace

Vytvoř a aktivuj virtuální prostředí. Cesta `.venv` je relativní cesta (platí
od adresáře projektu); absolutní cesta by naopak začínala `/` a fungovala by
jen na konkrétním počítači.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ollama pull qwen3:latest
ollama serve
```

`ollama serve` nech spuštěný v samostatném terminálu. Výchozí endpoint je
`http://localhost:11434/v1`; změnit jej můžeš proměnnou prostředí
`OLLAMA_BASE_URL`.

## Spuštění

```bash
python main.py
```

Bez argumentu agent automaticky zpracuje příklad `Spočítej 2+2*4.`. Vlastní
úkol předáš jako argument:

```bash
python main.py "Spočítej (10 - 2) * 3."
```

## Jak funguje loop

1. Model dostane zprávu a definici nástroje `calculator`.
2. Pokud vrátí `tool call`, Python výpočet provede.
3. Výsledek se pošle zpět modelu jako `tool` zpráva.
4. Model vytvoří finální odpověď. Loop má limit pět kroků, aby nemohl běžet
   donekonečna.

## Konfigurace

Volitelné proměnné prostředí:

```bash
export OLLAMA_MODEL="qwen3:latest"
export OLLAMA_BASE_URL="http://localhost:11434/v1"
```

`OLLAMA_API_KEY` nemusíš nastavovat: Ollama lokálně autentizaci nevyžaduje,
ale SDK potřebuje neprázdnou hodnotu a použije interní hodnotu `ollama`.
