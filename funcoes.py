contatos = []
import os

def carrega_contatos():
    contatos.clear()
    try:
        with open("contatos.txt", "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                quebra = linha.strip()
                contato = quebra.split(";")

                contato_nome = contato[0]
                contato_numero = contato[1]

                contatos.append({
                    "nome" : contato_nome,
                    "numero" : contato_numero
                })
    except:
        print("Não existem contatos importados.")

def exibe_contatos():
     for x in contatos:
        print(x["nome"], " -- ", x["numero"])


def salva_contato():
    with open("contatos.txt", "w", encoding="utf-8") as arquivo:
        for x in contatos:
            arquivo.write(x["nome"] + ";" + x["numero"] + "\n")

def add_contato():
    nome = input("Digite o nome do contato: ")
    numero = input("Digite o número: ")
    contatos.append({"nome" : nome, "numero" : numero})
    
    os.system("cls")
    print("Contato salvo, confira a lista de contatos!")

    
    