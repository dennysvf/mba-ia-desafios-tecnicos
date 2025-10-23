# Product Requirements Document (PRD)
# Sistema de Busca Semântica com RAG

**Versão**: 1.0  
**Data**: Outubro 2025  
**Status**: Em Desenvolvimento  
**Autor**: Equipe de Desenvolvimento

---

## 1. Visão Geral do Produto

### 1.1 Resumo Executivo
Sistema de Retrieval Augmented Generation (RAG) que permite aos usuários fazer perguntas sobre documentos PDF e receber respostas precisas baseadas exclusivamente no conteúdo desses documentos, eliminando alucinações e garantindo rastreabilidade das informações.

### 1.2 Problema
- Usuários precisam extrair informações específicas de documentos extensos
- Busca tradicional por palavras-chave não captura contexto semântico
- LLMs tradicionais podem alucinar informações não presentes nos documentos
- Falta de rastreabilidade sobre a fonte das respostas

### 1.3 Solução
Sistema RAG que:
- Indexa documentos PDF usando embeddings vetoriais
- Realiza busca semântica para encontrar contexto relevante
- Usa LLM para gerar respostas baseadas apenas no contexto recuperado
- Rejeita perguntas fora do escopo do documento

---

## 2. Objetivos de Negócio

### 2.1 Objetivos Primários
- **Precisão**: 95%+ de respostas corretas quando a informação está no documento
- **Confiabilidade**: 0% de alucinações (informações inventadas)
- **Performance**: Resposta em < 5 segundos para 90% das consultas
- **Usabilidade**: Interface CLI intuitiva e fácil de usar

### 2.2 Objetivos Secundários
- Suporte a múltiplos provedores de IA (OpenAI, Gemini)
- Escalabilidade para documentos de até 500 páginas
- Custo otimizado de API calls

### 2.3 Métricas de Sucesso
| Métrica | Target | Medição |
|---------|--------|---------|
| Precisão de respostas | > 95% | Testes manuais com ground truth |
| Taxa de rejeição correta | > 90% | Perguntas fora do contexto |
| Tempo de resposta | < 5s | P90 latency |
| Custo por consulta | < $0.01 | Monitoramento de API usage |

---

## 3. Personas e Casos de Uso

### 3.1 Persona Principal: Analista de Dados
**Perfil**:
- Trabalha com relatórios financeiros e documentos corporativos
- Precisa extrair informações específicas rapidamente
- Valoriza precisão sobre velocidade
- Familiarizado com linha de comando

**Necessidades**:
- Buscar informações específicas sem ler documento inteiro
- Confiança de que as respostas são baseadas no documento
- Histórico de perguntas e respostas

### 3.2 Casos de Uso

#### UC-001: Ingestão de Documento
**Ator**: Administrador do Sistema  
**Fluxo Principal**:
1. Administrador coloca PDF na pasta do projeto
2. Executa script de ingestão
3. Sistema processa PDF em chunks
4. Sistema gera embeddings
5. Sistema armazena vetores no banco
6. Sistema confirma sucesso da ingestão

**Pré-condições**: 
- PostgreSQL com pgVector rodando
- API keys configuradas
- PDF válido disponível

**Pós-condições**: 
- Documento indexado e pronto para consultas

#### UC-002: Consulta com Resposta Válida
**Ator**: Usuário Final  
**Fluxo Principal**:
1. Usuário inicia chat CLI
2. Sistema solicita pergunta
3. Usuário digita pergunta sobre conteúdo do PDF
4. Sistema busca contexto relevante
5. Sistema gera resposta baseada no contexto
6. Sistema exibe resposta ao usuário
7. Usuário pode fazer nova pergunta ou sair

**Exemplo**:
```
PERGUNTA: Qual o faturamento da Empresa SuperTechIABrazil?
RESPOSTA: O faturamento foi de 10 milhões de reais.
```

#### UC-003: Consulta Fora do Contexto
**Ator**: Usuário Final  
**Fluxo Principal**:
1. Usuário faz pergunta não relacionada ao documento
2. Sistema busca contexto mas não encontra informação relevante
3. Sistema retorna mensagem padrão de rejeição

