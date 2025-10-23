# Desafios Técnicos - MBA em IA

Repositório contendo desafios técnicos desenvolvidos durante o MBA em Inteligência Artificial.

## 📁 Estrutura do Repositório

```
desafios-tecnicos/
├── desafio1/          # Sistema de Busca Semântica com RAG
└── README.md          # Este arquivo
```

---

## 🔍 Desafio 1: Sistema de Busca Semântica com RAG

Sistema de Retrieval Augmented Generation (RAG) que permite fazer perguntas sobre documentos PDF e receber respostas baseadas exclusivamente no conteúdo do documento.

### 🎯 Descrição

O sistema possui duas funcionalidades principais:
- **Ingestão**: Processa arquivos PDF e armazena embeddings em PostgreSQL com pgVector
- **Chat Interativo**: Interface CLI para fazer perguntas sobre o conteúdo do PDF

### 🛠️ Tecnologias Utilizadas

- Python 3.10+ com LangChain
- PostgreSQL 16 + pgVector
- Docker & Docker Compose
- OpenAI ou Google Gemini (embeddings e LLM)

### 📋 Pré-requisitos

- Python 3.10 ou superior
- Docker e Docker Compose
- API Key da OpenAI ou Google Gemini

### ⚡ Quick Start

```bash
cd desafio1
python -m venv venv
venv\Scripts\activate  # Windows | source venv/bin/activate (Linux/Mac)
pip install -r requirements.txt
copy .env.example .env  # Windows | cp .env.example .env (Linux/Mac)
# Edite .env e adicione suas API keys
docker compose up -d
python src/ingest.py
python src/chat.py
```

### 📖 Documentação Completa

Para instruções detalhadas de instalação, configuração e uso, consulte:

**➡️ [README do Desafio 1](./desafio1/README.md)**

---

## 📄 Licença

Este projeto foi desenvolvido como parte de um desafio técnico do MBA em IA.
