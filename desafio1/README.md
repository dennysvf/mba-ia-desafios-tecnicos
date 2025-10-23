# Sistema de Busca Semântica com RAG

Sistema de Retrieval Augmented Generation (RAG) que permite fazer perguntas sobre documentos PDF e receber respostas baseadas exclusivamente no conteúdo do documento.

## 🎯 Objetivo

- **Ingestão**: Ler arquivo PDF e salvar informações em PostgreSQL com pgVector
- **Busca**: Permitir perguntas via CLI com respostas baseadas apenas no conteúdo do PDF

## 🛠️ Tecnologias

- **Linguagem**: Python 3.10+
- **Framework**: LangChain
- **Banco de Dados**: PostgreSQL 16 + pgVector
- **Container**: Docker & Docker Compose
- **Embeddings**: OpenAI (text-embedding-3-small) ou Google Gemini (embedding-001)
- **LLM**: OpenAI (gpt-4o-mini) ou Google Gemini (gemini-2.0-flash-exp)

## 📋 Pré-requisitos

- Python 3.10 ou superior
- Docker e Docker Compose
- API Key da OpenAI ou Google Gemini

## 🔑 Como Obter API Keys

### OpenAI
1. Acesse: https://platform.openai.com/api-keys
2. Faça login ou crie uma conta
3. Clique em "Create new secret key"
4. Copie a chave gerada

### Google Gemini
1. Acesse: https://makersuite.google.com/app/apikey
2. Faça login com conta Google
3. Clique em "Create API Key"
4. Copie a chave gerada

## ⚡ Quick Start

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
# Edite .env e adicione suas API keys
docker compose up -d
python src/ingest.py
python src/chat.py
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edite .env e adicione suas API keys
docker compose up -d
python src/ingest.py
python src/chat.py
```

## 🚀 Instalação Detalhada

### 1. Crie e ative o ambiente virtual

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Instale as dependências
```bash
pip install -r requirements.txt
```

### 3. Configure as variáveis de ambiente

Copie o arquivo `.env.example` para `.env`:

**Windows (PowerShell):**
```bash
copy .env.example .env
```

**Linux/Mac:**
```bash
cp .env.example .env
```

Edite o arquivo `.env` e adicione suas API keys:
```env
PROVIDER=openai
OPENAI_API_KEY=sk-sua-chave-aqui
GOOGLE_API_KEY=sua-chave-aqui
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/vectordb
```

## 📦 Estrutura do Projeto

```
desafio1/
├── docker-compose.yml      # Configuração PostgreSQL + pgVector
├── requirements.txt        # Dependências Python
├── .env.example           # Template de variáveis de ambiente
├── .gitignore             # Arquivos ignorados pelo git
├── src/
│   ├── __init__.py        # Pacote Python
│   ├── ingest.py          # Script de ingestão do PDF
│   ├── search.py          # Script de busca semântica
│   └── chat.py            # CLI para interação com usuário
├── document.pdf           # PDF para ingestão
├── docs/                  # Documentação completa
│   ├── PRD.md
│   ├── ARCHITECTURE.md
│   ├── RESEARCH.md
│   ├── TASKS.md
│   └── adr/
└── README.md              # Este arquivo
```

## ▶️ Ordem de Execução

### 1️⃣ Subir o banco de dados

```bash
docker compose up -d
```

Verifique se o banco está rodando:
```bash
docker compose ps
```

### 2️⃣ Executar ingestão do PDF

```bash
python src/ingest.py
```

**Saída esperada:**
```
============================================================
🚀 INICIANDO INGESTÃO DE PDF
============================================================
📄 Carregando PDF: document.pdf
✅ PDF carregado: 10 páginas
✂️  Dividindo em chunks (tamanho: 1000, overlap: 150)...
✅ Criados 225 chunks
🤖 Usando provider: openai
💾 Armazenando embeddings no PostgreSQL...
✅ Ingestão concluída com sucesso!
   Total de chunks processados: 225
