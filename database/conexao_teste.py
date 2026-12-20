import os 
import psycopg
from dotenv import load_dotenv

load_dotenv()

DATABASE_TEST_URL = os.getenv("DATABASE_TEST_URL")

def criar_conexao_teste():

    if not DATABASE_TEST_URL:
        raise ValueError("DATABASE_TEST_URL não configurada")
    
    conexao = psycopg.connect(DATABASE_TEST_URL)  # Cria um banco de dados em memória para testes
    

    try:
        with conexao.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS produtos (
                    codigo TEXT PRIMARY KEY,
                    nome TEXT NOT NULL,
                    quantidade INTEGER NOT NULL,
                    valor REAL NOT NULL
                )
            """)
            cursor.execute("TRUNCATE TABLE produtos")

        conexao.commit()
        return conexao

    except Exception:
        conexao.close()
        raise