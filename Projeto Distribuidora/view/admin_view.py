from services.produto_services import insert_produtos, listar_produtos, atualizar_produtos, excluir_produtos, buscar_produtos
from services.cliente_services import insert_clientes, listar_clientes
from services.pedido_services import listar_pedidos, atualizar_status_pedido
from services.entrega_services import insert_entregas, atualizar_status_entrega, listar_entregas
from services.item_services import listar_itens


def menu_admin():
    while True:
        print("\n===== MENU ADMINISTRADOR =====")
        print("1 - Cadastrar produto")
        print("2 - Listar produtos")
        print("3 - Atualizar produto")
        print("4 - Excluir produto")
        print("5 - Cadastrar cliente")
        print("6 - Listar clientes")
        print("7 - Listar pedidos")
        print("8 - Atualizar status do pedido")
        print("9 - Cadastrar entrega")
        print("10 - Atualizar status da entrega")
        print("11 - Listar entregas")
        print("12 - Listar itens dos pedidos")
        print("13 - Buscar produtos pelo nome")
        print("14 - Voltar ao menu inicial")

        opcao = input("Digite uma opção: ")

        if opcao == "1":
            nome = input("Nome do produto: ")
            categoria = input("Categoria: ")
            preco = float(input("Preço: "))
            estoque = int(input("Estoque: "))
            unidade_medida = input("Unidade de medida: ")

            insert_produtos(nome, categoria, preco, estoque, unidade_medida)

        elif opcao == "2":
            produtos = listar_produtos()

            if produtos:
                for produto in produtos:
                    print("\n===== PRODUTO =====")
                    print(f"ID: {produto[0]}")
                    print(f"Nome: {produto[1]}")
                    print(f"Categoria: {produto[2]}")
                    print(f"Preço: R$ {float(produto[3]):.2f}")
                    print(f"Estoque: {produto[4]}")
                    print(f"Unidade de medida: {produto[5]}")
                    print(f"ID da fábrica: {produto[6]}")
            else:
                print("Nenhum produto encontrado!")

        elif opcao == "3":
            id_produto = int(input("ID do produto: "))
            nome = input("Novo nome: ")
            categoria = input("Nova categoria: ")
            preco = float(input("Novo preço: "))
            estoque = int(input("Novo estoque: "))
            unidade_medida = input("Nova unidade de medida: ")

            atualizar_produtos(id_produto, nome, categoria, preco, estoque, unidade_medida)

        elif opcao == "4":
            id_produto = int(input("ID do produto: "))

            confirmacao = input("Confirma a exclusão? (s/n): ")

            if confirmacao.lower() == "s":
                excluir_produtos(id_produto)
            else:
                print("Exclusão cancelada!")

        elif opcao == "5":
            nome = input("Nome do cliente: ")
            cnpj_cpf = input("CNPJ ou CPF: ")
            telefone = input("Telefone: ")
            email = input("E-mail: ")
            endereco = input("Endereço: ")
            cidade = input("Cidade: ")
            estado = input("Estado: ")

            insert_clientes(nome, cnpj_cpf, telefone, email, endereco, cidade, estado)

        elif opcao == "6":
            clientes = listar_clientes()

            if clientes:
                for cliente in clientes:
                    print("\n===== CLIENTE =====")
                    print(f"ID: {cliente[0]}")
                    print(f"Nome: {cliente[1]}")
                    print(f"CNPJ/CPF: {cliente[2]}")
                    print(f"Telefone: {cliente[3]}")
                    print(f"E-mail: {cliente[4]}")
                    print(f"Endereço: {cliente[5]}")
                    print(f"Cidade: {cliente[6]}")
                    print(f"Estado: {cliente[7]}")
                    print(f"ID do usuário: {cliente[8]}")
            else:
                print("Nenhum cliente encontrado!")

        elif opcao == "7":
            pedidos = listar_pedidos()

            if pedidos:
                for pedido in pedidos:
                    print("\n===== PEDIDO =====")
                    print(f"Número do pedido: {pedido[0]}")
                    print(f"Data: {pedido[1].strftime('%d/%m/%Y %H:%M') if pedido[1] else 'Não informada'}")
                    print(f"Status: {pedido[2]}")
                    print(f"Valor total: R$ {pedido[3]:.2f}" if pedido[3] is not None else "Valor total: Não informado")
                    print(f"Observação: {pedido[4] or 'Sem observações'}")
                    print(f"ID do cliente: {pedido[5]}")
                    print(f"Nome do cliente: {pedido[6]}")
                    print(f"Telefone do cliente: {pedido[7]}")
            else:
                print("Nenhum pedido encontrado!")

        elif opcao == "8":
            id_pedido = int(input("ID do pedido: "))

            print("Status disponíveis:")
            print("Pendente")
            print("Confirmado")
            print("Em preparação")
            print("Enviado")
            print("Entregue")
            print("Cancelado")

            status = input("Digite o novo status: ").strip().capitalize()

            if status in ["Pendente", "Confirmado", "Em preparação", "Enviado", "Entregue", "Cancelado"]:
                atualizar_status_pedido(id_pedido, status)
            else:
                print("Status inválido!")

        elif opcao == "9":
            id_pedido = int(input("ID do pedido: "))
            data_prevista = input("Data prevista (AAAA-MM-DD): ")
            transportadora = input("Transportadora: ")
            endereco_entrega = input("Endereço da entrega: ")

            insert_entregas(id_pedido, data_prevista, transportadora, endereco_entrega)

        elif opcao == "10":
            id_entrega = int(input("ID da entrega: "))

            print("Status disponíveis:")
            print("Pendente")
            print("Em transporte")
            print("Entregue")
            print("Cancelada")

            status_entrega = input("Digite o novo status: ").strip().capitalize()

            if status_entrega in ["Pendente", "Em transporte", "Entregue", "Cancelada"]:
                atualizar_status_entrega(id_entrega, status_entrega)
            else:
                print("Status inválido!")

        elif opcao == "11":
            entregas = listar_entregas()

            if entregas:
                for entrega in entregas:
                    print("\n===== ENTREGA =====")
                    print(f"ID da entrega: {entrega[0]}")
                    print(f"Data de envio: {entrega[1].strftime('%d/%m/%Y') if entrega[1] else 'Não registrada'}")
                    print(f"Data prevista: {entrega[2].strftime('%d/%m/%Y') if entrega[2] else 'Não definida'}")
                    print(f"Data de entrega: {entrega[3].strftime('%d/%m/%Y') if entrega[3] else 'Não registrada'}")
                    print(f"Status: {entrega[4]}")
                    print(f"Transportadora: {entrega[5]}")
                    print(f"Endereço: {entrega[6]}")
                    print(f"ID do pedido: {entrega[7]}")
            else:
                print("Nenhuma entrega encontrada!")

        elif opcao == "12":
            itens = listar_itens()

            if itens:
                for item in itens:
                    print("\n===== ITEM DO PEDIDO =====")
                    print(f"ID do item: {item[0]}")
                    print(f"Número do pedido: {item[4]}")
                    print(f"ID do produto: {item[3]}")
                    print(f"Nome do produto: {item[5]}")
                    print(f"Categoria: {item[6]}")
                    print(f"Quantidade: {item[1]}")
                    print(f"Preço unitário: R$ {item[2]:.2f}")
                    print(f"Valor total: R$ {item[1] * item[2]:.2f}")
            else:
                print("Nenhum item encontrado!")

        elif opcao == "13":
            nome = input("Digite o nome do produto: ")
            produtos = buscar_produtos(nome)

            if produtos:
                for produto in produtos:
                    print("\n===== PRODUTO =====")
                    print(f"ID: {produto[0]}")
                    print(f"Nome: {produto[1]}")
                    print(f"Categoria: {produto[2]}")
                    print(f"Preço: R$ {float(produto[3]):.2f}")
                    print(f"Estoque: {produto[4]}")
                    print(f"Unidade de medida: {produto[5]}")
                    print(f"ID da fábrica: {produto[6]}")
            else:
                print("Nenhum produto encontrado!")

        elif opcao == "14":
            print("Voltando ao menu inicial...")
            break

        else:
            print("Opção inválida!")