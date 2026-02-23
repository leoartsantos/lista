
nome_do_produto = input( " NOME DO PRODUTO: ")
preco = float(input( " PREÇO DO PRODUTO: "))
quantidade = float(input( " QUANTIDADE DO PRODUTO: "))

# Referente a lista

lista_do_produto=[nome_do_produto]
print(" PRODUTOS: ", lista_do_produto)

# Referente a tupla

dados = (nome_do_produto,preco)
print("tupla", dados)

# Refente ao dicionario

dicio = {
    quantidade
}

print("QUANTIDADE: " , dicio)