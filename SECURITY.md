# Security Policy

## Reportando Vulnerabilidades

Se você descobrir uma vulnerabilidade de segurança, **por favor NÃO** abra uma issue pública.

Em vez disso, envie um email para **of.henrique1221@gmail.com** com:

1. Descrição da vulnerabilidade
2. Passos para reproduzir
3. Impacto potencial
4. Qualquer solução proposta

Faremos nosso melhor para:
- Reconhecer sua relatoria dentro de 48 horas
- Fornecer atualizações regulares de progresso
- Reconhecer seus esforços na correção (se desejado)

## Práticas de Segurança

### Desenvolvimento

- ✅ Nunca comite secrets (.env, chaves, etc)
- ✅ Use `.env.example` como template
- ✅ Valide todas as entradas do usuário
- ✅ Use HTTPS em produção
- ✅ Mantenha dependências atualizadas

### Deployment

- ✅ Habilite CORS apenas para domínios confiáveis
- ✅ Use HTTPS/TLS
- ✅ Habilite rate limiting
- ✅ Implemente autenticação
- ✅ Mantenha logs de auditoria

### Variáveis de Ambiente

Nunca exponha:
- API Keys
- Database URLs
- Secret tokens
- Informações sensíveis de usuários

## Dependências Conhecidas

Mantenemos dependências atualizadas. Para verificar vulnerabilidades:

```bash
# Backend
pip check
safety check

# Frontend
npm audit
```

## Versões Suportadas

| Versão | Status | Suporte |
|--------|--------|---------|
| 1.0.x | Atual | ✅ Full |
| 0.9.x | Anterior | ⚠️ Crítico apenas |
| < 0.9 | Desatualizado | ❌ Nenhum |

## Changelog de Segurança

- **2025-04-27**: Projeto público iniciado
- Nenhuma vulnerabilidade crítica relatada ainda

---

Obrigado por ajudar a manter o projeto seguro! 🔒
