# Tasks do Projeto - Checklist Completo

**Baseado em**: desafio.md  
**Status**: Em Planejamento  
**Data**: Outubro 2025

---

## ✅ Fase 1: Documentação (CONCLUÍDA)

- [x] Criar estrutura de documentação (docs/)
- [x] Criar PRD (Product Requirements Document)
- [x] Criar ARCHITECTURE.md
- [x] Criar RESEARCH.md
- [x] Criar ADRs (Architecture Decision Records)
- [x] Criar diagramas do sistema
- [x] Criar API.md

---

## 📋 Fase 2: Estrutura do Projeto (PENDENTE)

### 2.1 Estrutura de Diretórios
- [ ] Criar diretório `src/`
- [ ] Criar diretório raiz do projeto

### 2.2 Arquivos de Configuração
- [ ] Criar `docker-compose.yml`
- [ ] Criar `requirements.txt` com dependências
- [ ] Criar `.env.example` com template de variáveis
- [ ] Criar `.gitignore`
- [ ] Criar `README.md` com instruções de execução

### 2.3 Documento de Teste
- [ ] Criar ou obter `document.pdf` para ingestão

---

## 🐳 Fase 3: Infraestrutura (PENDENTE)

### 3.1 Docker Compose
- [ ] Configurar serviço PostgreSQL 16
- [ ] Configurar extensão pgVector
- [ ] Configurar variáveis de ambiente do banco
- [ ] Configurar volume para persistência de dados
- [ ] Configurar porta 5432
- [ ] Testar: `docker compose up -d`

### 3.2 Banco de Dados
- [ ] Verificar criação automática da extensão pgVector
- [ ] Verificar criação das tabelas do LangChain
- [ ] Testar conexão com banco

---

## 📦 Fase 4: Dependências Python (PENDENTE)

### 4.1 Requirements.txt - Pacotes Obrigatórios
- [ ] `langchain` - Framework principal
- [ ] `langchain-postgres` - PGVector integration
- [ ] `langchain-openai` - OpenAI embeddings e LLM
- [ ] `langchain-google-genai` - Gemini embeddings e LLM
- [ ] `langchain-community` - PyPDFLoader
- [ ] `langchain-text-splitters` - RecursiveCharacterTextSplitter
- [ ] `pypdf` - PDF parsing
- [ ] `psycopg2-binary` - PostgreSQL driver
- [ ] `python-dotenv` - Gerenciamento de .env

### 4.2 Ambiente Virtual
- [ ] Documentar criação: `python3 -m venv venv`
- [ ] Documentar ativação Windows: `venv\Scripts\activate`
- [ ] Documentar ativação Linux/Mac: `source venv/bin/activate`
- [ ] Documentar instalação: `pip install -r requirements.txt`

---

## 🔧 Fase 5: Configuração (PENDENTE)

### 5.1 Variáveis de Ambiente (.env.example)
- [ ] `OPENAI_API_KEY` - API key da OpenAI
- [ ] `GOOGLE_API_KEY` - API key do Google
- [ ] `PROVIDER` - Provider a usar (openai ou gemini)
- [ ] `DATABASE_URL` - URL de conexão PostgreSQL
- [ ] Documentar obtenção de API keys

### 5.2 API Keys
- [ ] Documentar como criar API Key OpenAI
- [ ] Documentar como criar API Key Google
- [ ] Adicionar links para plataformas

---

## 💻 Fase 6: Implementação - src/ingest.py (PENDENTE)

### 6.1 Requisitos Obrigatórios
- [ ] Importar `PyPDFLoader` de `langchain_community.document_loaders`
- [ ] Importar `RecursiveCharacterTextSplitter` de `langchain_text_splitters`
- [ ] Importar `OpenAIEmbeddings` de `langchain_openai`
- [ ] Importar `GoogleGenerativeAIEmbeddings` de `langchain_google_genai`
- [ ] Importar `PGVector` de `langchain_postgres`

### 6.2 Funcionalidades
- [ ] Carregar PDF usando `PyPDFLoader`
- [ ] Dividir texto em chunks de **1000 caracteres**
- [ ] Configurar overlap de **150 caracteres**
- [ ] Selecionar embeddings baseado em variável de ambiente
  - [ ] OpenAI: `text-embedding-3-small`
  - [ ] Gemini: `models/embedding-001`
- [ ] Gerar embeddings para cada chunk
- [ ] Armazenar vetores no PostgreSQL usando `PGVector`
- [ ] Exibir progresso durante processamento
- [ ] Exibir mensagem de sucesso ao final

