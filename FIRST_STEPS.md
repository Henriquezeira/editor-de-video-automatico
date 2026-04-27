# 🎯 Primeiros Passos - Video AI Platform

Bem-vindo ao **Video AI Platform**! 🎉

Este guia rápido vai te colocar em funcionamento em 5 minutos.

---

## ⏱️ 5 Minutos de Setup

### 1️⃣ Verifique os Pré-requisitos

```bash
python --version    # Deve ser 3.8+
node --version      # Deve ser 18+
npm --version       # Deve ser 8+
ffmpeg -version     # Deve estar instalado
```

Se algo está faltando, veja [SETUP.md](./SETUP.md).

### 2️⃣ Clone e Instale

```bash
git clone https://github.com/seu-usuario/video-ai-platform.git
cd video-ai-platform

# Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install fastapi uvicorn anthropic openai python-dotenv requests

# Frontend (novo terminal)
cd ../frontend
npm install

# Remotion (novo terminal)
cd ../remotion
npm install
```

### 3️⃣ Configure as Chaves de API

```bash
# Backend
cd backend
cp .env.example .env

# Edite .env e adicione:
# CLAUDE_API_KEY=sk-ant-...
# OPENAI_API_KEY=sk-...
```

Precisa de chaves? Veja:
- [Claude API](https://console.anthropic.com)
- [OpenAI API](https://platform.openai.com)

### 4️⃣ Inicie os Serviços

Terminal 1 - Backend:
```bash
cd backend
source venv/bin/activate
python -m uvicorn main:app --reload --port 8000
```

Terminal 2 - Frontend:
```bash
cd frontend
npm run dev
```

Terminal 3 - Remotion (opcional):
```bash
cd remotion
npm run build
```

### 5️⃣ Acesse a Aplicação

Abra: **http://localhost:3000**

Pronto! ✅

---

## 🎯 Próximos Passos

### 🏃 Usuário (Querendo Usar)

1. Leia [README.md](./README.md) - Visão geral
2. Siga [SETUP.md](./SETUP.md) - Setup detalhado
3. Assista a um teste:
   - Upload um vídeo
   - Aguarde processamento
   - Baixe resultado

### 💻 Desenvolvedor (Querendo Contribuir)

1. Leia [CONTRIBUTING.md](./CONTRIBUTING.md) - Como contribuir
2. Verifique [KNOWN_ISSUES.md](./KNOWN_ISSUES.md) - Bugs para corrigir
3. Escolha uma issue para trabalhar
4. Faça o fork e comece!

### 🏗️ Arquiteto (Querendo Entender)

1. Leia [ARCHITECTURE.md](./ARCHITECTURE.md) - Visão técnica
2. Explore [backend/README.md](./backend/README.md)
3. Explore [frontend/README.md](./frontend/README.md)
4. Explore [remotion/README.md](./remotion/README.md)

---

## 🚨 Problemas?

### Backend não inicia?
```bash
# Verifique Python
python --version

# Reinstale dependências
pip install --upgrade pip
pip install -r requirements.txt
```

### Frontend não abre?
```bash
# Verifique Node
node --version

# Reinstale
rm -rf node_modules
npm install
```

### Port já está em uso?
```bash
# Backend em porta diferente
python -m uvicorn main:app --reload --port 8001

# Frontend em porta diferente
npm run dev -- -p 3001
```

**Mais ajuda?** Veja [SETUP.md](./SETUP.md) para troubleshooting completo.

---

## 📚 Documentação Principal

| Documento | Para Quem | Assunto |
|-----------|-----------|---------|
| [README.md](./README.md) | Todos | Visão geral do projeto |
| [SETUP.md](./SETUP.md) | Usuários | Como instalar |
| [CONTRIBUTING.md](./CONTRIBUTING.md) | Devs | Como contribuir |
| [KNOWN_ISSUES.md](./KNOWN_ISSUES.md) | Todos | Bugs conhecidos |
| [ARCHITECTURE.md](./ARCHITECTURE.md) | Arquitetos | Detalhes técnicos |
| [SECURITY.md](./SECURITY.md) | Devs | Segurança |

---

## ⚠️ Importante

Este projeto está em **desenvolvimento ativo**. Há alguns bugs conhecidos:

- 🔴 **Sincronização de captions** pode falhar
- 🔴 **Edição automática** ainda é instável
- ⚠️ **Alguns layouts** têm problemas

Veja [KNOWN_ISSUES.md](./KNOWN_ISSUES.md) para detalhes completos.

**Mas não se preocupe!** A plataforma é funcional para muitos casos de uso. Reporte qualquer problema encontrado.

---

## 🎬 Fluxo Básico

```
1. Upload Video
   ↓
2. Transcrição Automática (Whisper)
   ↓
3. Análise de Cenas (Claude)
   ↓
4. Revisão & Edição (Você)
   ↓
5. Renderização (Remotion)
   ↓
6. Download Video
```

---

## 💡 Dicas

### Para Desenvolvimento Rápido

```bash
# Ative recarregamento automático
python -m uvicorn main:app --reload

# Use watch mode no frontend
npm run dev

# Monitorar logs
tail -f /tmp/video-ai/*.log
```

### Testar Antes de Submeter PR

```bash
# Backend
pytest

# Frontend
npm run lint
npm run build

# Remotion
npm run build
```

---

## 🤝 Comunidade

- 🐛 [Reportar bugs](../../issues)
- 💬 [Fazer perguntas](../../discussions)
- 🔧 [Contribuir código](./CONTRIBUTING.md)
- ⭐ [Dar uma estrela!](../../)

---

## 📞 Precisa de Ajuda?

1. **Docs**: Leia a documentação relevante acima
2. **Pesquise**: Procure em [Issues](../../issues)
3. **Pergunte**: Crie uma [Discussion](../../discussions)
4. **Email**: of.henrique1221@gmail.com

---

## 🎯 Roadmap Rápido

**Próximas 2 semanas:**
- Corrigir sincronização de captions
- Estabilizar sistema de edição

**Próximo mês:**
- Mais layouts
- Melhor UI

**Próximos 3 meses:**
- Dashboard
- Histórico de processamento
- Integração com plataformas

---

**Parabéns por se juntar! Vamos criar vídeos incríveis juntos! 🎬✨**

