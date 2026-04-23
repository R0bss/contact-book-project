def validate_name():
    while True:
        nome = input("Digite o nome do contato? ")
        return nome

def validate_favorite():
    while True:
        favorito = input("Deseja salvar contato como favorito? (Y = Sim ou N = Nao) ").strip().lower()

        if favorito in ("y", "s", "sim"):
            return True
        if favorito in ("n", "nao", "não"):
            return False

        print("Valor invalido, digite novamente (Y = Sim ou N = Nao)")

def validate_phone():
    while True:
        telefone = input("Digite o telefone do contato? ").strip()

        try:
            return int(telefone)
        except ValueError:
            print("Valor invalido, digite novamente um numero inteiro")

def validate_email():
    while True:
        email = input("Digite o email do contato? ").strip()

        if "@" in email:
            return email

        print("Email invalido. Digite um email no formato correto, contendo @")

def change_contato(tipo, informacao):
    for contato in listagem_contatos:
        if contato[tipo] == informacao:
            print(contato)
            contato['favorite'] = False
            while True:
                campo_mudanca = input("Qual campo deseja editar? (nome, email, numero, favorito)")

                if campo_mudanca == "nome":
                    change = input("Digite o novo nome do contato: ")
                    contato['nome'] = change
                    break
                elif campo_mudanca == "email":
                    change = validate_email()
                    contato['email'] = change
                    break
                elif campo_mudanca == "numero":
                    change = validate_phone()
                    contato['numero'] = change
                    break
                elif campo_mudanca == "favorito":
                    change = validate_favorite()
                    break
                else:
                    print("Valor invalido, digite novamente (nome, email, numero, favorito)")
            break
        else:
            print("Não existe contato digitado, ou valor invalido inserido, digite novamente")

def remove_contato(tipo, informacao):
    remove = False
    for contato in listagem_contatos:
        if contato[tipo] == informacao:
            listagem_contatos.remove(contato)
            remove = True
            print("Contato removido com sucesso!!!")
    if not remove:
        print("Não existe contato digitado, ou valor invalido inserido, digite novamente")


listagem_contatos = [{'name': 'Roberto', 'phone': "1234", 'email': "roberto@email.com", 'favorite': True},
                      {'name': "Luiz", 'phone': "4321", 'email': "luiz@email.com", 'favorite': False}]

def init():
    print("1 - Visualizar Listagem de Contatos")
    print("2 - Adicionar Contato")
    print("3 - Editar Contato")
    print("4 - Remover Contato")
    print("5 - Visualizar Contatos Favoritos")
    print("6 - Encerrar")

    opcoes_agenda = input("O que voce deseja fazer? ")
    options(opcoes_agenda)

def options(opcoes_agenda):
    if opcoes_agenda == "1":
        if len(listagem_contatos) == 0:
            print("Não há contatos cadastrados na listagem de contatos")
        else:
            for i, contato in enumerate(listagem_contatos):
                if i == 0:
                    print(" ")
                    print("=================================")
                print("Nome: ", contato['name'])
                print("Telefone: ", contato['phone'])
                print("E-mail: ", contato['email'])
                if contato['favorite']:
                    print("Favorito: ", "Sim")
                else:
                    print("Favorito: ", "Não")
                print("=================================")

    if opcoes_agenda == "2":
        nome = input("Qual o nome do contato? ")
        telefone = validate_phone()
        email = validate_email()
        favorito = validate_favorite()

        listagem_contatos.append({'name': nome, 'phone': telefone, 'email': email, 'favorite': favorito})

        print("Contato cadastrado com sucesso!!!")
        print("===================================")
        print(f"Nome do contato adicionado: {listagem_contatos[-1]['name']}")
        print(f"Telefone do contato adicionado: {listagem_contatos[-1]['phone']}")
        print(f"E-mail do contato adicionado: {listagem_contatos[-1]['email']}")
        print(f"Contato é Favorito: {listagem_contatos[-1]['favorite']}")
        print("===================================")

    if opcoes_agenda == "3":
        while True:
            tipo_contato = input("Deseja procurar o contato por email, numero ou nome? ")

            if tipo_contato == "email":
                email_contato = input("Digite o email do contato: ")
                change_contato("email", email_contato)
                break
            elif tipo_contato == "nome":
                nome_contato = input("Digite o nome do contato: ")
                change_contato("name", nome_contato)
                break
            elif tipo_contato == "numero":
                numero_contato = input("Digite o numero do contato: ")
                change_contato("phone", numero_contato)
                break
            else:
                print("Valor invalido, digite novamente (email, nome, numero)")

    if opcoes_agenda == "4":
        while True:
            tipo_contato = input("Deseja procurar o contato por qual meio? (nome, email, numero) ou 'voltar' ")

            if tipo_contato == "email":
                email_contato = input("Digite o email do contato: ")
                remove_contato("email", email_contato)
                break
            elif tipo_contato == "nome":
                nome_contato = input("Digite o nome do contato: ")
                remove_contato("name", nome_contato)
                break
            elif tipo_contato == "numero":
                numero_contato = input("Digite o numero do contato: ")
                remove_contato("phone", numero_contato)
                break
            else:
                print("Valor invalido, digite novamente (email, nome, numero)")

    if opcoes_agenda == "5":
        if len(listagem_contatos) == 0:
            print("Não há contatos cadastrados como favoritos na listagem de contatos")
        else:
            for i, contato in enumerate(listagem_contatos):
                if i == 0:
                    print(" ")
                    print("=================================")
                if contato['favorite']:
                    print("Nome: ", contato['name'])
                    print("Telefone: ", contato['phone'])
                    print("E-mail: ", contato['email'])
                    print("=================================")

    if opcoes_agenda != "6":
        while True:
            return_menu = input("Deseja voltar ao menu ou encerrar? (voltar, encerrar): ")
            if return_menu == "voltar":
                init()
            elif return_menu == "encerrar":
                break
            else:
                print("Valor invalido, digite novamente (voltar ou encerrar)")


init()
