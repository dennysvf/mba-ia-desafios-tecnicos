"""
Script de chat interativo via CLI
Interface de linha de comando para fazer perguntas sobre o PDF
"""

import os
import sys
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from search import semantic_search

# Carregar variáveis de ambiente
load_dotenv()

# Configurações
PROVIDER = os.getenv("PROVIDER", "openai")

# Template de prompt - EXATAMENTE como especificado no desafio
PROMPT_TEMPLATE = """CONTEXTO:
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


def get_llm():
    """Retorna o modelo LLM baseado no provider configurado"""
    if PROVIDER == "openai":
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY não encontrada no arquivo .env")
        return ChatOpenAI(
            model="gpt-5-nano",
            temperature=1,  # gpt-5-nano só suporta temperature=1
            openai_api_key=api_key
        )
    elif PROVIDER == "gemini":
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY não encontrada no arquivo .env")
        return ChatGoogleGenerativeAI(
            model="gemini-2.5-flash-lite",
            temperature=0,
            google_api_key=api_key
        )
    else:
        raise ValueError(f"Provider '{PROVIDER}' não suportado. Use 'openai' ou 'gemini'")


def build_prompt(context: str, question: str) -> str:
    """
    Constrói o prompt para o LLM
    
    Args:
        context: Contexto recuperado da busca
        question: Pergunta do usuário
        
    Returns:
        Prompt formatado
    """
    return PROMPT_TEMPLATE.format(context=context, question=question)


def process_query(query: str) -> str:
    """
    Processa uma pergunta e retorna resposta baseada em RAG
    
    Args:
        query: Pergunta do usuário
        
    Returns:
        Resposta gerada pelo LLM
    """
    try:
        # 1. Vetorizar a pergunta e buscar os 10 resultados mais relevantes
        results = semantic_search(query, k=10)
        
        # 2. Concatenar resultados como contexto
        context_parts = []
        for doc, score in results:
            context_parts.append(doc.page_content)
        context = "\n\n".join(context_parts)
        
        # 3. Montar o prompt
        prompt = build_prompt(context, query)
        
        # 4. Chamar a LLM
        llm = get_llm()
        response = llm.invoke(prompt)
        
        # 5. Retornar a resposta
        return response.content
        
    except Exception as e:
        return f"Erro ao processar pergunta: {e}"


def main():
    """Função principal - Loop interativo do chat"""
    print("=" * 60)
    print("💬 CHAT INTERATIVO - Sistema RAG")
    print("=" * 60)
    print(f"🤖 Provider: {PROVIDER}")
    print("💡 Digite 'exit', 'quit' ou 'sair' para encerrar")
    print("=" * 60)
    print()
    
    try:
        # Verificar configuração
        get_llm()
        
        # Loop interativo
        while True:
            # Solicitar pergunta
            query = input("Faça sua pergunta: ").strip()
            
            # Verificar comando de saída
            if query.lower() in ["exit", "quit", "sair", ""]:
                print("\n👋 Encerrando chat. Até logo!")
                break
            
            # Processar pergunta
            print()
            response = process_query(query)
            
            # Exibir resposta no formato especificado
            print(f"PERGUNTA: {query}")
            print(f"RESPOSTA: {response}")
            print()
            print("-" * 60)
            print()
            
    except ValueError as e:
        print(f"\n❌ Erro de configuração: {e}")
        print("💡 Verifique o arquivo .env e as variáveis de ambiente")
        sys.exit(1)
        
    except KeyboardInterrupt:
        print("\n\n👋 Chat interrompido. Até logo!")
        sys.exit(0)
        
    except Exception as e:
        print(f"\n❌ Erro inesperado: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
