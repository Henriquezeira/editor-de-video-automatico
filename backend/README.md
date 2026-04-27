# Backend API - Video AI Platform

API FastAPI para processamento de vídeos com IA.

## 🚀 Quick Start

```bash
# Setup
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Configure
cp .env.example .env
# Edite .env com suas API keys

# Run
python -m uvicorn main:app --reload --port 8000

# Docs interativas em http://localhost:8000/docs
```

## 📚 API Endpoints

### Transcrição

```http
POST /api/transcribe
Content-Type: multipart/form-data

file: <video file>
```

**Resposta:**
```json
{
  "id": "uuid",
  "subtitles": [
    {
      "index": 0,
      "start": 0.0,
      "end": 3.5,
      "text": "Olá mundo"
    }
  ]
}
```

### Análise de Cenas

```http
POST /api/scenes
Content-Type: application/json

{
  "video_id": "uuid",
  "subtitles": [...],
  "audio_file": "path/to/audio.wav"
}
```

**Resposta:**
```json
{
  "scenes": [
    {
      "id": "scene-1",
      "layout": "A",
      "start_subtitle_index": 0,
      "text": "Olá mundo",
      "sentiment": "positive",
      "color": "#FF6B6B"
    }
  ]
}
```

### Renderização

```http
POST /api/render
Content-Type: application/json

{
  "video_id": "uuid",
  "scenes": [...],
  "quality": "1080p"
}
```

**Resposta:**
```json
{
  "render_id": "render-1",
  "status": "processing",
  "progress": 0
}
```

## 🏗️ Estrutura

```
backend/
├── main.py              # FastAPI app & routes
├── models/
│   └── schemas.py       # Pydantic models
├── routes/
│   ├── transcribe.py    # Transcrição
│   ├── scenes.py        # Análise
│   ├── render.py        # Renderização
│   └── images.py        # Processamento
└── services/
    ├── claude_service.py     # Claude API
    ├── whisper_service.py    # OpenAI Whisper
    ├── ffmpeg_service.py     # Audio/Video
    ├── sync_service.py       # Sincronização
    └── wavespeed_service.py  # Aceleração
```

## 🔧 Dependências

Ver `requirements.txt` e `requirements-dev.txt`

## 🧪 Testes

```bash
pytest                      # Todos os testes
pytest tests/test_*.py     # Arquivo específico
pytest -v                  # Verbose
pytest --cov              # Com cobertura
```

## 📊 Variáveis de Ambiente

```env
CLAUDE_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-...
BACKEND_URL=http://localhost:8000
OUTPUT_DIR=/tmp/video-ai
TEMP_DIR=/tmp/video-ai-temp
```

## 🐛 Troubleshooting

### Import Error
```
ModuleNotFoundError: No module named 'fastapi'
```
→ Ative venv e instale: `pip install -r requirements.txt`

### Port Already in Use
```
Address already in use
```
→ Use porta diferente: `--port 8001`

### API Key Invalid
```
AuthenticationError: Invalid API key
```
→ Verifique chaves em `.env`

## 📖 Mais Info

- [Documentação FastAPI](https://fastapi.tiangolo.com/)
- [Pydantic](https://docs.pydantic.dev/)
- [API Docs Interativas](http://localhost:8000/docs)
