# 🤝 Guia de Contribuição

Obrigado por considerar contribuir para o **Video AI Platform**! Este documento fornece diretrizes e instruções para contribuir de forma eficaz.

---

## ⚠️ Status Atual: Desenvolvimento Ativo

**Por favor, leia atentamente:**

Este projeto está em **desenvolvimento ativo** e há questões conhecidas que precisam ser resolvidas:

### Problemas Críticos Conhecidos

1. **❌ Sincronização de Captions Desalinhada**
   - Captions podem não sincronizar corretamente com áudio acelerado
   - Atraso variável em renderizações consecutivas
   - **Ajuda Procurada**: Otimização de cálculo de timestamps

2. **❌ Edição Automática Instável**
   - Mudanças em cenas nem sempre são persistidas corretamente
   - O processo de edição pode corromper dados em casos específicos
   - **Ajuda Procurada**: Refatoração do sistema de estado

3. **🎨 Bugs em Layouts Específicos**
   - Layout BONECO: Avatar não renderiza em alguns casos
   - Split Screen: Alinhamento de texto inconsistente
   - **Ajuda Procurada**: Testes e correções de CSS/Remotion

Veja [KNOWN_ISSUES.md](./KNOWN_ISSUES.md) para a lista completa.

---

## 🐛 Reportando Bugs

### Antes de Abrir uma Issue

- Verifique se o bug já foi reportado em [Issues](../../issues)
- Verifique [KNOWN_ISSUES.md](./KNOWN_ISSUES.md)
- Tente reproduzir com a versão mais recente do código

### Criando um Relatório de Bug

Clique em ["New Issue"](../../issues/new) e use o template abaixo:

```markdown
## Descrição
[Descrição clara e concisa do bug]

## Passos para Reproduzir
1. [Primeiro passo]
2. [Segundo passo]
3. [...]

## Comportamento Esperado
[O que deveria acontecer]

## Comportamento Atual
[O que realmente acontece]

## Screenshots/Logs
[Se aplicável, inclua logs de erro]

## Ambiente
- OS: [Windows/macOS/Linux]
- Node.js: [versão]
- Python: [versão]
- Browser: [se relevante]

## Informações Adicionais
[Outras informações relevantes]
```

---

## 💡 Sugerindo Melhorias

### Antes de Sugerir

- Verifique se a sugestão já existe em [Discussions](../../discussions)
- Considere se faz sentido no escopo do projeto

### Criando uma Sugestão

Clique em ["New Discussion"](../../discussions) e use o template:

```markdown
## Título Descritivo

## Descrição
[Descrição clara do que você gostaria que fosse adicionado]

## Motivação
[Por que isso seria útil?]

## Possível Solução
[Sugestões de implementação]

## Contexto Adicional
[Outras informações relevantes]
```

---

## 🔧 Configurando o Ambiente de Desenvolvimento

### 1. Fork e Clone

```bash
# Fork no GitHub (clique no botão Fork)
git clone https://github.com/SEU-USUARIO/video-ai-platform.git
cd video-ai-platform
git remote add upstream https://github.com/USUARIO-ORIGINAL/video-ai-platform.git
```

### 2. Crie uma Branch

```bash
git checkout -b feature/sua-feature-aqui
# ou
git checkout -b fix/seu-bug-aqui
```

### 3. Configure o Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Instale com dependências de desenvolvimento
pip install -r requirements.txt
pip install -r requirements-dev.txt  # pytest, black, etc
```

### 4. Configure o Frontend

```bash
cd ../frontend
npm install
npm run dev
```

### 5. Configure Remotion

```bash
cd ../remotion
npm install
npm run build
```

---

## 📝 Processo de Contribuição

### 1. Crie sua Feature/Fix

```bash
# Faça suas mudanças
# Teste localmente
git add .
git commit -m "Tipo: descrição clara da mudança"
```

### Convenção de Commits

Use o padrão **Conventional Commits**:

```
type(scope): subject

body

footer
```

**Types:**
- `feat`: Nova feature
- `fix`: Correção de bug
- `docs`: Documentação
- `style`: Formatação (sem mudança de lógica)
- `refactor`: Refatoração de código
- `perf`: Melhoria de performance
- `test`: Adição de testes
- `chore`: Tarefas de build, CI/CD

**Exemplos:**
```
feat(captions): improve synchronization for accelerated audio
fix(boneco-layout): resolve avatar rendering issue
docs(readme): update installation instructions
```

### 2. Teste suas Mudanças

```bash
# Backend
cd backend
pytest                    # Testes
black .                   # Formatação
python -m flake8 .        # Linting

# Frontend
cd ../frontend
npm run lint              # ESLint
npm run build             # Build test

