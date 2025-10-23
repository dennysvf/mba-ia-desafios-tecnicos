# Arquitetura do Sistema RAG

**Versão**: 1.0 | **Data**: Outubro 2025

---

## 1. Visão Geral

Sistema RAG que permite consultas semânticas sobre PDFs usando embeddings vetoriais e LLMs.

### Diagrama de Componentes

```mermaid
graph TB
    CLI[CLI Interface] --> CHAT[chat.py]
    CHAT --> SEARCH[search.py]
    INGEST[ingest.py] --> LOADER[PDF Loader]
    LOADER --> SPLITTER[Text Splitter]
    SPLITTER --> EMB[Embeddings]
    EMB --> VECTOR[PGVector]
    VECTOR --> PG[(PostgreSQL)]
    SEARCH --> VECTOR
    SEARCH --> LLM[LLM Model]
    EMB -.-> API[OpenAI/Gemini]
    LLM -.-> API
```

---

## 2. Componentes

### 2.1 Ingestão (`ingest.py`)
- Carrega PDF com `PyPDFLoader`
- Divide em chunks (1000 chars, overlap 150)
- Gera embeddings
- Armazena no pgVector

### 2.2 Busca (`search.py`)
- Vetoriza query
- Busca top-k chunks similares
- Retorna documentos ranqueados

### 2.3 Chat (`chat.py`)
- Interface CLI interativa
- Orquestra fluxo RAG
- Formata respostas

---

## 3. Stack Tecnológico

```yaml
Linguagem: Python 3.10+
Framework: LangChain
Database: PostgreSQL 16 + pgVector
Container: Docker Compose
Providers: OpenAI, Google Gemini
```

---

## 4. Modelo de Dados

```sql
CREATE EXTENSION vector;

CREATE TABLE langchain_pg_embedding (
    id UUID PRIMARY KEY,
    embedding VECTOR(1536),
    document TEXT,
    cmetadata JSONB
);

CREATE INDEX ON langchain_pg_embedding 
USING hnsw (embedding vector_cosine_ops);
```

---

## 5. Fluxos

### Ingestão
```
PDF → Loader → Splitter → Embeddings → PGVector → PostgreSQL
```

### Consulta
```
Query → Embeddings → Similarity Search → Prompt + Context → LLM → Response
```

---

## 6. Segurança

- API keys em variáveis de ambiente
- Validação de entrada
- Rate limiting
- Logs sem dados sensíveis
