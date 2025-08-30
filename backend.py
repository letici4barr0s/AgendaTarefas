from banco import conectar_banco, criar_tabela
from datetime import datetime

def criar_tarefa(nometarefa, descricao, data_inicial, data_final, tipotarefa, situacao='não feito'):
    conn = conectar_banco()
    cursor = conn.cursor()
    comando_sql = '''
    INSERT INTO tarefas (nometarefa, descricao, data_inicial, data_final, tipotarefa, situacao)
    VALUES (?, ?, ?, ?, ?, ?)
    '''
    # Converte datas para string YYYY-MM-DD
    data_inicial_str = datetime.strptime(data_inicial, "%Y-%m-%d").strftime("%Y-%m-%d")
    data_final_str = datetime.strptime(data_final, "%Y-%m-%d").strftime("%Y-%m-%d")

    cursor.execute(comando_sql, (nometarefa, descricao, data_inicial_str, data_final_str, tipotarefa, situacao))
    conn.commit()
    conn.close()

def listar_tarefas():
    conn = conectar_banco()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nometarefa, descricao, data_inicial, data_final, tipotarefa, situacao FROM tarefas")
    tarefas = cursor.fetchall()
    conn.close()
    return tarefas

def atualizar_situacao(id_tarefa, nova_situacao):
    conn = conectar_banco()
    cursor = conn.cursor()
    cursor.execute("UPDATE tarefas SET situacao = ? WHERE id = ?", (nova_situacao, id_tarefa))
    conn.commit()
    conn.close()

def apagar_tarefas_nao_feitas():
    """Apaga todas as tarefas que ainda estão marcadas como 'não feito'."""
    conn = conectar_banco()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tarefas WHERE situacao = 'não feito'")
    conn.commit()
    conn.close()

def buscar_tarefas_por_texto(palavra_chave):
    """
    Busca tarefas cujo nome ou descrição contenha a palavra_chave.
    """
    conn = conectar_banco()
    cursor = conn.cursor()
    # Usa % para "contém"
    like_query = f"%{palavra_chave}%"
    cursor.execute("""
        SELECT id, nometarefa, descricao, data_inicial, data_final, tipotarefa, situacao
        FROM tarefas
        WHERE nometarefa LIKE ? OR descricao LIKE ?
    """, (like_query, like_query))
    resultados = cursor.fetchall()
    conn.close()
    return resultados

