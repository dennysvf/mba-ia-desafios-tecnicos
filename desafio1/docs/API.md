# Documentação de APIs Internas

**Versão**: 1.0  
**Data**: Outubro 2025

---

## 1. Módulo: `ingest.py`

### Função Principal

#### `ingest_pdf(pdf_path: str) -> None`

Ingere um documento PDF no banco vetorial.

**Parâmetros**:
- `pdf_path` (str): Caminho para o arquivo PDF

**Retorno**: None

**Exceções**:
- `FileNotFoundError`: PDF não encontrado
- `IngestionError`: Erro durante processamento
- `ConnectionError`: Falha na conexão com banco

**Exemplo**:
```python
from src.ingest import ingest_pdf

ingest_pdf("document.pdf")
# Output: "Ingestão concluída com sucesso! 225 chunks processados."
```

---

## 2. Módulo: `search.py`

### Função Principal

#### `semantic_search(query: str, k: int = 10) -> List[Tuple[Document, float]]`

Realiza busca semântica no banco vetorial.

**Parâmetros**:
- `query` (str): Pergunta do usuário
- `k` (int, opcional): Número de resultados. Default: 10

**Retorno**: 
- `List[Tuple[Document, float]]`: Lista de (documento, score de similaridade)

**Exceções**:
- `SearchError`: Erro durante busca
- `ConnectionError`: Falha na conexão com banco

**Exemplo**:
```python
from src.search import semantic_search

results = semantic_search("Qual o faturamento?", k=5)
for doc, score in results:
    print(f"Score: {score:.3f}")
    print(f"Texto: {doc.page_content[:100]}...")
```

**Estrutura do Document**:
```python
Document(
    page_content="Texto do chunk...",
    metadata={
        "source": "document.pdf",
        "page": 5,
        "chunk_id": 42
    }
)
```

---

## 3. Módulo: `chat.py`

### Função Principal

#### `process_query(query: str) -> str`

Processa uma pergunta e retorna resposta baseada em RAG.

**Parâmetros**:
- `query` (str): Pergunta do usuário

**Retorno**:
- `str`: Resposta gerada pelo LLM

**Exceções**:
- `LLMError`: Erro ao chamar LLM
- `SearchError`: Erro na busca semântica

**Exemplo**:
```python
from src.chat import process_query

response = process_query("Qual o faturamento da empresa?")
print(response)
# Output: "O faturamento foi de 10 milhões de reais."
```

### Função Auxiliar

#### `build_prompt(context: str, question: str) -> str`

Constrói o prompt para o LLM.

**Parâmetros**:
- `context` (str): Contexto recuperado da busca
- `question` (str): Pergunta do usuário

**Retorno**:
- `str`: Prompt formatado

**Exemplo**:
```python
from src.chat import build_prompt

context = "A empresa teve faturamento de 10 milhões."
question = "Qual o faturamento?"
prompt = build_prompt(context, question)
```

---

## 4. Configuração

### Variáveis de Ambiente

```bash
# Provider de IA (openai ou gemini)
PROVIDER=openai

# OpenAI
OPENAI_API_KEY=sk-...

# Google Gemini
GOOGLE_API_KEY=AIza...

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/vectordb

# Opcional
COLLECTION_NAME=documents
CHUNK_SIZE=1000
CHUNK_OVERLAP=150
```

### Constantes

```python
# ingest.py
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150
COLLECTION_NAME = "documents"

# search.py
DEFAULT_K = 10
SCORE_THRESHOLD = 0.0

# chat.py
MAX_CONTEXT_LENGTH = 4000
```

---

## 5. Estruturas de Dados

### Document

```python
from langchain_core.documents import Document

doc = Document(
    page_content="Texto do documento...",
    metadata={
        "source": str,      # Caminho do arquivo
        "page": int,        # Número da página
        "chunk_id": int     # ID do chunk
    }
)
```

### Embedding Vector

