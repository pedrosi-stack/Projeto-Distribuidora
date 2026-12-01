from config.db import criar_conexao

def insert_produtos(nome: str, categoria: str, preco: float, estoque: int, unidade_medida: str):
    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        sql = "INSERT INTO produto (nome, categoria, preco, estoque, unidade_medida, id_fabrica) VALUES (%s, %s, %s, %s, %s, 1)"
        cursor.execute(sql, (nome, categoria, preco, estoque, unidade_medida))
        conn.commit()
        print("Produto Cadastrado com Sucesso!")

    except Exception as e:
        print(e)

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()


def listar_produtos():
    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        sql = "SELECT * FROM produto ORDER BY nome ASC"
        cursor.execute(sql)
        produtos = cursor.fetchall()
        return produtos

    except Exception as e:
        print(e)
        return []

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()


def buscar_produtos(nome: str):
    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        sql = "SELECT * FROM produto WHERE LOWER(nome) LIKE LOWER(%s) ORDER BY nome ASC"
        cursor.execute(sql, (f"%{nome}%",))
        produtos = cursor.fetchall()
        return produtos

    except Exception as e:
        print(e)
        return []

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()


def atualizar_produtos(id_produto: int, nome: str, categoria: str, preco: float, estoque: int, unidade_medida: str):
    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        cursor.execute(
            """UPDATE produto
            SET nome = %s,
                categoria = %s,
                preco = %s,
                estoque = %s,
                unidade_medida = %s
            WHERE id_produto = %s""",
            (nome, categoria, preco, estoque, unidade_medida, id_produto)
        )

        conn.commit()

        if cursor.rowcount > 0:
            print("Produto atualizado com sucesso!")
        else:
            print("Produto não encontrado!")

    except Exception as e:
        print(f"Erro ao atualizar produto: {e}")

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()


def excluir_produtos(id_produto: int):
    conn = None
    cursor = None

    try:
        conn = criar_conexao()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM produto WHERE id_produto = %s",
            (id_produto,)
        )

        conn.commit()

        if cursor.rowcount > 0:
            print("Produto excluído com sucesso!")
        else:
            print("Produto não encontrado!")

    except Exception as e:
        print(f"Erro ao excluir produto: {e}")

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()