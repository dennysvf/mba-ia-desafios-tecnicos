# Diagramas do Sistema

## 1. Fluxo de Ingestão

```mermaid
flowchart TD
    Start([Início]) --> LoadPDF[Carregar PDF]
    LoadPDF --> ExtractText[Extrair Texto]
    ExtractText --> Split[Dividir em Chunks<br/>1000 chars, overlap 150]
    Split --> GenEmbed[Gerar Embeddings]
    GenEmbed --> StoreDB[(Armazenar no PostgreSQL)]
    StoreDB --> End([Fim])
    
    style Start fill:#90EE90
    style End fill:#90EE90
    style StoreDB fill:#87CEEB
```

## 2. Fluxo de Consulta (RAG)

```mermaid
flowchart TD
    Start([Usuário faz pergunta]) --> VectorizeQ[Vetorizar Query]
    VectorizeQ --> Search[Busca Semântica<br/>Top-10 chunks]
    Search --> BuildPrompt[Montar Prompt<br/>Contexto + Regras + Pergunta]
    BuildPrompt --> CallLLM[Chamar LLM]
    CallLLM --> FormatResp[Formatar Resposta]
    FormatResp --> Display[Exibir ao Usuário]
    Display --> Continue{Continuar?}
    Continue -->|Sim| Start
    Continue -->|Não| End([Fim])
    
    style Start fill:#90EE90
    style End fill:#90EE90
    style CallLLM fill:#FFD700
```

## 3. Arquitetura de Componentes

```mermaid
graph TB
    subgraph "User Interface"
        CLI[CLI - chat.py]
    end
    
    subgraph "Application Layer"
        INGEST[ingest.py]
        SEARCH[search.py]
        CHAT[chat.py]
    end
    
    subgraph "LangChain Framework"
        LOADER[PyPDFLoader]
        SPLITTER[RecursiveCharacterTextSplitter]
        EMB[Embeddings<br/>OpenAI/Gemini]
        VECTOR[PGVector]
        LLM[LLM<br/>GPT-4o-mini/Gemini]
    end
    
    subgraph "Data Layer"
        PG[(PostgreSQL<br/>+ pgVector)]
        PDF[document.pdf]
    end
    
    subgraph "External APIs"
        OPENAI[OpenAI API]
        GEMINI[Google Gemini API]
    end
    
    CLI --> CHAT
    CHAT --> SEARCH
    INGEST --> LOADER
    LOADER --> PDF
    LOADER --> SPLITTER
    SPLITTER --> EMB
    EMB --> VECTOR
    VECTOR --> PG
    SEARCH --> VECTOR
    SEARCH --> LLM
    EMB -.->|API Call| OPENAI
    EMB -.->|API Call| GEMINI
    LLM -.->|API Call| OPENAI
    LLM -.->|API Call| GEMINI
    
    style CLI fill:#E6E6FA
    style PG fill:#87CEEB
    style OPENAI fill:#FFE4B5
    style GEMINI fill:#FFE4B5
```

## 4. Sequência de Ingestão

```mermaid
sequenceDiagram
    participant User
    participant Ingest
    participant PDFLoader
    participant Splitter
    participant Embeddings
    participant VectorStore
    participant PostgreSQL
    
    User->>Ingest: python ingest.py
    Ingest->>PDFLoader: load("document.pdf")
    PDFLoader-->>Ingest: List[Document]
    
    Ingest->>Splitter: split_documents(docs)
    Splitter-->>Ingest: List[Chunk] (1000 chars)
    
    loop Para cada chunk
        Ingest->>Embeddings: embed_documents([chunk])
        Embeddings->>API: API call
        API-->>Embeddings: vector[1536]
        Embeddings-->>Ingest: embedding
    end
    
    Ingest->>VectorStore: add_documents(chunks)
    VectorStore->>PostgreSQL: INSERT INTO langchain_pg_embedding
    PostgreSQL-->>VectorStore: Success
    VectorStore-->>Ingest: Success
    
    Ingest-->>User: "Ingestão concluída com sucesso!"
```

## 5. Sequência de Consulta

