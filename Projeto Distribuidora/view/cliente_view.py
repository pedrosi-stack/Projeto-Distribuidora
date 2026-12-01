from services.produto_services import listar_produtos
from services.cliente_services import buscar_cliente_por_usuario
from services.pedido_services import realizar_pedido, listar_pedidos_cliente
from services.entrega_services import listar_entregas_cliente


def menu_cliente(id_usuario: int):
    cliente = buscar_cliente_por_usuario(id_usuario)

    if cliente is None:
        print("Cadastro de cliente não encontrado!")
        return

    id_cliente = cliente[0]

    while True:
        print("\n===== MENU CLIENTE =====")
        print("1 - Visualizar produtos")
        print("2 - Realizar pedido")
        print("3 - Consultar meus pedidos")
        print("4 - Acompanhar minha entrega")
        print("5 - Voltar ao menu inicial")

        opcao = input("Digite uma opção: ")

        if opcao == "1":
            produtos = listar_produtos()

            if produtos:
                for produto in produtos:
                    print(produto)
            else:
                print("Nenhum produto encontrado!")

        elif opcao == "2":
            id_produto = int(input("ID do produto: "))
            quantidade = int(input("Quantidade: "))
            observacao = input("Observação: ")

            realizar_pedido(
                id_cliente,
                id_produto,
                quantidade,
                observacao
            )

        elif opcao == "3":
            pedidos = listar_pedidos_cliente(id_cliente)

            if pedidos:
                for pedido in pedidos:
                    print("\n===== MEU PEDIDO =====")
                    print(f"Número do pedido: {pedido[0]}")
                    print(f"Data: {pedido[1].strftime('%d/%m/%Y %H:%M')}")
                    print(f"Status: {pedido[2]}")
                    print(f"Valor total: R$ {pedido[3]:.2f}")
                    print(f"Observação: {pedido[4]}")
            else:
                print("Nenhum pedido encontrado!")

        elif opcao == "4":
            entregas = listar_entregas_cliente(id_cliente)

            if entregas:
                for entrega in entregas:
                    print("\n===== ACOMPANHAMENTO DA ENTREGA =====")
                    print(f"ID da entrega: {entrega[0]}")

                    print(
                        f"Data de envio: "
                        f"{entrega[1].strftime('%d/%m/%Y') if entrega[1] else 'Ainda não enviada'}"
                    )

                    print(
                        f"Data prevista: "
                        f"{entrega[2].strftime('%d/%m/%Y') if entrega[2] else 'Não definida'}"
                    )

                    print(
                        f"Data de entrega: "
                        f"{entrega[3].strftime('%d/%m/%Y') if entrega[3] else 'Ainda não entregue'}"
                    )

                    print(f"Status: {entrega[4]}")
                    print(f"Transportadora: {entrega[5]}")
                    print(f"Endereço: {entrega[6]}")
                    print(f"ID do pedido: {entrega[7]}")

            else:
                print("Nenhuma entrega encontrada!")

        elif opcao == "5":
            print("Voltando ao menu inicial...")
            break

        else:
            print("Opção inválida!")