```python
# OpenAI text-embedding-3-small
vector: List[float]  # 1536 dimensões

# Gemini embedding-001
vector: List[float]  # 768 dimensões
```

---

## 6. Tratamento de Erros

### Hierarquia de Exceções

```python
class RAGException(Exception):
    """Exceção base do sistema RAG"""
    pass

class IngestionError(RAGException):
    """Erro durante ingestão de PDF"""
    pass

class SearchError(RAGException):
    """Erro durante busca semântica"""
    pass

class LLMError(RAGException):
    """Erro ao chamar LLM"""
    pass
```

### Exemplo de Uso

```python
from src.ingest import ingest_pdf, IngestionError

try:
    ingest_pdf("document.pdf")
except FileNotFoundError:
    print("PDF não encontrado")
except IngestionError as e:
    print(f"Erro na ingestão: {e}")
except Exception as e:
    print(f"Erro inesperado: {e}")
```

---

## 7. Logging

### Configuração

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)
```

### Níveis de Log

- `DEBUG`: Detalhes de execução
- `INFO`: Progresso normal
- `WARNING`: Situações anormais
- `ERROR`: Erros que impedem operação
- `CRITICAL`: Falhas sistêmicas

### Exemplo

```python
logger.info("Iniciando ingestão do PDF")
logger.debug(f"Processando chunk {i}/{total}")
logger.error(f"Falha ao conectar ao banco: {error}")
```

---

## 8. Performance

### Benchmarks Esperados

| Operação | Latência | Throughput |
|----------|----------|------------|
| Ingestão (50 páginas) | ~30s | 1.7 pág/s |
| Busca semântica | <2s | 5 queries/s |
| Geração de resposta | <3s | 3 queries/s |
| Pipeline completo | <5s | 2 queries/s |

### Otimizações

```python
# Batch processing para ingestão
batch_size = 100
for i in range(0, len(chunks), batch_size):
    batch = chunks[i:i+batch_size]
    vector_store.add_documents(batch)

# Cache de embeddings (futuro)
@lru_cache(maxsize=1000)
def get_embedding(text: str) -> List[float]:
    return embeddings.embed_query(text)
```

---

## 9. Testes

### Testes Unitários

```python
import pytest
from src.search import semantic_search

def test_semantic_search():
    results = semantic_search("test query", k=5)
    assert len(results) <= 5
    assert all(isinstance(score, float) for _, score in results)
    assert all(0 <= score <= 1 for _, score in results)
```

### Testes de Integração

```python
def test_full_pipeline():
    # Ingestão
    ingest_pdf("test.pdf")
    
    # Busca
    results = semantic_search("test query")
    assert len(results) > 0
    
    # Chat
    response = process_query("test query")
    assert isinstance(response, str)
    assert len(response) > 0
```

---

## 10. Exemplos de Uso

### Exemplo Completo

```python
import os
from dotenv import load_dotenv
from src.ingest import ingest_pdf
from src.chat import process_query

# Configuração
load_dotenv()

# 1. Ingestão (executar uma vez)
print("Ingerindo PDF...")
ingest_pdf("document.pdf")

# 2. Consultas
queries = [
    "Qual o faturamento da empresa?",
    "Quantos funcionários tem?",
    "Qual é a capital da França?"  # Fora do contexto
]

for query in queries:
    print(f"\nPERGUNTA: {query}")
    response = process_query(query)
    print(f"RESPOSTA: {response}")
```

### Saída Esperada

```
Ingerindo PDF...
Ingestão concluída com sucesso! 225 chunks processados.

PERGUNTA: Qual o faturamento da empresa?
RESPOSTA: O faturamento foi de 10 milhões de reais.

PERGUNTA: Quantos funcionários tem?
RESPOSTA: A empresa possui 150 funcionários.

PERGUNTA: Qual é a capital da França?
RESPOSTA: Não tenho informações necessárias para responder sua pergunta.
```