```mermaid
sequenceDiagram
    participant User
    participant Chat
    participant Search
    participant VectorStore
    participant LLM
    participant API
    
    User->>Chat: Digite pergunta
    Chat->>Search: semantic_search(query, k=10)
    
    Search->>VectorStore: similarity_search_with_score(query)
    VectorStore->>API: embed_query(query)
    API-->>VectorStore: query_vector
    VectorStore->>VectorStore: Busca HNSW no PostgreSQL
    VectorStore-->>Search: List[(Document, score)]
    
    Search-->>Chat: Top-10 documentos
    Chat->>Chat: build_prompt(context, question)
    
    Chat->>LLM: generate(prompt)
    LLM->>API: API call
    API-->>LLM: response_text
    LLM-->>Chat: response
    
    Chat->>Chat: format_response(response)
    Chat-->>User: PERGUNTA: ...\nRESPOSTA: ...
```

## 6. Modelo de Dados

```mermaid
erDiagram
    COLLECTION ||--o{ EMBEDDING : contains
    
    COLLECTION {
        uuid id PK
        varchar name UK
        jsonb metadata
        timestamp created_at
    }
    
    EMBEDDING {
        uuid id PK
        uuid collection_id FK
        vector embedding
        text document
        jsonb metadata
        varchar custom_id
        timestamp created_at
    }
```

## 7. Fluxo de Decisão do LLM

```mermaid
flowchart TD
    Start([Recebe Prompt]) --> Analyze[Analisa Contexto]
    Analyze --> HasInfo{Informação<br/>no contexto?}
    
    HasInfo -->|Sim| Extract[Extrai Informação]
    Extract --> Generate[Gera Resposta]
    Generate --> End1([Retorna Resposta])
    
    HasInfo -->|Não| Reject[Aplica Regra de Rejeição]
    Reject --> End2([Retorna: Não tenho informações...])
    
    style Start fill:#90EE90
    style End1 fill:#90EE90
    style End2 fill:#FFB6C1
    style HasInfo fill:#FFD700
```

## 8. Deployment Architecture

```mermaid
graph TB
    subgraph "Docker Environment"
        subgraph "Container: PostgreSQL"
            PG[(PostgreSQL 16<br/>+ pgVector)]
            VOL[Volume: pgdata]
        end
    end
    
    subgraph "Host Machine"
        subgraph "Python Environment"
            VENV[Virtual Env<br/>Python 3.10+]
            INGEST[ingest.py]
            CHAT[chat.py]
            SEARCH[search.py]
        end
        
        ENV[.env<br/>API Keys]
        PDF[document.pdf]
    end
    
    subgraph "External Services"
        OPENAI[OpenAI API]
        GEMINI[Gemini API]
    end
    
    VENV --> INGEST
    VENV --> CHAT
    VENV --> SEARCH
    INGEST --> PG
    CHAT --> PG
    SEARCH --> PG
    PG --> VOL
    INGEST -.-> ENV
    CHAT -.-> ENV
    INGEST --> PDF
    INGEST -.-> OPENAI
    INGEST -.-> GEMINI
    CHAT -.-> OPENAI
    CHAT -.-> GEMINI
    
    style PG fill:#87CEEB
    style VOL fill:#D3D3D3
    style ENV fill:#FFE4B5
    style OPENAI fill:#FFB6C1
    style GEMINI fill:#FFB6C1
```

## 9. Fluxo de Erro e Retry

```mermaid
flowchart TD
    Start([Chamada API]) --> Try[Tenta Executar]
    Try --> Success{Sucesso?}
    
    Success -->|Sim| End1([Retorna Resultado])
    
    Success -->|Não| CheckRetry{Tentativas<br/>< 3?}
    CheckRetry -->|Sim| Wait[Aguarda<br/>Exponencial Backoff]
    Wait --> Try
    
    CheckRetry -->|Não| Log[Loga Erro]
    Log --> Fallback{Tem<br/>Fallback?}
    
    Fallback -->|Sim| UseFallback[Usa Provider Alternativo]
    UseFallback --> End2([Retorna Resultado])
    
    Fallback -->|Não| Error[Lança Exceção]
    Error --> End3([Erro para Usuário])
    
    style Start fill:#90EE90
    style End1 fill:#90EE90
    style End2 fill:#FFD700
    style End3 fill:#FF6B6B
```
