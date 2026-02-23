produtos = []

produtos.append(input("Digite o 1 produto: " ))
produtos.append(input("Digite o 2 produto: " ))
produtos.append(input("Digite o 3 produto: " ))
produtos.append(input("Digite o 4 produto: " ))

preco = []
preco.append(float(input("O preço e 1: ")))
preco.append(float(input("O preço e 2: ")))
preco.append(float(input("O preço e 3: ")))
preco.append(float(input("O preço e 4: "))) 
    

print("Primeiro produtos", produtos[0],"preco" ,  preco[0])
print("ultimo produtos", produtos[3],"preco" ,  preco[3])

total = preco[0] + preco[3]
print(" valor da compra dos 2 produtos ", total)

total1 = sum(preco)
print("total dos 4 ", total1)

novoproduto = input("Adicionar novo produto ")
produtos[0] = novoproduto
print("Adicinar novo produto na lista", produtos)








