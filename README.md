Benötigt:
Package Manger `uv`: https://docs.astral.sh/uv/getting-started/installation/

Die Systemports `8000` und `8001` müssen frei sein, da die Server diese benutzen

Zuerst die Server starten in eigenen Terminals:
`uv run mcp_server_journey.py`
`uv run mcp_server_news.py`

Zuletzt den Client starten
`uv run mcp_client.py`

In einer `.env` Datei muss die Endpunkt URL zu einem OpenAI Modell hinterlegt sein `LLM_URL` und ein API Key `LLM_API_KEY`.
OpenAI direkt oder MS Azure-hosted URLs werden unterstützt.

