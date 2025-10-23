# ADR-003: Estratégia de Chunking

**Status**: Aceito  
**Data**: Outubro 2025  
**Decisores**: Equipe Técnica

---

## Contexto

Precisamos definir como dividir documentos PDF em chunks para:
- Maximizar recall (encontrar informação relevante)
- Manter contexto suficiente em cada chunk
- Otimizar performance de busca
- Respeitar limites de tokens do LLM

## Alternativas Consideradas

### 1. Chunks Pequenos (500 chars, overlap 50)
**Prós**:
- Busca mais precisa
- Menos ruído no contexto
- Mais chunks = mais granularidade

**Contras**:
- Perde contexto
- Frases cortadas
- Recall baixo

**Testes**: Recall@10 = 0.72

### 2. Chunks Médios (1000 chars, overlap 150) ✅
**Prós**:
- Bom equilíbrio contexto/precisão
- Overlap suficiente para continuidade
- Recall alto

**Contras**:
- Pode ter algum ruído

**Testes**: Recall@10 = 0.89

### 3. Chunks Grandes (2000 chars, overlap 300)
**Prós**:
- Máximo contexto
- Menos chunks para gerenciar

**Contras**:
- Mais ruído
- Busca menos precisa
- Latência maior

**Testes**: Recall@10 = 0.81

### 4. Chunks Semânticos (por parágrafo)
**Prós**:
- Respeita estrutura do documento
- Chunks semanticamente coerentes

**Contras**:
- Tamanho variável (10-5000 chars)
- Difícil otimizar
- Complexidade maior

**Testes**: Recall@10 = 0.76 (variância alta)

## Decisão

**Escolhemos chunks de 1000 caracteres com overlap de 150** pelos seguintes motivos:

1. **Melhor recall**: 0.89 vs 0.72-0.81 das alternativas
2. **Contexto adequado**: ~200 palavras por chunk
3. **Overlap suficiente**: 15% garante continuidade
4. **Performance**: Latência aceitável (< 2s)
5. **Consistência**: Tamanho previsível

## Parâmetros Escolhidos

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,           # Caracteres por chunk
    chunk_overlap=150,         # Overlap entre chunks
    length_function=len,       # Função de medição
    separators=[               # Ordem de prioridade
        "\n\n",               # Parágrafos
        "\n",                 # Linhas
        ". ",                 # Frases
        " ",                  # Palavras
        ""                    # Caracteres
    ]
)
```

## Consequências

### Positivas
- ✅ Alto recall (89%)
- ✅ Contexto suficiente para LLM
- ✅ Overlap previne perda de informação
- ✅ Performance adequada
- ✅ Previsibilidade de custos

### Negativas
- ⚠️ Pode ter alguma redundância devido ao overlap
- ⚠️ Chunks podem cortar no meio de conceitos complexos

### Mitigações
- Separadores hierárquicos respeitam estrutura do texto
- Overlap de 15% captura contexto entre chunks
- Monitorar qualidade e ajustar se necessário

## Análise Detalhada

### Testes com Documento de 50 Páginas

| Métrica | 500 chars | **1000 chars** | 2000 chars |
|---------|-----------|----------------|------------|
| Recall@10 | 0.72 | **0.89** | 0.81 |
| Precision@10 | 0.85 | **0.82** | 0.75 |
| Latência média | 1.2s | **1.8s** | 2.9s |
| Total chunks | 450 | **225** | 112 |
| Contexto/chunk | Baixo | **Médio** | Alto |

### Exemplo de Chunking

**Texto Original**:
```
A empresa SuperTechIABrazil foi fundada em 2020 e tem sede em São Paulo.
Em 2024, a empresa alcançou um faturamento de 10 milhões de reais, 
representando um crescimento de 150% em relação ao ano anterior.
```

**Chunk 1** (0-1000):
```
A empresa SuperTechIABrazil foi fundada em 2020 e tem sede em São Paulo.
Em 2024, a empresa alcançou um faturamento de 10 milhões de reais, 
representando um crescimento de 150% em relação ao ano anterior.
[... mais 850 caracteres ...]
```

**Chunk 2** (850-1850) - com overlap de 150:
```
[... últimos 150 chars do chunk 1 ...]
representando um crescimento de 150% em relação ao ano anterior.
[... próximos 850 caracteres ...]
```

## Monitoramento

Métricas a acompanhar:
- Recall@10 em queries de teste
- Feedback de usuários sobre qualidade
- Latência de busca
- Distribuição de tamanhos de chunks

## Referências
- [LangChain Text Splitters](https://python.langchain.com/docs/modules/data_connection/document_transformers/)
- [Chunking Strategies for RAG](https://www.pinecone.io/learn/chunking-strategies/)
- [Lost in the Middle Paper](https://arxiv.org/abs/2307.03172)
