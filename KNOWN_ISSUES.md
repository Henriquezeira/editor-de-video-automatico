# 🐛 Problemas Conhecidos

Lista de bugs, limitações e problemas identificados no **Video AI Platform**.

---

## 🔴 Críticos (Afetam Funcionalidade Principal)

### 1. Sincronização de Captions Desalinhada

**Status**: 🔴 Crítico  
**Área**: Renderização de vídeos  
**Descrição**: Captions podem não sincronizar corretamente com o áudio, especialmente:
- Quando o áudio é acelerado (1.25x, 1.5x, 2x)
- Em vídeos com múltiplas camadas de áudio
- Após edição de cenas

**Sintomas**:
- Caption aparece antes ou depois do tempo esperado
- Atraso aumenta ao longo do vídeo
- Captions podem ficar "presos" em um timestamp

**Impacto**: Alto - Vídeos gerados têm qualidade prejudicada

**Workaround Temporário**:
```
1. Use áudio com velocidade normal (1.0x)
2. Não faça edições complexas de cenas
3. Use layouts simples (A, D) em vez de BONECO/Split
```

**PR/Issue Relacionado**: [#42](../../issues/42), [#58](../../issues/58)

---

### 2. Sistema de Edição Automática Instável

**Status**: 🔴 Crítico  
**Área**: Backend - Processamento de Cenas  
**Descrição**: Mudanças feitas no painel de edição nem sempre são persistidas:
- Alterações de texto em captions desaparecem após salvar
- Mudanças de layout não são aplicadas na renderização
- Editor pode corromper dados em casos específicos

**Sintomas**:
```
1. Edita texto de um caption
2. Clica "Salvar"
3. Recarrega página
4. Mudança foi perdida ❌
```

**Causa Raiz**: 
- Inconsistência no estado entre frontend e backend
- Cache não é invalidado corretamente
- Transações de banco de dados incompletas

**Impacto**: Crítico - Perda de trabalho do usuário

**Workaround Temporário**:
```
1. Anote suas mudanças
2. Após editar, aguarde 5 segundos antes de sair
3. Recarregue e confirme que mudanças foram salvas
```

**PR/Issue Relacionado**: [#31](../../issues/31), [#45](../../issues/45)

---

### 3. Corrupção de Dados em Vídeos Longos

**Status**: 🔴 Crítico  
**Área**: Processamento de vídeos longos  
**Descrição**: Vídeos com mais de 10 minutos podem ter dados corrompidos durante processamento

**Sintomas**:
- Renderização falha silenciosamente
- Captions faltando na segunda metade do vídeo
- Erro: `Memory overflow in caption processor`

**Condições**:
- Vídeos > 10 minutos de duração
- Com mais de 500 captions
- Em máquinas com RAM limitada

**Impacto**: Alto - Inviabiliza processamento de vídeos longos

**Workaround Temporário**:
```
Divida o vídeo em segmentos menores (< 10 min)
Processe cada um separadamente
```

---

## 🟠 Altos (Degradam Experiência)

### 4. Layout BONECO Não Renderiza

**Status**: 🟠 Alto  
**Área**: Remotion - Layout BONECO  
**Descrição**: Avatar não aparece corretamente em 40% dos casos

**Sintomas**:
- Avatar fica com dimensões 0x0
- Texto aparece pero sem imagem
- Em ocasiões, causa erro crítico

**Aparece em**:
- Especialmente com imagens SVG
- Quando múltiplos BONECO layouts consecutivos

**Impacto**: Médio - Features específicas quebram

**PR/Issue Relacionado**: [#67](../../issues/67)

---

### 5. Split Screen com Alinhamento Errado

**Status**: 🟠 Alto  
**Área**: Remotion - Layout Split/SplitVertical  
**Descrição**: Texto não alinha corretamente no layout split

**Sintomas**:
- Texto "flutua" na primeira renderização
- Após reload, posição pode mudar
- Em resoluções diferentes, comportamento inconsistente

**Impacto**: Médio - Layout não fica profissional

---

### 6. Transcrição com Caracteres Especiais

**Status**: 🟠 Alto  
**Área**: Backend - Whisper  
**Descrição**: Transcrição falha com caracteres especiais ou emojis

**Sintomas**:
- Erro: `Invalid character encoding`
- Whisper retorna output incompleto
- Captions faltam em segmentos com emojis

**Causa**: Não há conversão UTF-8 adequada

**Impacto**: Médio - Afeta alguns usuários

---

## 🟡 Médios (Problemas Menores)

### 7. UI Não Atualiza em Tempo Real

**Status**: 🟡 Médio  
**Área**: Frontend - React State  
**Descrição**: Progress bar e status não atualizam durante renderização

**Sintomas**:
- Progress bar fica em 0% mesmo que processamento esteja ocorrendo
- Mensagem de status desatualizada
- Usuário não sabe se aplicação respondeu

**Workaround**: Abra DevTools, verá requisições acontecendo

**Impacto**: Baixo - UX confusa

---

### 8. Alguns Layouts Não Ficam Responsivos

**Status**: 🟡 Médio  
**Área**: CSS/Tailwind  
**Descrição**: Layouts C+, F, G quebram em resoluções mobile

**Sintomas**:
- Texto sai da tela
- Ícones sobrepõem captions
- Layout fica ilegível em celular

**Impacto**: Baixo - Pode ser workaround com CSS

---

### 9. Latência Alta em Renderização Primeira

**Status**: 🟡 Médio  
**Área**: Remotion - Cold Start  
**Descrição**: Primeira renderização é muito lenta (30-60s)

**Causa**: Remotion precisa compilar tudo na primeira vez

**Impacto**: Baixo - Ocorre uma vez

---

## 🟢 Menores (Cosméticos)

### 10. Tooltip Cortado em Alguns Browsers

**Status**: 🟢 Menor  
**Área**: Frontend - UI  
**Descrição**: Tooltip aparece cortado em Firefox/Safari

---

### 11. Typo em Mensagem de Erro

**Status**: 🟢 Menor  
**Área**: Backend - Error Messages  
**Descrição**: Mensagem diz "Capiton" em vez de "Caption"

---

## 📊 Matriz de Severidade

| Severidade | Quantidade | Prioridade | Impacto |
|-----------|-----------|-----------|---------|
| 🔴 Crítico | 3 | P0 | Quebra funcionalidade |
| 🟠 Alto | 4 | P1 | Degrada UX |
| 🟡 Médio | 3 | P2 | Confuso |
| 🟢 Menor | 2 | P3 | Cosmético |

---

## 📈 Roadmap de Correções

### Próximas 2 Semanas (P0)
- [ ] Corrigir sincronização de captions (principal issue)
- [ ] Refatorar sistema de edição (validação de estado)
- [ ] Testes para corrupção de dados longos

### Próximos 30 dias (P1)
- [ ] Renderização de BONECO layout
- [ ] Alinhamento em Split Screen
- [ ] Suporte a caracteres especiais

### Próximos 90 dias (P2/P3)
- [ ] UI em tempo real
- [ ] Responsividade mobile
- [ ] Performance cold start

---

## 🔍 Como Reportar um Novo Problema

Se você encontrou um bug não listado aqui:

1. Verifique este documento
2. Procure em [Issues Abertas](../../issues)
3. [Abra um novo Issue](../../issues/new) com:
   - Título descritivo
   - Passos para reproduzir
   - Comportamento esperado vs. atual
   - Screenshots/logs
   - Seu ambiente (OS, versões, etc)

---

## ✅ Como Ajudar

Procuramos ajuda especificamente com:

1. **Testes**: Reproduza issues e confirme
2. **Debugging**: Levante logs e trace execution
3. **Fixes**: Implemente correções com PRs
4. **Documentation**: Documente workarounds

Veja [CONTRIBUTING.md](./CONTRIBUTING.md) para detalhes.

---

**Última atualização**: Abril 2026  
**Total de Issues**: 12 conhecidos  
**Corrigidos neste mês**: 2
