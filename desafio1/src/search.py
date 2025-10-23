"""
Script de busca semântica
Realiza busca vetorial no PostgreSQL usando pgVector
"""

import os
from typing import List, Tuple
from dotenv import load_dotenv

from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_postgres import PGVector

# Carregar variáveis de ambiente
load_dotenv()

# Configurações
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "documents")
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/vectordb")
PROVIDER = os.getenv("PROVIDER", "openai")


def get_embeddings():
    """Retorna o modelo de embeddings baseado no provider configurado"""
    if PROVIDER == "openai":
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY não encontrada no arquivo .env")
        return OpenAIEmbeddings(
            model="text-embedding-3-small",
            openai_api_key=api_key
        )
    elif PROVIDER == "gemini":
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY não encontrada no arquivo .env")
        return GoogleGenerativeAIEmbeddings(
            model="models/embedding-001",
            google_api_key=api_key
        )
    else:
        raise ValueError(f"Provider '{PROVIDER}' não suportado. Use 'openai' ou 'gemini'")


def semantic_search(query: str, k: int = 10) -> List[Tuple[Document, float]]:
    """
    Realiza busca semântica no banco vetorial
    
    Args:
        query: Pergunta do usuário
        k: Número de resultados a retornar (padrão: 10)
        
    Returns:
        Lista de tuplas (Document, score) ordenada por relevância
    """
    # Obter embeddings
    embeddings = get_embeddings()
    
    # Conectar ao vector store
    vector_store = PGVector(
        embeddings=embeddings,
        collection_name=COLLECTION_NAME,
        connection=DATABASE_URL,
        use_jsonb=True,
    )
    
    # Realizar busca com score
    results = vector_store.similarity_search_with_score(query, k=k)
    
    return results


def main():
    """Função de teste"""
    print("🔍 Teste de Busca Semântica")
    print("=" * 60)
    
    # Query de teste
    test_query = "Qual o faturamento da empresa?"
    print(f"Query: {test_query}")
    print()
    
    try:
        results = semantic_search(test_query, k=5)
        
        print(f"✅ Encontrados {len(results)} resultados:\n")
        
        for i, (doc, score) in enumerate(results, 1):
            print(f"Resultado {i} (Score: {score:.4f}):")
            print(f"  {doc.page_content[:200]}...")
            print()
            
    except Exception as e:
        print(f"❌ Erro: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
