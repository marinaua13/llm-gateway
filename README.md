# LLM Gateway

A small FastApi service that exposes a single endpoint ('/api/v1/generate') and routes the request to a selected LLM client (mock or real).
Clients are selected by name via a Client Manager (Strategy + Registry). New clients can be added without modifing existing routing/ manager code (OCP/SOLID).

## Tech Stack
- Python 3.11
- FastApi
- Pydantic
- Pytest (optional, included)
- Docker (optional)

## Project structure
```text
app/
├── api/ # HTTP layer (routers, endpoints)
├── core/ # configuration, error handling
├── llm/ # LLM domain logic
│ ├── manager.py # selects client and executes generation
│ ├── registry.py # client registry + @register decorator
│ └── clients/ # LLM clients (mock, gemini, etc.)
├── schemas/ # request/response schemas
└── main.py # application entrypoint
tests/ # pytest tests
```

## Run Locally
### 1. Create virtual environment
```bash
python -m venv .venv
```
Activate it:
Windows:
```bash
.venv\Scripts\activate
```
Linux / macOS
```bash
source .venv/bin/activate
```
### 2. Install Dependency
```bash
pip install -r requirements.txt
```

### 3. Create .env file (optional if you use MOCK client)
```bash
cp .env.sample .env
```
### 4. Run the application
```bash
uvicorn app.main:app --reload
```

### 5. Open Swagger UI

http://127.0.0.1:8000/docs

## API

### POST `/api/v1/generate`

Request:
```json
{
  "client": "mock",
  "prompt": "Hello"
}
```
Response:
```json
{
  "result": {
    "provider": "mock",
    "output": "Mock response for: Hello"
  }
}
```

### Gemini Client (Optional)

The project includes a real Gemini client.
It is enabled only when an API key is provided.

Example .env:
```env
GEMINI_API_KEY=YOUR_KEY
GEMINI_API_BASE_URL=https://generativelanguage.googleapis.com/v1beta
GEMINI_MODEL=gemini-2.5-flash
```

## Tests

### Install dev dependencies:
```bash
pip install -r requirements-dev.txt
```
### Run tests:
```bash
pytest -q
```
## Docker (Optional)
### Build image:
```bash
docker build -t llm-gateway .
```
## Run container:
```bash
docker run -p 8000:8000 --env-file .env llm-gateway
```