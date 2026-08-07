from os import remove
from pickletools import stringnl_noescape_pair

produtos = []
while True:
    produto = input("digite o nome do produto:" )
    if produto == 'sair':
        print(produtos)
        break

    elif produto == 'remover':
        produto_remover = input ("digite o produto que você deseja remover: ")
        produtos.remove(produto_remover)
        
    else:
        produtos.append(produto)
    print(produtos)





