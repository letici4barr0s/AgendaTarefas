import sqlite3

def conectar_banco():
    """Conecta ao banco SQLite e retorna a conexão."""
    return sqlite3.connect('agenda.db')

def criar_tabela():
    """Cria a tabela tarefas se não existir."""
    conn = conectar_banco()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nometarefa TEXT NOT NULL,
            descricao TEXT,
            data_inicial TEXT,
            data_final TEXT,
            tipotarefa TEXT,
            situacao TEXT CHECK(situacao IN ('feito', 'não feito')) DEFAULT 'não feito'
        )
    ''')
    conn.commit()
    conn.close()
