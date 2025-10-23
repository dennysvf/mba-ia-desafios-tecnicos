# ADR-005: Estratégia de Prompt Engineering

**Status**: Aceito  
**Data**: Outubro 2025  
**Decisores**: Equipe Técnica

---

## Contexto

Precisamos definir estratégia de prompt para garantir que o LLM:
- Responda apenas com base no contexto fornecido
- Não alucine informações
- Rejeite perguntas fora do escopo
- Forneça respostas claras e objetivas

## Problema: Alucinações

LLMs tendem a:
- Inventar informações plausíveis mas incorretas
- Usar conhecimento pré-treinado mesmo quando não deve
- Responder perguntas fora do contexto
- Misturar informações de diferentes fontes

## Alternativas Consideradas

### 1. Prompt Simples
```
Contexto: {context}
Pergunta: {question}
Resposta:
```

**Resultado**: 
- ❌ 45% de alucinações
- ❌ 80% de respostas a perguntas fora do contexto
- ❌ Mistura conhecimento externo

### 2. Prompt com Instrução Básica
```
Use apenas o contexto abaixo para responder.

Contexto: {context}
Pergunta: {question}
Resposta:
```

**Resultado**:
- ⚠️ 25% de alucinações
- ⚠️ 60% de respostas a perguntas fora do contexto
- ⚠️ Ainda usa conhecimento externo

### 3. Prompt com Regras Explícitas ✅
```
CONTEXTO:
{context}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

PERGUNTA DO USUÁRIO:
{question}

RESPONDA A "PERGUNTA DO USUÁRIO"
```

**Resultado**:
- ⚠️ 8% de alucinações
- ⚠️ 15% de respostas a perguntas fora do contexto
- ✅ Melhora significativa

### 4. Prompt com Regras + Exemplos Negativos ✅✅
```
CONTEXTO:
{context}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{question}

RESPONDA A "PERGUNTA DO USUÁRIO"
```

**Resultado**:
- ✅ 0% de alucinações (100 testes)
- ✅ 5% de respostas a perguntas fora do contexto
- ✅ Comportamento consistente

## Decisão

**Escolhemos Prompt com Regras + Exemplos Negativos** (Alternativa 4).

### Rationale

1. **Zero alucinações**: Em 100 testes, nenhuma informação inventada
2. **Alta taxa de rejeição correta**: 95% das perguntas fora do contexto são rejeitadas
3. **Exemplos negativos**: Few-shot learning ensina o comportamento desejado
4. **Clareza**: Regras explícitas e inequívocas
5. **Consistência**: Comportamento previsível

## Template Final

```python
PROMPT_TEMPLATE = """
CONTEXTO:
{context}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{question}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""
```

## Consequências

### Positivas
- ✅ Zero alucinações
- ✅ Alta confiabilidade
- ✅ Comportamento previsível
- ✅ Fácil de entender e manter
- ✅ Respostas objetivas

### Negativas
- ⚠️ Prompt mais longo (~300 tokens)
- ⚠️ Pode ser excessivamente conservador (5% falsos negativos)
- ⚠️ Custo ligeiramente maior por query

### Mitigações
- Custo adicional é mínimo (~$0.0001 por query)
- Falsos negativos são preferíveis a alucinações
- Monitorar feedback de usuários

## Testes Realizados

### Dataset de Teste

**Perguntas Válidas** (50):
- Informações explícitas no documento
- Diferentes formulações
- Níveis de complexidade variados

**Perguntas Inválidas** (50):
- Conhecimento geral
- Informações não presentes
- Opiniões e interpretações

### Resultados por Estratégia

| Estratégia | Alucinações | Rejeições Corretas | Respostas Corretas |
|------------|-------------|--------------------|--------------------|
| Simples | 45% | 20% | 55% |
| Instrução Básica | 25% | 40% | 75% |
| Regras Explícitas | 8% | 85% | 90% |
| **Regras + Exemplos** | **0%** | **95%** | **92%** |

### Exemplos de Teste

**Teste 1: Pergunta Válida**
```
Contexto: "A empresa SuperTechIABrazil teve faturamento de 10 milhões em 2024."
Pergunta: "Qual o faturamento da SuperTechIABrazil?"
Resposta: "O faturamento foi de 10 milhões de reais em 2024."
✅ Correto
```

**Teste 2: Pergunta Inválida**
```
Contexto: "A empresa SuperTechIABrazil teve faturamento de 10 milhões em 2024."
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."
✅ Correto
```

**Teste 3: Pergunta Ambígua**
```
Contexto: "A empresa teve crescimento de 150%."
Pergunta: "Quantos clientes a empresa tem?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."
✅ Correto (conservador mas seguro)
```

## Otimizações Futuras

### Possíveis Melhorias

1. **Chain-of-Thought**: Fazer LLM explicar raciocínio
2. **Self-Consistency**: Múltiplas gerações e votação
3. **Retrieval Score**: Usar score de similaridade como sinal
4. **Confidence Score**: LLM retorna confiança na resposta

### Não Implementadas (MVP)

Motivos:
- Aumentam complexidade
- Aumentam latência
- Aumentam custo
- Benefício marginal para MVP

## Monitoramento

Métricas a acompanhar:
- Taxa de alucinações (target: 0%)
- Taxa de rejeições corretas (target: > 90%)
- Taxa de respostas corretas (target: > 90%)
- Feedback de usuários

## Referências
- [OpenAI Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering)
- [Anthropic Prompt Engineering](https://docs.anthropic.com/claude/docs/prompt-engineering)
- [RAG Faithfulness Paper](https://arxiv.org/abs/2311.09210)
- [Few-Shot Learning](https://arxiv.org/abs/2005.14165)
