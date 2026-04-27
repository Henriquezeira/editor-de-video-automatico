<!-- GitHub Profile README Style -->

<div align="center">

# 🎬 Video AI Platform

**Plataforma completa para geração automatizada de vídeos com IA**

[![Status: Early Development](https://img.shields.io/badge/Status-Early%20Development-orange)]()
[![MIT License](https://img.shields.io/badge/License-MIT-blue)](./LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue)]()
[![Node.js 18+](https://img.shields.io/badge/Node.js-18%2B-green)]()

**[📖 Documentação](./DOCS.md)** • **[🚀 Quick Start](./FIRST_STEPS.md)** • **[🤝 Contribuir](./CONTRIBUTING.md)** • **[🐛 Issues](../../issues)**

</div>

---

## ⚠️ **IMPORTANTE: Leia Antes de Usar**

Este projeto está em **desenvolvimento ativo** com bugs conhecidos:

- 🔴 **Sincronização de captions** pode falhar (problema crítico)
- 🔴 **Edição automática** ainda é instável (problema crítico)
- 🎨 **Alguns layouts** têm bugs de renderização

👉 **[Ver lista completa de problemas →](./KNOWN_ISSUES.md)**

Mas a plataforma é funcional! Muitos vídeos são gerados com sucesso.

---

## 🎯 Comece Aqui

### 👤 **Sou Usuário**
Quero usar a plataforma para gerar vídeos.

**→ [Ir para SETUP.md](./SETUP.md)** (20 minutos)

### 💻 **Sou Desenvolvedor**
Quero contribuir com código.

**→ [Ir para CONTRIBUTING.md](./CONTRIBUTING.md)** (15 minutos)

### 🏗️ **Sou Arquiteto**
Quero entender a arquitetura.

**→ [Ir para ARCHITECTURE.md](./ARCHITECTURE.md)** (15 minutos)

---

## 📚 Documentação Completa

| Documento | Para Quem | O Quê |
|-----------|-----------|-------|
| [README.md](./README.md) | Todos | Visão geral completa |
| [FIRST_STEPS.md](./FIRST_STEPS.md) | Todos | 5 minutos de setup |
| [SETUP.md](./SETUP.md) | Usuários | Instalação passo-a-passo |
| [CONTRIBUTING.md](./CONTRIBUTING.md) | Devs | Como contribuir |
| [KNOWN_ISSUES.md](./KNOWN_ISSUES.md) | Todos | Bugs documentados |
| [ARCHITECTURE.md](./ARCHITECTURE.md) | Arquitetos | Detalhes técnicos |
| [ROADMAP.md](./ROADMAP.md) | Todos | Plano futuro |
| [SECURITY.md](./SECURITY.md) | Devs | Segurança |
| [DOCS.md](./DOCS.md) | Todos | **Índice completo** ⭐ |

**→ [Ver índice completo de docs](./DOCS.md)**

---

## ✨ Features

- 🎤 **Transcrição automática** com Whisper (OpenAI)
- 🎯 **Análise inteligente de cenas** com Claude (Anthropic)
- 🎬 **Renderização profissional** com Remotion
- 📝 **Captions sincronizados** automaticamente
- 🎨 **10+ layouts** diferentes para customização

---

## 🚀 Quick Start

```bash
# 1. Clone
git clone https://github.com/seu-usuario/video-ai-platform.git
cd video-ai-platform

# 2. Setup Backend
cd backend && python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Adicione suas chaves de API em .env

# 3. Setup Frontend (novo terminal)
cd ../frontend && npm install

# 4. Inicie Backend
cd ../backend && python -m uvicorn main:app --reload

# 5. Inicie Frontend (novo terminal)
cd ../frontend && npm run dev

# 6. Acesse
# http://localhost:3000
```

**Tempo:** 15 minutos

⚠️ **Precisa de ajuda?** → [Ver SETUP.md completo](./SETUP.md)

---

## 📊 Estrutura

```
video-ai-platform/
├── backend/          # FastAPI API
├── frontend/         # Next.js Interface
├── remotion/         # Renderização de vídeos
└── docs/             # Documentação completa
```

**→ [Mais detalhes em ARCHITECTURE.md](./ARCHITECTURE.md)**

---

## 🤝 Como Contribuir

1. **Veja os bugs**: [KNOWN_ISSUES.md](./KNOWN_ISSUES.md)
2. **Leia as diretrizes**: [CONTRIBUTING.md](./CONTRIBUTING.md)
3. **Escolha um issue**: [Abra issues](../../issues)
4. **Faça um PR**: Siga o template

---

## 🗺️ Roadmap

- **Q2 2025** (Agora): Corrigir bugs críticos ✅
- **Q3 2025**: Novos layouts e features
- **Q4 2025**: Integrações com plataformas

**→ [Ver roadmap completo](./ROADMAP.md)**

---

## 📞 Suporte

- 📖 **Docs**: [DOCS.md](./DOCS.md)
- 🐛 **Reportar bug**: [Abra issue](../../issues/new?template=bug_report.md)
- 💬 **Fazer pergunta**: [Discussions](../../discussions)
- 📧 **Email**: of.henrique1221@gmail.com

---

## 📄 Licença

Licenciado sob [MIT License](./LICENSE) - veja o arquivo para detalhes.

---

## 🎓 Aprender Mais

- [Remotion Docs](https://www.remotion.dev/)
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [Next.js Docs](https://nextjs.org/)

---

<div align="center">

### 📖 **[Leia a Documentação Completa →](./DOCS.md)**

Ou comece já com o [Quick Start](./FIRST_STEPS.md)! 🚀

---

**Feito com ❤️ para criar vídeos incríveis automaticamente**

</div>
