# 🛠️ Guia de Setup Detalhado

Instruções passo-a-passo para configurar o **Video AI Platform** no seu computador.

---

## 📋 Pré-requisitos

Verifique se você tem instalado:

### Verificar Instalações

```bash
# Python
python --version          # Deve ser 3.8 ou maior

# Node.js
node --version            # Deve ser 18 ou maior
npm --version             # Deve ser 8 ou maior

# Git
git --version

# FFmpeg
ffmpeg -version           # Deve estar instalado
```

Se algum não está instalado, veja a seção abaixo.

### Instalar Pré-requisitos

#### Windows

```bash
# Usando Chocolatey (se não tiver, instale em https://chocolatey.org/install)
choco install python nodejs ffmpeg git

# Ou baixe manualmente:
# - Python: https://www.python.org/downloads/
# - Node.js: https://nodejs.org/
# - FFmpeg: https://ffmpeg.org/download.html
# - Git: https://git-scm.com/download/win
```

#### macOS

```bash
# Usando Homebrew
brew install python@3.11 node ffmpeg git

# Se não tiver Homebrew, instale em https://brew.sh
```

#### Linux (Ubuntu/Debian)

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
sudo apt install nodejs npm
sudo apt install ffmpeg git
```

#### Linux (Fedora/RHEL)

```bash
sudo dnf install python3 python3-pip
sudo dnf install nodejs npm
sudo dnf install ffmpeg git
```

---

## 🔑 Obter Chaves de API

### Claude API (Anthropic)

1. Acesse [https://console.anthropic.com](https://console.anthropic.com)
2. Faça login ou crie uma conta
3. Clique em "API Keys" no menu lateral
4. Clique "Create Key"
5. Copie a chave (começará com `sk-ant-`)
6. Salve em local seguro

### OpenAI API (Whisper)

1. Acesse [https://platform.openai.com](https://platform.openai.com)
2. Faça login ou crie uma conta
3. Vá para "API Keys"
4. Clique "Create new secret key"
5. Copie a chave (começará com `sk-`)
6. Salve em local seguro

---

## 🚀 Instalação Completa

### 1. Clone o Repositório

```bash
# Clone para seu computador
git clone https://github.com/seu-usuario/video-ai-platform.git

# Entre no diretório
cd video-ai-platform

# (Opcional) Adicione como remote upstream
git remote add upstream https://github.com/usuario-original/video-ai-platform.git
```

### 2. Setup do Backend

```bash
cd backend

# Crie ambiente virtual
python -m venv venv

# Ative o ambiente
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Você deve ver (venv) no início da linha de comando

# Instale dependências
pip install --upgrade pip
pip install fastapi uvicorn python-multipart pydantic python-dotenv
pip install anthropic openai
pip install requests scipy numpy
pip install pytest pytest-asyncio  # para testes

# Verifique instalação
pip list
```

### 3. Configure Variáveis de Ambiente (Backend)

```bash
# Ainda em backend/

# Crie arquivo .env
cp ../.env.example .env

# Edite com suas chaves
# Windows: notepad .env
# macOS/Linux: nano .env

# Adicione suas chaves:
# CLAUDE_API_KEY=sk-ant-...
# OPENAI_API_KEY=sk-...
```

### 4. Teste o Backend

```bash
# Ainda em backend/, com venv ativado

# Inicie servidor
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Você deve ver:
# INFO:     Uvicorn running on http://0.0.0.0:8000
# INFO:     Application startup complete

# Abra http://localhost:8000/docs no navegador
# Você deve ver a documentação interativa da API

# Pressione Ctrl+C para parar o servidor
```

### 5. Setup do Frontend

```bash
# Volta ao diretório raiz
cd ..

# Entre em frontend
cd frontend

# Instale dependências
npm install

# Isso pode levar alguns minutos...
```

### 6. Configure Frontend

```bash
# Crie arquivo de configuração
cp .env.local.example .env.local

# Edite se necessário
# nano .env.local
# Confirme que tem: NEXT_PUBLIC_API_URL=http://localhost:8000
```

### 7. Teste o Frontend

```bash
# Ainda em frontend/

# Inicie servidor de desenvolvimento
npm run dev

# Você deve ver:
# ▲ Next.js 16.2.4
# - Local: http://localhost:3000

# Abra http://localhost:3000 no navegador
# Você deve ver a aplicação

# Pressione Ctrl+C para parar
```

### 8. Setup do Remotion

```bash
# Volta ao diretório raiz
cd ..

# Entre em remotion
cd remotion

# Instale dependências
npm install

