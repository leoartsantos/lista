
empresa = input("Digite o nome da empresa: ")
cnpj = float(input("Digite o CNPJ: "))
cidade = input("Digite a sua cidade: ")

login = (empresa,cnpj,cidade)
print("Seus dados ", login)

print(login[0])
print(login[2])