# Remotion
cd ../remotion
npm run build             # Compilation test
```

### 3. Atualize a Documentação

- Atualize README.md se aplicável
- Adicione comentários em código complexo
- Documente novas variáveis de ambiente em `.env.example`

### 4. Envie seu Pull Request

```bash
git push origin feature/sua-feature-aqui
```

Clique no link que aparece no terminal ou vá para [Pull Requests](../../pulls).

#### Template de Pull Request

```markdown
## Descrição
[Descrição clara do que foi mudado]

## Tipo de Mudança
- [ ] Bug fix (mudança não-breaking)
- [ ] Nova feature (mudança não-breaking)
- [ ] Breaking change
- [ ] Atualização de documentação

## Como foi Testado?
[Descreva os testes que você executou]

## Checklist
- [ ] Meu código segue o style guide do projeto
- [ ] Executei linting/formatação
- [ ] Atualizei a documentação
- [ ] Adicionei testes (se aplicável)
- [ ] Mudanças não quebram builds existentes

## Screenshots/Logs
[Se aplicável]

## Problemas Conhecidos
[Se aplicável]

## Referências
- Closes #[issue number]
```

---

## 📋 Diretrizes de Código

### Python (Backend)

```python
# Use type hints
def process_video(path: str, layout: LayoutType) -> VideoData:
    """
    Processar vídeo e retornar dados.
    
    Args:
        path: Caminho do arquivo de vídeo
        layout: Tipo de layout
        
    Returns:
        Dados do vídeo processado
    """
    pass

# Siga PEP 8
# Máximo 88 caracteres por linha (Black)
# Use f-strings
message = f"Processando {filename} com layout {layout}"
```

### TypeScript (Frontend/Remotion)

```typescript
// Use tipos genéricos
interface VideoProps {
  title: string;
  layout: LayoutType;
  captions: Caption[];
}

const VideoComponent: React.FC<VideoProps> = ({ title, layout, captions }) => {
  // Seu código aqui
};

// Use async/await
async function fetchScenes(videoId: string): Promise<Scene[]> {
  const response = await fetch(`/api/scenes/${videoId}`);
  return response.json();
}
```

---

## 🧪 Testes

Sempre adicione testes para novas features:

### Backend (pytest)

```python
# tests/test_caption_sync.py
def test_caption_synchronization():
    """Testar sincronização de captions"""
    captions = [...]
    result = sync_captions(captions, audio_data)
    assert result.delay < TOLERANCE
```

### Frontend (Jest/React Testing Library)

```typescript
// __tests__/VideoUpload.test.tsx
describe('VideoUpload', () => {
  it('should upload video successfully', async () => {
    const { getByTestId } = render(<VideoUpload />);
    // ... teste aqui
  });
});
```

---

## 📊 Estrutura de Branches

```
main                      ← Production-ready
├── develop              ← Integration branch
│   ├── feature/x-y      ← Novas features
│   ├── fix/x-y          ← Bug fixes
│   └── docs/x-y         ← Documentação
```

---

## 🔄 Mantendo seu Fork Atualizado

```bash
# Fetch das mudanças upstream
git fetch upstream

# Rebase com main upstream
git rebase upstream/main

# Push para seu fork
git push origin main
```

---

## ✅ Checklist Final

Antes de submeter um PR, verifique:

- [ ] Código segue o style guide
- [ ] Testes passam (`npm test` ou `pytest`)
- [ ] Linting passa (`eslint` ou `flake8`)
- [ ] Documentação foi atualizada
- [ ] Commit messages seguem a convenção
- [ ] Não há conflitos com `main`
- [ ] Não há `console.log`/`print` de debug
- [ ] Performance não foi degradada

---

## 🎯 Prioridades

As contribuições mais valiosas agora são:

1. **🔴 Crítico**: Corrigir bugs de sincronização de captions
2. **🔴 Crítico**: Resolver instabilidade do sistema de edição
3. **🟠 Alto**: Testes abrangentes
4. **🟠 Alto**: Documentação detalhada
5. **🟡 Médio**: Novas features (quando bugs críticos resolvidos)

---

## 🎓 Recursos Úteis

- [Documentação FastAPI](https://fastapi.tiangolo.com/)
- [Documentação Next.js](https://nextjs.org/docs)
- [Documentação Remotion](https://www.remotion.dev/docs)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [Git Workflow](https://git-scm.com/book/en/v2)

---

## 📞 Dúvidas?

- 💬 Abra uma [Discussion](../../discussions)
- 🐛 Procure em [Issues existentes](../../issues)
- 📧 Entre em contato via email

---

## 🙏 Obrigado!

Suas contribuições tornaram este projeto melhor. Somos gratos por você estar aqui! 🎉