# Isso pode levar alguns minutos...
```

### 9. Teste o Remotion

```bash
# Ainda em remotion/

# Compile para verificar
npm run build

# Se houver erros, verifique as dependências
npm list
```

---

## ✅ Verificação Final

Você deve conseguir executar estes comandos sem erros:

```bash
# Terminal 1 - Backend
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
python -m uvicorn main:app --reload --port 8000

# Terminal 2 - Frontend
cd frontend
npm run dev

# Terminal 3 - (Opcional) Remotion
cd remotion
npm run build
```

Acesse:
- Backend: http://localhost:8000/docs
- Frontend: http://localhost:3000
- Status: Tudo deve estar funcionando ✅

---

## 🧪 Teste Uma Renderização Completa

1. **Abra** http://localhost:3000
2. **Clique** em "Upload"
3. **Selecione** um arquivo de vídeo (MP4 de teste)
4. **Aguarde** transcrição e análise
5. **Revise** as cenas geradas
6. **Clique** "Render"
7. **Aguarde** renderização completar
8. **Baixe** o vídeo final

---

## 🐛 Troubleshooting

### "command not found: python"

```bash
# Python pode estar instalado como python3
python3 --version
python3 -m venv venv
```

### "command not found: ffmpeg"

```bash
# Verifique instalação
ffmpeg -version

# Se não estiver instalado, veja seção de Pré-requisitos
```

### "Port 8000 already in use"

```bash
# Use uma porta diferente
python -m uvicorn main:app --reload --port 8001
```

### "CORS error"

Verifique que ambos serviços estão rodando em portas corretas:
- Backend: 8000
- Frontend: 3000

### "Module not found"

```bash
# Certifique-se que venv está ativado (venv) deve aparecer no terminal
source venv/bin/activate

# Reinstale dependências
pip install -r requirements.txt
```

### "API Key inválida"

1. Verifique que chaves estão corretas em `.env`
2. Confirme que conta Anthropic/OpenAI tem créditos
3. Teste chave manualmente:

```bash
python -c "import anthropic; print('OK')"
```

---

## 📁 Estrutura de Diretórios Após Setup

```
video-ai-platform/
├── backend/
│   ├── venv/              ← Ambiente virtual
│   ├── .env               ← Variáveis de ambiente (seu arquivo local)
│   ├── main.py
│   └── ...
├── frontend/
│   ├── node_modules/      ← Dependências instaladas
│   ├── .env.local         ← Configurações locais
│   ├── package.json
│   └── ...
├── remotion/
│   ├── node_modules/      ← Dependências instaladas
│   ├── package.json
│   └── ...
└── .env.example           ← Template (não edite)
```

---

## 🔒 Segurança

### Proteça suas Chaves de API

1. **Nunca** faça commit de `.env` no Git
2. **Nunca** compartilhe suas chaves publicamente
3. Use `.env.example` como template
4. Revoque chaves comprometidas imediatamente

### Arquivo .gitignore

O arquivo `.gitignore` já inclui:
```
.env
.env.local
.env.*.local
```

Verifique que seus arquivos locais **não** estão tracked:

```bash
git status
# Não deve mostrar .env ou .env.local
```

---

## 🚀 Próximos Passos

Agora que está tudo configurado:

1. Leia [README.md](./README.md) para visão geral
2. Veja [CONTRIBUTING.md](./CONTRIBUTING.md) para contribuir
3. Verifique [KNOWN_ISSUES.md](./KNOWN_ISSUES.md) para problemas
4. Crie um [Issue](../../issues) se encontrar bugs

---

## 💡 Dicas

### Desenvolvimento Mais Rápido

```bash
# Use npm scripts úteis
npm run lint              # Verificar código
npm run build             # Build para produção
npm run test              # Rodar testes

# Backend - Use reload automático
python -m uvicorn main:app --reload
```

### Monitorar Logs

```bash
# Em um terminal separado
tail -f /tmp/video-ai/*.log
```

### Limpar Cache

```bash
# Frontend
rm -rf frontend/.next

# Remotion
rm -rf remotion/.remotion

# Backend
rm -rf backend/__pycache__
find backend -type d -name __pycache__ -exec rm -r {} +
```

---

## 📞 Precisa de Ajuda?

- 📖 Leia a documentação: [README.md](./README.md)
- 🐛 Procure em [Issues](../../issues)
- 💬 Faça uma [Discussion](../../discussions)
- 📧 Entre em contato via email

---

**Parabéns! Você agora tem o Video AI Platform configurado! 🎉**

