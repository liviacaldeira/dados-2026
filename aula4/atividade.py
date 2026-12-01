nome = input("Nome do cliente: ")
saldo = float(input("Digite o saldo do cliente: "))
saque = float (input("Digite o valor do saque: "))

print(type(nome))
print(type(saldo))

if saque <= 0:
    print("Saque inválido")
elif saque > saldo:
    print("Valor insuficiente para realizar o saque")
else:
    # saldo = saldo - saque (abaixo seria uma forma alternativa de escrever o mesmo)
    saldo -= saque

    print(f"Saque realizado com sucesso! \n seu saldo atual é R$ {saldo:.2f}")