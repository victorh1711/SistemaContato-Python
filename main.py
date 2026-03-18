import function

def main():
    while True:
        print("1- Criar novo contato")
        print("2- Excluir contato")
        print("3- Começar conversa")
        print("4- Listar contatos")
        print("0- Sair do programa")
        action = input("=> ")

        if action == "1":
            function.createContact()

        elif action == "2":
            function.deleteContact()

        elif action == "3":
            function.newDialoge()

        elif action == "4":
            function.checkContact()

        elif action == "0":
            function.exit()

        elif action not in ["1", "2", "3", "4", "0"]:
            print("\nDê uma entrada válida")
            print("".center(50, "-"))
main()