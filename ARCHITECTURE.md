# Video AI Platform - Visão Geral Técnica

## 🏗️ Arquitetura

```
┌─────────────────────────────────────────────────────────┐
│              Frontend (Next.js + React)                  │
│  • Upload de vídeos                                      │
│  • Editor de cenas em tempo real                         │
│  • Visualização de prévia                                │
└────────────────┬────────────────────────────────────────┘
                 │ HTTP/REST
┌────────────────▼────────────────────────────────────────┐
│         Backend (FastAPI + Python)                       │
│  ┌──────────────────────────────────────────────────┐   │
│  │ Routes:                                          │   │
│  │ • POST /api/transcribe      → Transcrição      │   │
│  │ • POST /api/scenes          → Análise          │   │
│  │ • POST /api/render          → Renderização     │   │
│  │ • GET /api/videos/{id}      → Download         │   │
│  └──────────────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────────────┐   │
│  │ Services:                                        │   │
│  │ • WhisperService: Transcrição automática        │   │
│  │ • ClaudeService: Análise com IA                 │   │
│  │ • FFmpegService: Processamento de áudio         │   │
│  │ • RenderService: Chamadas Remotion              │   │
│  └──────────────────────────────────────────────────┘   │
└────────────────┬────────────────────────────────────────┘
                 │ Node.js/Subprocess
┌────────────────▼────────────────────────────────────────┐
│        Remotion (Renderização de Vídeos)                │
│  • React components como vídeos                         │
│  • 10+ layouts diferentes                               │
│  • Export para MP4/WebM                                 │
└─────────────────────────────────────────────────────────┘
```

## 🗂️ Estrutura de Pastas

```
backend/
├── main.py                    # FastAPI app
├── models/
│   └── schemas.py            # Pydantic models
├── routes/
│   ├── transcribe.py         # POST /api/transcribe
│   ├── scenes.py             # POST /api/scenes
│   ├── render.py             # POST /api/render
│   └── images.py             # Image processing
└── services/
    ├── claude_service.py      # Integração Claude
    ├── whisper_service.py     # Integração OpenAI
    ├── ffmpeg_service.py      # Processamento áudio
    ├── sync_service.py        # Sincronização
    └── wavespeed_service.py   # Aceleração áudio

frontend/
├── app/
│   ├── page.tsx              # Home
│   ├── layout.tsx            # Root layout
│   ├── render/page.tsx       # Renderização
│   └── review/page.tsx       # Revisão de edição
└── components/               # Componentes React
    ├── VideoUpload.tsx
    ├── SceneEditor.tsx
    └── PreviewPlayer.tsx

remotion/
├── src/
│   ├── MainVideo.tsx         # Componente principal
│   ├── Root.tsx              # Wrapper
│   ├── CaptionedVideo/       # Lógica de captions
│   │   ├── index.tsx
│   │   ├── Page.tsx
│   │   └── SubtitlePage.tsx
│   └── layouts/              # Diferentes layouts
│       ├── Split.tsx
│       ├── FullScreen.tsx
│       ├── Boneco.tsx
│       └── ... (mais 7 layouts)
└── public/                   # Assets
    └── fonts/
```

## 🔄 Fluxo de Dados

### 1. Upload de Vídeo

```
Frontend Upload
    ↓
POST /api/transcribe
    ↓
Backend recebe arquivo
    ↓
Extrai áudio com FFmpeg
    ↓
Envia para Whisper API
    ↓
Retorna transcrição + timestamps
    ↓
Frontend exibe captions
```

### 2. Análise de Cenas

```
Transcrição + áudio
    ↓
POST /api/scenes
    ↓
Envia para Claude API
    ↓
Claude analisa e retorna:
  - Divisão em cenas
  - Sentimento (positivo/negativo/neutro)
  - Layout recomendado
  - Cores e estilos
    ↓
Frontend exibe propostas
```

### 3. Renderização

```
Cenas editadas
    ↓
POST /api/render
    ↓
Backend envia config para Remotion
    ↓
Remotion renderiza vídeo
    ↓
Salva em /tmp/video-ai/
    ↓
Frontend faz download
```

## 🔐 Autenticação e Segurança

- ✅ CORS habilitado apenas para localhost:3000
- ✅ API Keys em variáveis de ambiente
- ✅ Uploads limitados a 500MB
- ✅ Arquivos temporários em /tmp isolado
- ⚠️ **TODO**: Implementar autenticação de usuário
- ⚠️ **TODO**: Validação mais rigorosa de entrada

## 🗄️ Banco de Dados

Atualmente: **SQLite** (simples, não requer setup)

```python
# Models
- Video (id, filename, duration, created_at)
- Scene (id, video_id, text, layout, start_time, end_time)
- Caption (id, scene_id, text, start_ms, end_ms, sentiment)
```

## 📊 Performance

### Bottlenecks Conhecidos

1. **Whisper**: Lento em vídeos longos
   - Workaround: Chunking de áudio
   - TODO: Parallel processing

2. **Remotion**: Cold start lento (30-60s)
   - Workaround: Warmup no startup
   - TODO: Caching de compilação

3. **Sincronização**: Pode desincronizar com áudio acelerado
   - **CRÍTICO**: Bug em investigação

## 🧪 Testing

### Backend
```bash
pytest tests/
# Cobertura: ~45%
```

### Frontend
```bash
npm run test
# Testes com Jest + React Testing Library
```

### Remotion
```bash
npm run test
# Testes de compilação
```

## 📦 Dependências Principais

### Backend
- `fastapi`: Web framework
- `anthropic`: Claude API
- `openai`: Whisper API
- `ffmpeg-python`: Audio processing
- `pydantic`: Data validation

### Frontend
- `next`: React framework
- `react`: UI library
- `axios`: HTTP client
- `tailwindcss`: Styling

### Remotion
- `remotion`: Video rendering
- `@remotion/captions`: Caption support
- `react`: Components

## 🚀 Deployment

### Produção (Recomendado)

```bash
# Backend
docker build -t video-ai-backend:latest backend/
docker run -e CLAUDE_API_KEY=... -p 8000:8000 ...

# Frontend
npm run build
npm start

# Remotion
Pre-compile ou on-demand rendering
```

### Variáveis de Ambiente Produção

```env
# Backend
BACKEND_URL=https://api.example.com
FRONTEND_URL=https://example.com
DATABASE_URL=postgresql://...
LOG_LEVEL=WARNING
MAX_CONCURRENT_JOBS=10

# Frontend
NEXT_PUBLIC_API_URL=https://api.example.com
```

## 🔍 Monitoramento

### Logs

```bash
# Backend
tail -f /tmp/video-ai/*.log

# Frontend (DevTools)
console.log()

# Remotion
stderr output
```

### Métricas (TODO)

- [ ] Tempo de processamento por stage
- [ ] Taxa de erro de transcrição
- [ ] Qualidade de sincronização
- [ ] Tempo de renderização

## 🎯 Roadmap Técnico

### Q2 2025
- [ ] Refatorar sistema de estado (fix edição)
- [ ] Implementar message queue (RabbitMQ/Redis)
- [ ] Database migration para PostgreSQL
- [ ] Dockerization completa

### Q3 2025
- [ ] Autenticação de usuário
- [ ] Multi-tenancy
- [ ] Cloud storage (S3/GCS)
- [ ] Streaming de vídeos

### Q4 2025
- [ ] GPU acceleration para Remotion
- [ ] Parallel rendering
- [ ] API webhooks
- [ ] Integração com plataformas

---

**Última atualização**: Abril 2025
