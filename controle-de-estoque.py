from operator import truediv
from os import remove
from pickletools import stringnl_noescape_pair

produtos = []
while True:
    comando = input("digite o nome do produto:")
    if comando == "1": #adicionar
        produto_novo = input("digite o nome do novo produto: ")
        produtos.append(produto_novo)

    if comando == "2": #alterar
        produto_antigo = input("digite o nome do produto que deseja alterar: ")
        produto_novo = input("digite o nome do novo produto: ")
        if produto_antigo in produtos:
            indice = produtos.index(produto_antigo)
            produtos[indice] = produto_novo
            print(f"lista atualizada: [produtos]")
        else:
            print("o item informado não está na lista.")

    if comando == '3': #remover
        produto_remover = input("digite o produto que você deseja remover: ")
        produtos.remove(produto_remover)

    if comando == '4': #sair
        print(produtos)
        break



    print(produtos)