### 6.3 Tratamento de Erros
- [ ] Validar existência do arquivo PDF
- [ ] Validar conexão com banco de dados
- [ ] Validar API key configurada
- [ ] Tratar erros de leitura do PDF
- [ ] Tratar erros de API
- [ ] Logs informativos

### 6.4 Teste
- [ ] Executar: `python src/ingest.py`
- [ ] Verificar processamento sem erros
- [ ] Verificar chunks no banco de dados

---

## 🔍 Fase 7: Implementação - src/search.py (PENDENTE)

### 7.1 Requisitos Obrigatórios
- [ ] Importar `PGVector` de `langchain_postgres`
- [ ] Importar embeddings (OpenAI ou Gemini)
- [ ] Implementar função `similarity_search_with_score`

### 7.2 Funcionalidades
- [ ] Conectar ao PGVector existente
- [ ] Vetorizar query do usuário
- [ ] Buscar **top-10 resultados** (k=10)
- [ ] Retornar documentos com score de similaridade
- [ ] Ordenar por relevância

### 7.3 Interface
- [ ] Função reutilizável: `semantic_search(query: str, k: int = 10)`
- [ ] Retornar `List[Tuple[Document, float]]`

### 7.4 Teste
- [ ] Testar busca com query de exemplo
- [ ] Verificar retorno de 10 resultados
- [ ] Verificar scores de similaridade

---

## 💬 Fase 8: Implementação - src/chat.py (PENDENTE)

### 8.1 Requisitos Obrigatórios
- [ ] Importar `ChatOpenAI` de `langchain_openai`
- [ ] Importar `ChatGoogleGenerativeAI` de `langchain_google_genai`
- [ ] Importar função de busca de `search.py`

### 8.2 Configuração de LLM
- [ ] Selecionar LLM baseado em variável de ambiente
  - [ ] OpenAI: `gpt-5-nano`
  - [ ] Gemini: `gemini-2.5-flash-lite`
- [ ] Configurar temperature=0 (determinístico)

### 8.3 Prompt - EXATAMENTE como especificado
- [ ] Implementar template de prompt:
```
CONTEXTO:
{resultados concatenados do banco de dados}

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
{pergunta do usuário}

RESPONDA A "PERGUNTA DO USUÁRIO"
```

### 8.4 Fluxo de Consulta
- [ ] Receber pergunta do usuário
- [ ] Vetorizar a pergunta
- [ ] Buscar os 10 resultados mais relevantes (k=10)
- [ ] Concatenar resultados como contexto
- [ ] Montar o prompt
- [ ] Chamar a LLM
- [ ] Retornar a resposta ao usuário

### 8.5 Interface CLI
- [ ] Exibir prompt: `Faça sua pergunta:`
- [ ] Loop interativo de perguntas e respostas
- [ ] Formatar saída:
  ```
  PERGUNTA: {pergunta do usuário}
  RESPOSTA: {resposta da LLM}
  ```
- [ ] Permitir sair com comandos: `exit`, `quit`, `sair`
- [ ] Tratar erros graciosamente

### 8.6 Teste
- [ ] Executar: `python src/chat.py`
- [ ] Testar pergunta válida (ex: "Qual o faturamento da Empresa SuperTechIABrazil?")
- [ ] Verificar resposta correta
- [ ] Testar pergunta inválida (ex: "Qual é a capital da França?")
- [ ] Verificar resposta: "Não tenho informações necessárias para responder sua pergunta."

---

## 📖 Fase 9: Documentação README.md (PENDENTE)

### 9.1 Conteúdo Obrigatório
- [ ] Título e descrição do projeto
- [ ] Tecnologias utilizadas
- [ ] Pré-requisitos (Docker, Python 3.10+)
- [ ] Instruções de instalação

### 9.2 Seção: Como Obter API Keys
- [ ] Link para criar API Key OpenAI
- [ ] Link para criar API Key Google
- [ ] Instruções de configuração no .env

### 9.3 Seção: Instalação
- [ ] Clonar repositório
- [ ] Criar ambiente virtual
- [ ] Instalar dependências
- [ ] Configurar .env

### 9.4 Seção: Ordem de Execução
- [ ] **1. Subir o banco de dados:**
  ```bash
  docker compose up -d
  ```
- [ ] **2. Executar ingestão do PDF:**
  ```bash
  python src/ingest.py
  ```
- [ ] **3. Rodar o chat:**
  ```bash
  python src/chat.py
  ```

