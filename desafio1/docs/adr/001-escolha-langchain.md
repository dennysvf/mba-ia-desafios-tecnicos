# ADR-001: Escolha do LangChain como Framework

**Status**: Aceito  
**Data**: Outubro 2025  
**Decisores**: Equipe Técnica

---

## Contexto

Precisamos escolher um framework para implementar o sistema RAG que facilite:
- Integração com múltiplos providers de LLM
- Gerenciamento de embeddings e vector stores
- Orquestração de pipelines RAG
- Manutenibilidade e extensibilidade

## Alternativas Consideradas

### 1. LangChain
**Prós**:
- Framework maduro e amplamente adotado
- Suporte nativo a OpenAI, Gemini, e outros
- Abstrações para vector stores (PGVector, Pinecone, etc.)
- Documentação extensa
- Comunidade ativa
- Componentes modulares e reutilizáveis

**Contras**:
- Curva de aprendizado inicial
- Abstrações podem adicionar overhead
- Versões mudam rapidamente

### 2. LlamaIndex
**Prós**:
- Focado especificamente em RAG
- Ótimas ferramentas de indexação
- Bom suporte a múltiplas fontes de dados

**Contras**:
- Menos flexível que LangChain
- Comunidade menor
- Menos integrações nativas

### 3. Implementação Custom
**Prós**:
- Controle total
- Sem dependências pesadas
- Otimização específica

**Contras**:
- Alto esforço de desenvolvimento
- Reinventar a roda
- Manutenção complexa
- Sem benefícios da comunidade

## Decisão

**Escolhemos LangChain** pelos seguintes motivos:

1. **Requisito obrigatório do desafio**: O desafio especifica uso de LangChain
2. **Produtividade**: Reduz tempo de desenvolvimento em 60-70%
3. **Integrações prontas**: Suporte nativo a OpenAI, Gemini, PGVector
4. **Modularidade**: Fácil trocar componentes (embeddings, LLMs, vector stores)
5. **Manutenibilidade**: Código mais limpo e organizado
6. **Comunidade**: Grande base de usuários e exemplos

## Consequências

### Positivas
- ✅ Desenvolvimento rápido
- ✅ Código padronizado e idiomático
- ✅ Fácil adicionar novos providers
- ✅ Documentação e exemplos abundantes
- ✅ Testes já cobertos pelo framework

### Negativas
- ⚠️ Dependência de biblioteca externa
- ⚠️ Necessidade de acompanhar updates
- ⚠️ Overhead de abstrações (mínimo)

### Mitigações
- Fixar versões no requirements.txt
- Isolar lógica de negócio das abstrações do LangChain
- Monitorar breaking changes em releases

## Notas de Implementação

```python
# Estrutura modular usando LangChain
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_postgres import PGVector

# Fácil trocar providers
embeddings = OpenAIEmbeddings()  # ou GoogleGenerativeAIEmbeddings()
```

## Referências
- [LangChain Documentation](https://python.langchain.com/)
- [LangChain RAG Tutorial](https://python.langchain.com/docs/tutorials/rag/)