============================================================
```

### 3️⃣ Rodar o chat

```bash
python src/chat.py
```

**Exemplo de uso:**
```
============================================================
💬 CHAT INTERATIVO - Sistema RAG
============================================================
🤖 Provider: openai
💡 Digite 'exit', 'quit' ou 'sair' para encerrar
============================================================

Faça sua pergunta: Qual o faturamento da Empresa SuperTechIABrazil?

PERGUNTA: Qual o faturamento da Empresa SuperTechIABrazil?
RESPOSTA: O faturamento foi de 10 milhões de reais.

------------------------------------------------------------

Faça sua pergunta: Qual é a capital da França?

PERGUNTA: Qual é a capital da França?
RESPOSTA: Não tenho informações necessárias para responder sua pergunta.

------------------------------------------------------------

Faça sua pergunta: exit
👋 Encerrando chat. Até logo!
```

## 🔄 Trocar Provider (OpenAI ↔ Gemini)

Para trocar entre OpenAI e Gemini, edite o arquivo `.env`:

```env
# Para usar OpenAI
PROVIDER=openai

# Para usar Gemini
PROVIDER=gemini
```

**Nota**: Ao trocar de provider, é necessário reingerir o PDF, pois os embeddings têm dimensões diferentes.

## 📝 Exemplos de Perguntas

### ✅ Perguntas Válidas (dentro do contexto)
- "Qual o faturamento da Empresa SuperTechIABrazil?"
- "Quantos funcionários a empresa tem?"
- "Onde fica a sede da empresa?"

### ❌ Perguntas Inválidas (fora do contexto)
- "Qual é a capital da França?"
- "Quantos clientes temos em 2024?"
- "Você acha isso bom ou ruim?"

**Resposta padrão para perguntas fora do contexto:**
```
Não tenho informações necessárias para responder sua pergunta.
```

## 🐛 Troubleshooting

### Erro: "OPENAI_API_KEY não encontrada"
- Verifique se o arquivo `.env` existe
- Verifique se a variável `OPENAI_API_KEY` está configurada
- Certifique-se de que o arquivo `.env` está no diretório raiz

### Erro: "Arquivo PDF não encontrado"
- Verifique se o arquivo `document.pdf` existe no diretório raiz
- Verifique o nome do arquivo (deve ser exatamente `document.pdf`)

### Erro: "Connection refused" ao conectar ao banco
- Verifique se o Docker está rodando: `docker compose ps`
- Suba o banco novamente: `docker compose up -d`
- Aguarde alguns segundos para o banco inicializar

### Erro: "relation does not exist"
- Execute a ingestão primeiro: `python src/ingest.py`
- Isso criará as tabelas necessárias no banco

### Banco de dados não inicia
```bash
# Parar containers
docker compose down

# Remover volumes (CUIDADO: apaga dados)
docker compose down -v

# Subir novamente
docker compose up -d
```

## 🧪 Testes

### Testar busca semântica
```bash
python src/search.py
```

### Verificar banco de dados
```bash
docker compose exec postgres psql -U postgres -d vectordb -c "\dt"
```

## 📚 Documentação Adicional

Para documentação técnica completa, consulte:

- **PRD**: `docs/PRD.md` - Requisitos do produto
- **Arquitetura**: `docs/ARCHITECTURE.md` - Arquitetura do sistema
- **Pesquisa**: `docs/RESEARCH.md` - Pesquisa técnica e benchmarks
- **Tasks**: `docs/TASKS.md` - Checklist completo de implementação
- **ADRs**: `docs/adr/` - Decisões arquiteturais

## 🔒 Segurança

- ⚠️ **Nunca** commite o arquivo `.env` com suas API keys
- ⚠️ Mantenha suas API keys em segredo
- ⚠️ Use `.gitignore` para proteger arquivos sensíveis

## 📄 Licença

Este projeto foi desenvolvido como parte de um desafio técnico do MBA em IA.

---

**Desenvolvido com ❤️ usando LangChain e pgVector**
