from config.db import criar_conexao
from pwinput import pwinput
import bcrypt


def insert_usuario(nome: str, email: str, senha: str, tipo: str):

    if tipo == "admin":
        codigo = pwinput("Digite o código secreto: ")

        if codigo != "1111":
            print("Código incorreto! Acesso negado.")
            return None

    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        senha_hash = bcrypt.hashpw(senha.encode(), bcrypt.gensalt()).decode()

        cursor.execute(
            """INSERT INTO usuarios (nome, email, senha, tipo)
            VALUES (%s, %s, %s, %s)
            RETURNING id_usuario""",
            (nome, email, senha_hash, tipo)
        )

        id_usuario = cursor.fetchone()[0]

        conn.commit()

        print("Usuário cadastrado com sucesso!")

        return id_usuario

    except Exception as e:
        print(f"Erro ao cadastrar usuário: {e}")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()


def login(email: str, senha: str):
    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM usuarios WHERE email = %s",
            (email,)
        )

        usuario = cursor.fetchone()

        if usuario and bcrypt.checkpw(senha.encode(), usuario[3].encode()):
            print("Login realizado com sucesso!")
            return usuario

        else:
            print("E-mail ou senha incorretos!")
            return None

    except Exception as e:
        print(f"Erro ao realizar login: {e}")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()