**Exemplo**:
```
PERGUNTA: Qual é a capital da França?
RESPOSTA: Não tenho informações necessárias para responder sua pergunta.
```

---

## 4. Requisitos Funcionais

### RF-001: Ingestão de PDF
**Prioridade**: P0 (Crítico)  
**Descrição**: Sistema deve processar PDF e armazenar embeddings no banco vetorial

**Critérios de Aceitação**:
- [ ] Aceita arquivos PDF de até 500 páginas
- [ ] Divide texto em chunks de 1000 caracteres com overlap de 150
- [ ] Gera embeddings usando modelo configurado
- [ ] Armazena vetores no PostgreSQL com pgVector
- [ ] Exibe progresso durante processamento
- [ ] Trata erros de leitura de PDF
- [ ] Valida conexão com banco antes de iniciar

### RF-002: Busca Semântica
**Prioridade**: P0 (Crítico)  
**Descrição**: Sistema deve realizar busca vetorial para encontrar contexto relevante

**Critérios de Aceitação**:
- [ ] Vetoriza pergunta do usuário
- [ ] Busca top-10 chunks mais similares
- [ ] Retorna chunks com score de similaridade
- [ ] Ordena resultados por relevância
- [ ] Tempo de busca < 2 segundos

### RF-003: Geração de Resposta
**Prioridade**: P0 (Crítico)  
**Descrição**: Sistema deve gerar resposta usando LLM baseado no contexto recuperado

**Critérios de Aceitação**:
- [ ] Monta prompt estruturado com contexto e regras
- [ ] Chama LLM configurado (OpenAI ou Gemini)
- [ ] Retorna resposta em linguagem natural
- [ ] Rejeita perguntas fora do contexto
- [ ] Não inventa informações

### RF-004: Interface CLI
**Prioridade**: P0 (Crítico)  
**Descrição**: Sistema deve fornecer interface de linha de comando interativa

**Critérios de Aceitação**:
- [ ] Loop interativo de perguntas e respostas
- [ ] Exibe prompt "Faça sua pergunta:"
- [ ] Formata saída como "PERGUNTA:" e "RESPOSTA:"
- [ ] Permite sair com comando (exit, quit, sair)
- [ ] Trata erros graciosamente

### RF-005: Suporte Multi-Provider
**Prioridade**: P1 (Alta)  
**Descrição**: Sistema deve suportar OpenAI e Google Gemini

**Critérios de Aceitação**:
- [ ] Configuração via variável de ambiente
- [ ] OpenAI: text-embedding-3-small + gpt-5-nano
- [ ] Gemini: embedding-001 + gemini-2.5-flash-lite
- [ ] Fallback se provider não disponível

---

## 5. Requisitos Não-Funcionais

### RNF-001: Performance
- Ingestão: < 1 minuto para PDF de 50 páginas
- Busca: < 2 segundos para retornar resultados
- Resposta completa: < 5 segundos (P90)

### RNF-002: Escalabilidade
- Suporta PDFs de até 500 páginas
- Banco de dados suporta até 100k chunks
- Múltiplos usuários simultâneos (até 10)

### RNF-003: Confiabilidade
- 99% uptime do banco de dados
- Retry automático em falhas de API (3 tentativas)
- Logs detalhados de erros

### RNF-004: Segurança
- API keys armazenadas em variáveis de ambiente
- Não expor API keys em logs
- Validação de entrada do usuário

### RNF-005: Manutenibilidade
- Código modular e reutilizável
- Documentação inline
- Testes unitários para funções críticas
- Logs estruturados

### RNF-006: Usabilidade
- Mensagens de erro claras
- Feedback de progresso em operações longas
- Documentação completa no README

---

## 6. Restrições Técnicas

### 6.1 Tecnologias Obrigatórias
- **Linguagem**: Python 3.10+
- **Framework**: LangChain
- **Banco de Dados**: PostgreSQL 16 + pgVector
- **Container**: Docker & Docker Compose
- **Embeddings**: OpenAI ou Google Gemini

