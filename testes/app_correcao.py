import sqlite3


def realizar_login(usuario, senha):
    conexao = sqlite3.connect("usuarios.db")
    cursor = conexao.cursor()

    # Correção aplicada de acordo com a explicação dada: consulta parametrizada (Prepared Statement)
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))

    usuario_encontrado = cursor.fetchone()
    conexao.close()
    return usuario_encontrado is not None