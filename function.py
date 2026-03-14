import sys
contactList = []

def createContact():

    class contact:
        def __init__(self, name, number, nickname):
            self.name = name
            self.number = number
            self.nickname = nickname
    
    while True:

        print("CRIAR CONTATO".center(50, "-"))
        Cname = input("Nome do novo contato: ").replace(" ", "")
        Cnumber = input("Número do novo contato: ").replace(" ", "")
        Cnick = input("Apelido do novo contato [Enter para ignorar]: ")
        if Cnick == "":
            Cnick = "\033[3mnenhum\033[0m"
        else:
             Cnick = Cnick.title().replace(" ", "")

        if Cname and Cnumber and len(Cnumber) == 11:
            Cnumber = f"+55 {Cnumber[:2]} {Cnumber[2:6]}-{Cnumber[7:]}"
            break  
        else:
            if len(Cnumber) != 11:
                print("\nInformações inválidas [O número deve ter 11 dígitos]")
            else:
                print("informações inválidas\n")
                
    newContact = contact(Cname, Cnumber, Cnick)
    contactList.append(newContact)
    print("\nContato criado com sucesso!")
    print("".center(50, "-"))


def deleteContact():

    if not contactList:
        print("\nVocê não possui contatos em sua lista")
        print("".center(50, "-"))

    else:
        while True:

            print("EXCLUIR CONTATO".center(50, "-"))
            for i, c in enumerate(contactList, start=1):
                print(f"Contato \033[3m{i}\033[0m: [{c.name}]")
            delContact = int(input("Qual contato você quer excluir [Número]: "))  

            if delContact < 1 or delContact > len(contactList):
                print(f"\nContato [{delContact}] não existe")
            else:
                break
            
        contactList.pop(delContact - 1)
        print("\nContato excluido da lista!")
        print("".center(50, "-"))


def newDialoge():
    
    if not contactList:
        print("\nVocê não possui contatos em sua lista")
        print("".center(50, "-"))

    else:
        print("INICIAR CONVERSA".center(50, "-"))
        for i, c in enumerate(contactList, start=1):
            print(f"Contato \033[3m{i}\033[0m: [{c.name}]")
        dlgContact = int(input("Qual contato você quer começar uma conversa [Número]: "))

        if dlgContact < 1 or dlgContact > len(contactList):
            print(f"\nContato [{dlgContact}] não existe")
        else:
            print(f"INICIANDO CONVERSA COM {contactList[dlgContact - 1].name.upper()}".center(50, "-"))
            print("...\n")
    
        
def checkContact():

    if not contactList:
        print("\nVocê não possui contatos em sua lista")
        print("".center(50, "-"))

    else:
        print("LISTAR CONTATOS".center(50, "-"))
        for i, c in enumerate(contactList, start=1):
            print(f"\033[1mCONTATO {i}\033[0m")
            print(f"Nome: {c.name}")
            print(f"Número: {c.number}")
            print(f"Apelido: {c.nickname}\n")
        print("".center(50, "-"))


def exit():
    print("\nSaindo do programa...")
    print("".center(50, "-"))
    sys.exit(0)
    