### 9.5 Seção: Exemplos de Uso
- [ ] Exemplo de pergunta válida
- [ ] Exemplo de pergunta inválida
- [ ] Screenshots ou outputs esperados

### 9.6 Seção: Estrutura do Projeto
- [ ] Árvore de diretórios
- [ ] Descrição de cada arquivo

### 9.7 Seção: Troubleshooting
- [ ] Problemas comuns e soluções
- [ ] Como verificar se banco está rodando
- [ ] Como verificar logs

---

## 🧪 Fase 10: Testes de Aceitação (PENDENTE)

### 10.1 Teste de Ingestão
- [ ] PDF é processado sem erros
- [ ] Chunks são criados corretamente (1000 chars, overlap 150)
- [ ] Vetores são armazenados no banco
- [ ] Mensagem de sucesso é exibida

### 10.2 Teste de Consultas Válidas
- [ ] Pergunta: "Qual o faturamento da Empresa SuperTechIABrazil?"
- [ ] Resposta esperada: "O faturamento foi de 10 milhões de reais."
- [ ] Formato correto: `PERGUNTA:` e `RESPOSTA:`
- [ ] Tempo de resposta < 5 segundos

### 10.3 Teste de Consultas Inválidas
- [ ] Pergunta: "Quantos clientes temos em 2024?"
- [ ] Resposta esperada: "Não tenho informações necessárias para responder sua pergunta."
- [ ] Pergunta: "Qual é a capital da França?"
- [ ] Resposta esperada: "Não tenho informações necessárias para responder sua pergunta."
- [ ] Sistema não inventa informações

### 10.4 Teste de Interface
- [ ] CLI inicia corretamente
- [ ] Prompt "Faça sua pergunta:" é exibido
- [ ] Loop interativo funciona
- [ ] Comando de saída funciona (exit/quit/sair)
- [ ] Erros são tratados graciosamente

### 10.5 Teste de Providers
- [ ] Testar com PROVIDER=openai
- [ ] Testar com PROVIDER=gemini
- [ ] Ambos funcionam corretamente

---

## 📝 Fase 11: Finalização (PENDENTE)

### 11.1 Revisão de Código
- [ ] Código segue padrões Python (PEP 8)
- [ ] Imports organizados
- [ ] Docstrings em funções principais
- [ ] Comentários em lógica complexa
- [ ] Sem código comentado desnecessário

### 11.2 Revisão de Documentação
- [ ] README está completo e claro
- [ ] .env.example tem todas as variáveis
- [ ] Comentários no código são úteis
- [ ] Instruções de execução estão corretas

### 11.3 Limpeza
- [ ] Remover arquivos temporários
- [ ] Verificar .gitignore
- [ ] Remover prints de debug
- [ ] Verificar que .env não está commitado

### 11.4 Entrega
- [ ] Todos os arquivos obrigatórios presentes:
  - [ ] docker-compose.yml
  - [ ] requirements.txt
  - [ ] .env.example
  - [ ] src/ingest.py
  - [ ] src/search.py
  - [ ] src/chat.py
  - [ ] document.pdf
  - [ ] README.md
- [ ] Projeto funciona end-to-end
- [ ] Documentação permite execução sem assistência

---

## 📊 Resumo de Progresso

### Concluído
- ✅ Documentação completa (PRD, Architecture, Research, ADRs)

### Em Andamento
- ⏳ Nenhuma task em andamento

### Pendente
- ⏸️ Estrutura do projeto (10 tasks)
- ⏸️ Infraestrutura Docker (6 tasks)
- ⏸️ Dependências Python (11 tasks)
- ⏸️ Configuração (6 tasks)
- ⏸️ Implementação ingest.py (18 tasks)
- ⏸️ Implementação search.py (11 tasks)
- ⏸️ Implementação chat.py (21 tasks)
- ⏸️ Documentação README (18 tasks)
- ⏸️ Testes de aceitação (15 tasks)
- ⏸️ Finalização (13 tasks)

**Total**: 129 tasks restantes

---

## 🎯 Próximos Passos

1. Criar estrutura de diretórios
2. Criar arquivos de configuração
3. Implementar docker-compose.yml
4. Criar requirements.txt
5. Implementar src/ingest.py
6. Implementar src/search.py
7. Implementar src/chat.py
8. Criar README.md
9. Executar testes de aceitação
10. Finalizar e entregar

---

**Última Atualização**: Outubro 2025  
**Responsável**: Equipe de Desenvolvimento
