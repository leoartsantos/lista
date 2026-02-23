
estoque = []
estoque.append(input("Digite o 1 produto "))
estoque.append(input("Digite o 2 produto "))
estoque.append(input("Digite o 3 produto "))
estoque.append(input("Digite o 4 produto "))

quantidade =[
float(input("Quantidade do 1 produto ")),
float(input("Quantidade do 2 produto ")),
float(input("Quantidade do 3 produto ")),
float(input("Quantidade do 4 produto ")),
]


print(" primeiro quantidade em estoque", quantidade[0] , "produto", estoque[0])
print(" ultimo quantidade em  estoque", quantidade[3] ,"produto", estoque[3])

total=  sum(quantidade) 
print("total em estoque e de", total)
for i in range(4):
    print("Produto:", estoque[i], "quantidade:", quantidade[i])

 

