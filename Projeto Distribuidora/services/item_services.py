from config.db import criar_conexao


def insert_item(quantidade: int, preco_unitario: float, id_produto: int, id_pedido: int):

    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        sql = """INSERT INTO item
        (quantidade, preco_unitario, id_produto, id_pedido)
        VALUES (%s, %s, %s, %s)"""

        cursor.execute(sql, (quantidade, preco_unitario, id_produto, id_pedido))

        conn.commit()

        print("Item cadastrado com sucesso!")

        return True

    except Exception as e:
        print(e)
        return False

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()


def listar_itens():
    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        sql = """SELECT item.*, produto.nome, produto.categoria
        FROM item
        INNER JOIN produto
        ON item.id_produto = produto.id_produto"""

        cursor.execute(sql)
        itens = cursor.fetchall()

        return itens

    except Exception as e:
        print(e)
        return []

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()