# Local AI Assistant

A production-style Python project for a local Ollama-powered assistant focused on Windows Server and infrastructure troubleshooting.

## Project structure

```text
local_ai_assistant/
├── app.py
├── local_ai_assistant.py
├── requirements.txt
├── pyproject.toml
├── .env.example
├── src/
│   └── local_ai_assistant/
│       ├── clients/
│       ├── services/
│       ├── ui/
│       ├── cli.py
│       ├── config.py
│       └── logging_config.py
└── tests/
```

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

## Run the app

### Streamlit UI

```powershell
streamlit run app.py
```

### CLI mode

```powershell
python local_ai_assistant.py
```

## Environment variables

Copy `.env.example` values into your environment if you want to customize the model or prompt.

- `APP_NAME`
- `APP_ICON`
- `OLLAMA_MODEL`
- `ASSISTANT_ROLE`
- `SYSTEM_PROMPT`

## Testing

```powershell
python -m unittest discover -s tests
```
