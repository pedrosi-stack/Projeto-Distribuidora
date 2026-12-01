from config.db import criar_conexao

def insert_clientes(nome: str, cnpj_cpf: str, telefone: str, email: str, endereco: str, cidade: str, estado: str, id_usuario: int = None):

    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        sql = """INSERT INTO cliente
        (nome, cnpj_cpf, telefone, email, endereco,
        cidade, estado, id_usuario)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""

        cursor.execute(sql, (nome, cnpj_cpf, telefone, email, endereco, cidade, estado, id_usuario))

        conn.commit()

        print("Cliente cadastrado com sucesso!")

        return True

    except Exception as e:
        print(e)
        return False

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()

def listar_clientes():
    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()
        sql = "SELECT * FROM cliente"
        cursor.execute(sql)
        clientes = cursor.fetchall()
        return clientes

    except Exception as e:
        print(e)
        return []

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()

def buscar_cliente_por_usuario(id_usuario: int):
    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        sql = "SELECT * FROM cliente WHERE id_usuario = %s"
        cursor.execute(sql, (id_usuario,))

        cliente = cursor.fetchone()

        return cliente

    except Exception as e:
        print(e)
        return None

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()