# 🎬 Video AI Platform

Uma plataforma completa para geração, processamento e renderização de vídeos com IA, utilizando transcrição automática, análise de cenas e captions sincronizados.

[![Status: Early Development](https://img.shields.io/badge/Status-Early%20Development-orange)]()
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue)]()
[![Node.js 18+](https://img.shields.io/badge/Node.js-18%2B-green)]()
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688)]()
[![Next.js](https://img.shields.io/badge/Next.js-16%2B-black)]()

---

## ⚠️ Status do Projeto

**Este projeto ainda está em desenvolvimento ativo.** Estamos trabalhando em melhorias significativas:

- 🐛 **Processo de edição automática**: Ainda não está estável. Pode não aplicar mudanças corretamente em todos os casos
- 🎨 **Elementos gerados**: Captions e layouts ainda contêm bugs de sincronização e renderização
- 📝 **Documentação**: Ainda está sendo completada

Veja [KNOWN_ISSUES.md](./KNOWN_ISSUES.md) para a lista completa de problemas conhecidos.

---

## 📋 Visão Geral

O **Video AI Platform** é uma solução end-to-end para:

- 🎤 **Transcrição automática** de áudio com Whisper
- 🎯 **Análise inteligente de cenas** usando Claude AI
- 🎬 **Renderização profissional** com Remotion
- 📝 **Geração de captions** sincronizados
- 🎨 **Múltiplos layouts** para diferentes estilos de vídeo

### Arquitetura

```
┌─────────────────────────────────────────────────────────┐
│              Frontend (Next.js)                          │
│         Interface web para upload e edição               │
└────────────────┬────────────────────────────────────────┘
                 │
┌────────────────▼────────────────────────────────────────┐
│         Backend (FastAPI)                               │
│  ┌──────────────────────────────────────────────────┐   │
│  │ • Transcrição (Whisper)                         │   │
│  │ • Análise de Cenas (Claude)                     │   │
│  │ • Processamento de Áudio (FFmpeg)               │   │
│  │ • Geração de Captions                           │   │
│  └──────────────────────────────────────────────────┘   │
└────────────────┬────────────────────────────────────────┘
                 │
┌────────────────▼────────────────────────────────────────┐
│        Remotion (Renderização)                          │
│     React-based video rendering engine                  │
└─────────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### Pré-requisitos

- **Python 3.8+**
- **Node.js 18+**
- **FFmpeg** instalado no sistema
- **Conta Claude API** (para análise de cenas)
- **Conta OpenAI** (para Whisper API)

### Instalação

#### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/video-ai-platform.git
cd video-ai-platform
```

#### 2. Configure o Backend

```bash
cd backend

# Crie um ambiente virtual
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate

# Instale as dependências
pip install fastapi uvicorn python-multipart pydantic python-dotenv
pip install anthropic openai
pip install requests scipy

# Configure as variáveis de ambiente
cp .env.example .env
# Edite .env com suas chaves de API
```

#### 3. Configure o Frontend

```bash
cd ../frontend

# Instale as dependências
npm install

# Configure variáveis de ambiente
cp .env.local.example .env.local
```

#### 4. Configure o Remotion

```bash
cd ../remotion

# Instale as dependências
npm install
```

---

## 📖 Como Usar

### 1. Inicie o Backend

```bash
cd backend
source venv/bin/activate
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

O backend estará disponível em `http://localhost:8000`

### 2. Inicie o Frontend

```bash
cd frontend
npm run dev
```

O frontend estará disponível em `http://localhost:3000`

### 3. Upload de Vídeo

1. Abra `http://localhost:3000` no navegador
2. Clique em **"Upload"** e selecione um arquivo de vídeo (MP4, WebM, etc)
3. Aguarde a transcrição e análise automática
4. Revise e edite as cenas conforme necessário
5. Clique em **"Renderizar"** para gerar o vídeo final

### 4. Processamento

O fluxo de processamento é:

```
Upload → Transcrição → Análise de Cenas → Edição → Renderização → Download
```

---

## 🏗️ Estrutura do Projeto

```
video-ai-platform/
├── backend/                 # API FastAPI
│   ├── main.py             # Aplicação principal
│   ├── models/
│   │   └── schemas.py      # Modelos Pydantic
│   ├── routes/             # Endpoints da API
│   │   ├── transcribe.py   # Transcrição
│   │   ├── scenes.py       # Análise de cenas
│   │   ├── render.py       # Renderização
│   │   └── images.py       # Processamento de imagens
│   └── services/           # Lógica de negócio
│       ├── claude_service.py
│       ├── whisper_service.py
│       ├── ffmpeg_service.py
│       └── ...
│
├── frontend/               # Aplicação Next.js
│   ├── app/
│   │   ├── page.tsx        # Página inicial
│   │   ├── render/         # Página de renderização
│   │   └── review/         # Página de revisão
│   ├── components/         # Componentes React
│   └── public/
│
├── remotion/              # Motor de renderização
│   ├── src/
│   │   ├── MainVideo.tsx
│   │   ├── CaptionedVideo/
│   │   └── layouts/
│   └── public/
│
└── README.md             # Este arquivo
```

---

## ⚙️ Configuração de Variáveis de Ambiente

### Backend (.env)

```env
# API Keys
CLAUDE_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-...

# Backend
BACKEND_URL=http://localhost:8000
FRONTEND_URL=http://localhost:3000

# Diretórios
OUTPUT_DIR=/tmp/video-ai
TEMP_DIR=/tmp/video-ai-temp

# Whisper Config
WHISPER_MODEL=base  # tiny, base, small, medium, large
```

### Frontend (.env.local)

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

## 🎨 Layouts Disponíveis

O sistema suporta os seguintes layouts de captions:

| Layout | Descrição |
|--------|-----------|
| **A** | Caption simples na parte inferior |
| **B** | Caption + Ícone à esquerda |
| **C+** | Caption + Cor de fundo |
| **D** | Caption centralizado |
| **E** | Split screen com caption |
| **F** | Card com informação |
| **G** | Flow visual de passos |
| **H** | Full screen com texto |
| **I** | Lower third (broadcast style) |
| **BONECO** | Avatar + Caption |

---

## 🐛 Problemas Conhecidos

### Críticos

- ❌ Sincronização de captions pode estar desalinhada em vídeos com áudio acelerado
- ❌ Edição automática de cenas não persiste corretamente em alguns casos
- ❌ Layouts BONECO e Split podem não renderizar corretamente

### Menores

- ⚠️ UI pode não atualizar em tempo real durante renderização
- ⚠️ Alguns layouts não se adaptam bem a resolução mobile

Para a lista completa e atualizações, veja [KNOWN_ISSUES.md](./KNOWN_ISSUES.md).

---

## 📚 Documentação Detalhada

- [Backend API](./backend/README.md) - Documentação dos endpoints
- [Frontend](./frontend/README.md) - Guia do componentes React
- [Remotion](./remotion/README.md) - Configuração de renderização
- [Contribuindo](./CONTRIBUTING.md) - Como contribuir para o projeto

---

## 🤝 Como Contribuir

Veja [CONTRIBUTING.md](./CONTRIBUTING.md) para detalhes sobre como:

- Reportar bugs
- Sugerir novas features
- Submeter pull requests
- Configurar o ambiente de desenvolvimento

---

## 📝 Roadmap

- [ ] Melhorar sincronização de captions
- [ ] Adicionar mais layouts customizáveis
- [ ] Suportar múltiplos idiomas
- [ ] Otimizar performance de renderização
- [ ] Dashboard de estatísticas
- [ ] Integração com plataformas (TikTok, YouTube, etc)
- [ ] Sistema de templates

---

## 📄 Licença

Este projeto está licenciado sob a [MIT License](./LICENSE) - veja o arquivo LICENSE para detalhes.

---

## 📞 Suporte

Encontrou um problema? 

- 🐛 [Abra uma issue](https://github.com/seu-usuario/video-ai-platform/issues)
- 💬 [Discussões](https://github.com/seu-usuario/video-ai-platform/discussions)
- 📧 Email: of.henrique1221@gmail.com

---

## 🙏 Agradecimentos

- [Remotion](https://www.remotion.dev/) - Video in React
- [FastAPI](https://fastapi.tiangolo.com/) - Web framework
- [Next.js](https://nextjs.org/) - React framework
- [OpenAI Whisper](https://openai.com/research/whisper) - Speech-to-text
- [Claude API](https://anthropic.com/) - AI analysis

---

<div align="center">

**Feito com ❤️ para criar vídeos incríveis automaticamente**

[⬆ voltar ao topo](#-video-ai-platform)

</div>
