"""
Script de ingestão de PDF
Carrega PDF, divide em chunks e armazena embeddings no PostgreSQL com pgVector
"""

import os
import sys
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_postgres import PGVector

# Carregar variáveis de ambiente
load_dotenv()

# Configurações
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "1000"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "150"))
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "documents")
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/vectordb")
PROVIDER = os.getenv("PROVIDER", "openai")
PDF_PATH = "document.pdf"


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


def ingest_pdf(pdf_path: str):
    """
    Ingere um PDF no banco vetorial
    
    Args:
        pdf_path: Caminho para o arquivo PDF
    """
    # Validar existência do arquivo
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"Arquivo PDF não encontrado: {pdf_path}")
    
    print(f"📄 Carregando PDF: {pdf_path}")
    
    # 1. Carregar PDF
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    print(f"✅ PDF carregado: {len(documents)} páginas")
    
    # 2. Dividir em chunks
    print(f"✂️  Dividindo em chunks (tamanho: {CHUNK_SIZE}, overlap: {CHUNK_OVERLAP})...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""]
    )
    chunks = text_splitter.split_documents(documents)
    print(f"✅ Criados {len(chunks)} chunks")
    
    # 3. Obter modelo de embeddings
    print(f"🤖 Usando provider: {PROVIDER}")
    embeddings = get_embeddings()
    
    # 4. Criar/conectar ao vector store e armazenar chunks
    print(f"💾 Armazenando embeddings no PostgreSQL...")
    print(f"   Database: {DATABASE_URL.split('@')[1] if '@' in DATABASE_URL else DATABASE_URL}")
    print(f"   Collection: {COLLECTION_NAME}")
    
    try:
        vector_store = PGVector.from_documents(
            documents=chunks,
            embedding=embeddings,
            collection_name=COLLECTION_NAME,
            connection=DATABASE_URL,
            use_jsonb=True,
        )
        
        print(f"✅ Ingestão concluída com sucesso!")
        print(f"   Total de chunks processados: {len(chunks)}")
        print(f"   Embeddings armazenados no banco vetorial")
        
    except Exception as e:
        print(f"❌ Erro ao armazenar no banco de dados: {e}")
        raise


def main():
    """Função principal"""
    try:
        print("=" * 60)
        print("🚀 INICIANDO INGESTÃO DE PDF")
        print("=" * 60)
        
        ingest_pdf(PDF_PATH)
        
        print("=" * 60)
        print("✅ PROCESSO CONCLUÍDO COM SUCESSO")
        print("=" * 60)
        
    except FileNotFoundError as e:
        print(f"\n❌ Erro: {e}")
        print("💡 Certifique-se de que o arquivo 'document.pdf' existe no diretório raiz")
        sys.exit(1)
        
    except ValueError as e:
        print(f"\n❌ Erro de configuração: {e}")
        print("💡 Verifique o arquivo .env e as variáveis de ambiente")
        sys.exit(1)
        
    except Exception as e:
        print(f"\n❌ Erro inesperado: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
