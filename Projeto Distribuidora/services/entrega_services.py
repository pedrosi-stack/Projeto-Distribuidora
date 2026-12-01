from config.db import criar_conexao

def insert_entregas(id_pedido: int, data_prevista: str,
                    transportadora: str, endereco_entrega: str):

    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        sql = """INSERT INTO entrega
        (id_pedido, data_prevista, status_entrega,
        transportadora, endereco_entrega)
        VALUES (%s, %s, %s, %s, %s)"""

        cursor.execute(sql, (
            id_pedido,
            data_prevista,
            "Pendente",
            transportadora,
            endereco_entrega
        ))

        conn.commit()

        print("Entrega cadastrada com sucesso!")

    except Exception as e:
        print(f"Erro ao cadastrar entrega: {e}")

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()

def atualizar_status_entrega(id_entrega: int, status_entrega: str):
    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        cursor.execute(
            """UPDATE entrega
            SET status_entrega = %s
            WHERE id_entrega = %s""",
            (status_entrega, id_entrega)
        )

        conn.commit()

        if cursor.rowcount > 0:
            print("Status da entrega atualizado com sucesso!")
        else:
            print("Entrega não encontrada!")

    except Exception as e:
        print(f"Erro ao atualizar entrega: {e}")

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()

def listar_entregas():
    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        sql = "SELECT * FROM entrega"
        cursor.execute(sql)
        entregas = cursor.fetchall()

        return entregas

    except Exception as e:
        print(e)
        return []

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()

def listar_entregas_cliente(id_cliente: int):
    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        sql = """SELECT entrega.* FROM entrega
        INNER JOIN pedido
        ON entrega.id_pedido = pedido.id_pedido
        WHERE pedido.id_cliente = %s"""

        cursor.execute(sql, (id_cliente,))
        entregas = cursor.fetchall()

        return entregas

    except Exception as e:
        print(e)
        return []

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()