from config.db import criar_conexao


def insert_pedidos(status: str, valor_total: float,
                   observacao: str, id_cliente: int):

    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        sql = """INSERT INTO pedido
        (status, valor_total, observacao, id_cliente)
        VALUES (%s, %s, %s, %s)
        RETURNING id_pedido"""

        cursor.execute(sql, (status, valor_total,
                             observacao, id_cliente))

        id_pedido = cursor.fetchone()[0]

        conn.commit()

        print("Pedido cadastrado com sucesso!")

        return id_pedido

    except Exception as e:
        print(e)
        return None

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()


def listar_pedidos():
    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        sql = """SELECT pedido.*, cliente.nome, cliente.telefone
        FROM pedido
        INNER JOIN cliente
        ON pedido.id_cliente = cliente.id_cliente"""

        cursor.execute(sql)
        pedidos = cursor.fetchall()

        return pedidos

    except Exception as e:
        print(e)
        return []

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()


def atualizar_status_pedido(id_pedido: int, status: str):
    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE pedido SET status = %s WHERE id_pedido = %s",
            (status, id_pedido)
        )

        conn.commit()

        if cursor.rowcount > 0:
            print("Status atualizado com sucesso!")
        else:
            print("Pedido não encontrado!")

    except Exception as e:
        print(f"Erro ao atualizar pedido: {e}")

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()


def realizar_pedido(id_cliente: int, id_produto: int,
                    quantidade: int, observacao: str):

    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        if quantidade <= 0:
            print("Quantidade inválida!")
            return

        sql = """SELECT preco, estoque FROM produto
        WHERE id_produto = %s FOR UPDATE"""

        cursor.execute(sql, (id_produto,))
        produto = cursor.fetchone()

        if produto is None:
            print("Produto não encontrado!")
            return

        preco = produto[0]
        estoque = produto[1]

        if quantidade > estoque:
            print("Estoque insuficiente!")
            return

        valor_total = preco * quantidade
        status = "Pendente"

        sql = """INSERT INTO pedido
        (status, valor_total, observacao, id_cliente)
        VALUES (%s, %s, %s, %s)
        RETURNING id_pedido"""

        cursor.execute(sql, (status, valor_total,
                             observacao, id_cliente))

        id_pedido = cursor.fetchone()[0]

        sql = """INSERT INTO item
        (quantidade, preco_unitario, id_produto, id_pedido)
        VALUES (%s, %s, %s, %s)"""

        cursor.execute(sql, (quantidade, preco,
                             id_produto, id_pedido))

        sql = """UPDATE produto
        SET estoque = estoque - %s
        WHERE id_produto = %s"""

        cursor.execute(sql, (quantidade, id_produto))

        conn.commit()

        print("Pedido realizado com sucesso!")
        print(f"Número do pedido: {id_pedido}")
        print(f"Valor total: R$ {valor_total:.2f}")

        return id_pedido

    except Exception as e:
        if conn is not None:
            conn.rollback()

        print(f"Erro ao realizar pedido: {e}")

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()


def listar_pedidos_cliente(id_cliente: int):
    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        sql = "SELECT * FROM pedido WHERE id_cliente = %s"

        cursor.execute(sql, (id_cliente,))
        pedidos = cursor.fetchall()

        return pedidos

    except Exception as e:
        print(e)
        return []

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()