### 6.2 Limitações
- Interface apenas CLI (sem GUI)
- Suporte apenas para PDF (não Word, TXT, etc.)
- Processamento síncrono (não streaming)
- Single-document (um PDF por vez)

---

## 7. Dependências Externas

### 7.1 APIs de Terceiros
- **OpenAI API**: Embeddings e LLM
  - Requer: API key válida
  - Custo: ~$0.0001 por 1k tokens (embeddings)
  - Rate limits: 3,500 RPM (tier 1)

- **Google Gemini API**: Embeddings e LLM
  - Requer: API key válida
  - Custo: Gratuito até quota
  - Rate limits: 60 RPM (free tier)

### 7.2 Infraestrutura
- Docker Desktop ou Docker Engine
- PostgreSQL com extensão pgVector
- Mínimo 4GB RAM
- 10GB espaço em disco

---

## 8. Roadmap e Fases

### Fase 1: MVP (Atual)
**Duração**: 2 semanas  
**Escopo**:
- ✅ Ingestão básica de PDF
- ✅ Busca semântica
- ✅ Chat CLI
- ✅ Suporte OpenAI
- ✅ Documentação básica

### Fase 2: Melhorias (Futuro)
**Duração**: 2 semanas  
**Escopo**:
- [ ] Suporte a múltiplos PDFs
- [ ] Interface web (Streamlit)
- [ ] Histórico de conversas
- [ ] Métricas e analytics
- [ ] Testes automatizados

### Fase 3: Produção (Futuro)
**Duração**: 3 semanas  
**Escopo**:
- [ ] API REST
- [ ] Autenticação de usuários
- [ ] Multi-tenancy
- [ ] Monitoramento e alertas
- [ ] CI/CD pipeline

---

## 9. Riscos e Mitigações

| Risco | Probabilidade | Impacto | Mitigação |
|-------|---------------|---------|-----------|
| API rate limits excedidos | Média | Alto | Implementar cache, rate limiting local |
| Custos de API elevados | Baixa | Médio | Monitorar uso, usar Gemini como fallback |
| Qualidade de respostas baixa | Média | Alto | Tuning de prompt, ajuste de k |
| Performance lenta | Baixa | Médio | Otimizar queries, indexação adequada |
| Falha no Docker | Baixa | Alto | Documentar troubleshooting, health checks |

---

## 10. Critérios de Aceitação Final

### Teste de Aceitação 1: Ingestão
- [ ] PDF de exemplo é processado sem erros
- [ ] Chunks são armazenados no banco
- [ ] Tempo de processamento aceitável

### Teste de Aceitação 2: Consultas Válidas
- [ ] 10 perguntas sobre o PDF retornam respostas corretas
- [ ] Respostas são coerentes e bem formatadas
- [ ] Tempo de resposta < 5 segundos

### Teste de Aceitação 3: Consultas Inválidas
- [ ] 5 perguntas fora do contexto retornam mensagem padrão
- [ ] Sistema não inventa informações
- [ ] Comportamento consistente

### Teste de Aceitação 4: Usabilidade
- [ ] README permite setup sem assistência
- [ ] Mensagens de erro são claras
- [ ] CLI é intuitivo

---

## 11. Glossário

- **RAG**: Retrieval Augmented Generation - técnica que combina busca e geração
- **Embedding**: Representação vetorial de texto
- **Chunk**: Pedaço de texto dividido do documento original
- **pgVector**: Extensão PostgreSQL para busca vetorial
- **Similarity Search**: Busca por similaridade semântica
- **LLM**: Large Language Model
- **CLI**: Command Line Interface

---

## 12. Aprovações

| Stakeholder | Role | Status | Data |
|-------------|------|--------|------|
| - | Product Owner | Pendente | - |
| - | Tech Lead | Pendente | - |
| - | QA Lead | Pendente | - |

---

**Última Atualização**: Outubro 2025  
**Próxima Revisão**: Após Fase 1
