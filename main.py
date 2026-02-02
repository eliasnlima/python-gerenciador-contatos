from funcoes import carrega_contatos, exibe_contatos, add_contato, salva_contato
import os

carrega_contatos()

while True:
    os.system("cls")

    print("LISTA DE CONTATOS")
    print("")
    print("Selecione uma opção")
    print("1 - Ver lista")
    print("2 - Adicionar contato")
    print("3 - Salvar e sair")
    print("________________________________________")

    opcao = input("Opção: ")

    if opcao == "1":
        os.system("cls")
        exibe_contatos()
        print()
        print("1 - Voltar")
        print("________________________________________")
        msg = input("Opcão: ") 
    elif opcao == "2":
        os.system("cls")
        add_contato()
        print()
        print("1 - Voltar")
        print("________________________________________")
        msg = input("Opcão: ")
    elif opcao == "3":
        os.system("cls")
        salva_contato()
        break
        