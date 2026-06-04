import sqlite3
from datetime import datetime

def configurar_banco_exemplo():
   
    conexao = sqlite3.connect("sistema_loja.db")
    cursor = conexao.cursor()
    
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            data_cadastro TEXT NOT NULL
        )
    """)
    
    
    cursor.execute("DELETE FROM clientes")
    
    
    dados_teste = [
        ("Raquel Costa", "2026-06-03"),
        ("Mariana Silva", "2026-06-03"),
        ("Elias Souza", "2026-06-02"),
        ("Ana Beatriz", "2026-06-03"),
        ("Carlos Eduardo", "2026-05-20")
    ]
    
    cursor.executemany("INSERT INTO clientes (nome, data_cadastro) VALUES (?, ?)", dados_teste)
    conexao.commit()
    conexao.close()

def somar_clientes_por_dia(data_pesquisa):

    conexao = sqlite3.connect("sistema_loja.db")
    cursor = conexao.cursor()
    
    query = "SELECT COUNT(*) FROM clientes WHERE data_cadastro = ?"
    
    cursor.execute(query, (data_pesquisa,))
    resultado = cursor.fetchone()
    
    conexao.close()
    
   
    return resultado[0]


if __name__ == "__main__":
    
    configurar_banco_exemplo()
    
    
    dia_alvo = "2026-06-03"
    
    
    total_cadastros = somar_clientes_por_dia(dia_alvo)
    
   
    print("-" * 50)
    print(f"Relatório de Cadastros para o dia: {dia_alvo}")
    print(f"Total de clientes cadastrados: {total_cadastros}")
    print("-" * 50)