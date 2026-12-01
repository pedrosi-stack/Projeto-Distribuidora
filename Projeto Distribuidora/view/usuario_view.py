from services.usuario_services import insert_usuario, login
from services.cliente_services import insert_clientes
from view.admin_view import menu_admin
from view.cliente_view import menu_cliente
from pwinput import pwinput


def menu_usuario():
    while True:
        print("\n===== MASTER SPETTOS =====")
        print("1 - Cadastrar usuário")
        print("2 - Realizar login")
        print("3 - Sair do sistema")

        opcao = input("Digite uma opção: ")

        if opcao == "1":
            nome = input("Digite seu nome: ")
            email = input("Digite seu e-mail: ")
            senha = pwinput("Digite sua senha: ")
            tipo = input("Digite o tipo (admin/cliente): ").strip().lower()

            id_usuario = insert_usuario(nome, email, senha, tipo)

            if id_usuario is not None and tipo == "cliente":
                cnpj_cpf = input("CNPJ ou CPF: ")
                telefone = input("Telefone: ")
                endereco = input("Endereço: ")
                cidade = input("Cidade: ")
                estado = input("Estado: ")

                insert_clientes(nome, cnpj_cpf, telefone,
                                email, endereco, cidade,
                                estado, id_usuario)

        elif opcao == "2":
            email = input("Digite seu e-mail: ")
            senha = pwinput("Digite sua senha: ")

            usuario = login(email, senha)

            if usuario:
                if usuario[4] == "admin":
                    menu_admin()

                elif usuario[4] == "cliente":
                    menu_cliente(usuario[0])

        elif opcao == "3":
            print("Saindo do sistema...")
            break

        else:
            print("Opção inválida!")