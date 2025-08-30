import tkinter as tk
from tkinter import messagebox, ttk
from backend import criar_tarefa, listar_tarefas, atualizar_situacao, apagar_tarefas_nao_feitas, buscar_tarefas_por_texto
from banco import criar_tabela
from datetime import datetime

# Inicializa banco
criar_tabela()

root = tk.Tk()
root.title("Agenda de Tarefas")
root.geometry("950x550")

# --- Funções da interface ---
def enviar_tarefa():
    nometarefa = entry_nome.get()
    descricao = entry_descricao.get()
    data_inicial = entry_data_inicial.get()
    data_final = entry_data_final.get()
    tipotarefa = entry_tipo.get()

    if not nometarefa:
        messagebox.showwarning("Atenção", "O nome da tarefa é obrigatório!")
        return

    try:
        criar_tarefa(nometarefa, descricao, data_inicial, data_final, tipotarefa)
        messagebox.showinfo("Sucesso", f"Tarefa '{nometarefa}' cadastrada com sucesso!")
        limpar_campos()
        atualizar_tabela()
    except ValueError:
        messagebox.showerror("Erro", "Use o formato de data YYYY-MM-DD")

def limpar_campos():
    entry_nome.delete(0, tk.END)
    entry_descricao.delete(0, tk.END)
    entry_data_inicial.delete(0, tk.END)
    entry_data_final.delete(0, tk.END)
    entry_tipo.delete(0, tk.END)

def atualizar_tabela():
    for row in tree.get_children():
        tree.delete(row)
    for tarefa in listar_tarefas():
        tree.insert("", tk.END, values=tarefa)

def marcar_feito():
    selected_item = tree.selection()
    if selected_item:
        id_tarefa = tree.item(selected_item)['values'][0]
        atualizar_situacao(id_tarefa, "feito")
        atualizar_tabela()

def apagar_nao_feitas_interface():
    if messagebox.askyesno("Confirmação", "Deseja apagar todas as tarefas não feitas?"):
        apagar_tarefas_nao_feitas()
        atualizar_tabela()
        messagebox.showinfo("Sucesso", "Todas as tarefas não feitas foram apagadas.")

def listar_tarefas_janela():
    tarefas = listar_tarefas()
    if not tarefas:
        messagebox.showinfo("Tarefas", "Nenhuma tarefa cadastrada.")
        return
    janela = tk.Toplevel(root)
    janela.title("Lista de Tarefas")
    janela.geometry("800x300")

    cols = ("ID", "Nome", "Descrição", "Data Inicial", "Data Final", "Tipo", "Situação")
    tree_win = ttk.Treeview(janela, columns=cols, show="headings")
    for col in cols:
        tree_win.heading(col, text=col)
        tree_win.column(col, width=100, anchor="center")
    tree_win.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    scrollbar = tk.Scrollbar(janela, orient="vertical", command=tree_win.yview)
    tree_win.configure(yscroll=scrollbar.set)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    for tarefa in tarefas:
        tree_win.insert("", tk.END, values=tarefa)

def buscar_tarefas_janela():
    palavra_chave = entry_busca.get().strip()
    if not palavra_chave:
        messagebox.showwarning("Atenção", "Digite uma palavra-chave para buscar!")
        return

    resultados = buscar_tarefas_por_texto(palavra_chave)

    if not resultados:
        messagebox.showinfo("Busca", "Nenhuma tarefa encontrada com essa palavra-chave.")
        return

    janela = tk.Toplevel(root)
    janela.title(f"Resultados da busca: '{palavra_chave}'")
    janela.geometry("800x300")

    cols = ("ID", "Nome", "Descrição", "Data Inicial", "Data Final", "Tipo", "Situação")
    tree_win = ttk.Treeview(janela, columns=cols, show="headings")
    for col in cols:
        tree_win.heading(col, text=col)
        tree_win.column(col, width=100, anchor="center")
    tree_win.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    scrollbar = tk.Scrollbar(janela, orient="vertical", command=tree_win.yview)
    tree_win.configure(yscroll=scrollbar.set)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    for tarefa in resultados:
        tree_win.insert("", tk.END, values=tarefa)

# --- Frame de busca ---
frame_busca = tk.Frame(root)
frame_busca.pack(pady=10)

tk.Label(frame_busca, text="Buscar Tarefas (palavra-chave):").grid(row=0, column=0, sticky="w")
entry_busca = tk.Entry(frame_busca, width=30)
entry_busca.grid(row=0, column=1)

tk.Button(frame_busca, text="Buscar", command=buscar_tarefas_janela).grid(row=0, column=2, padx=5)

# --- Frame de cadastro ---
frame_cadastro = tk.Frame(root)
frame_cadastro.pack(pady=10)

tk.Label(frame_cadastro, text="Nome da Tarefa:").grid(row=0, column=0, sticky="w")
entry_nome = tk.Entry(frame_cadastro, width=30)
entry_nome.grid(row=0, column=1)

tk.Label(frame_cadastro, text="Descrição:").grid(row=1, column=0, sticky="w")
entry_descricao = tk.Entry(frame_cadastro, width=30)
entry_descricao.grid(row=1, column=1)

tk.Label(frame_cadastro, text="Data Inicial (YYYY-MM-DD):").grid(row=2, column=0, sticky="w")
entry_data_inicial = tk.Entry(frame_cadastro, width=30)
entry_data_inicial.grid(row=2, column=1)

tk.Label(frame_cadastro, text="Data Final (YYYY-MM-DD):").grid(row=3, column=0, sticky="w")
entry_data_final = tk.Entry(frame_cadastro, width=30)
entry_data_final.grid(row=3, column=1)

tk.Label(frame_cadastro, text="Tipo de Tarefa:").grid(row=4, column=0, sticky="w")
entry_tipo = tk.Entry(frame_cadastro, width=30)
entry_tipo.grid(row=4, column=1)

tk.Button(frame_cadastro, text="Cadastrar Tarefa", command=enviar_tarefa).grid(row=5, column=0, columnspan=2, pady=10)

# --- Tabela principal ---
frame_tabela = tk.Frame(root)
frame_tabela.pack(pady=10)

columns = ("ID", "Nome", "Descrição", "Data Inicial", "Data Final", "Tipo", "Situação")
tree = ttk.Treeview(frame_tabela, columns=columns, show="headings", height=10)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=120, anchor="center")
tree.pack(side=tk.LEFT)

scrollbar = tk.Scrollbar(frame_tabela, orient="vertical", command=tree.yview)
tree.configure(yscroll=scrollbar.set)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# --- Botões ---
frame_botoes = tk.Frame(root)
frame_botoes.pack(pady=10)
tk.Button(frame_botoes, text="Marcar como Feito", command=marcar_feito).pack(side=tk.LEFT, padx=5)
tk.Button(frame_botoes, text="Listar Tarefas", command=listar_tarefas_janela).pack(side=tk.LEFT, padx=5)
tk.Button(frame_botoes, text="Apagar Tarefas Não Feitas", command=apagar_nao_feitas_interface).pack(side=tk.LEFT, padx=5)

# Atualiza tabela ao iniciar
atualizar_tabela()

root.mainloop()
