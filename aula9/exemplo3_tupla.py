funcionarios = (
    ("Ana", 5000),
    ("Cristina", 9000),
    ("Arthur", 3500)
)

for f in funcionarios:
#   print(f)
    print(f[1])

# Mostrar o total geral pago aos funcionarios 

total = 0

for f in funcionarios:
    total += f[1]
    # total = sum(f[1] for f in funcionarios) - forma de fazer usando sum

print("O total geral pago aos funcionarios é de: R$", total)