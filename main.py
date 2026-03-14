import function

def main():

    while True:

        print("1- Criar novo contato")
        print("2- Excluir contato")
        print("3- Começar conversa")
        print("4- Listar contatos\n")
        action = input("=> ")

        if action == "1":
            function.createContact()

        if action == "2":
            function.deleteContact()

        if action == "3":
            function.newDialoge()

        if action == "4":
            function.checkContact()

        elif action == "0":
            break

main()