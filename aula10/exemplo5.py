def calcular_comissao(lista):
    comissao_quant_venda = 20 * len(lista)
    comissao_percentual = 0.01 * sum(lista)
    return comissao_quant_venda , comissao_percentual

vendas=[200, 500, 1000, 2000, 5000, 3000]

# print(calcular_comissao(vendas))

"""comissao_quant, comissao_percentual = calcular_comissao(vendas)

print(f"Comissão por quantidade de vendas: R$ {comissao_quant:.2f}")
print(f"Comissão percentual: R$ {comissao_percentual:.2f}")"""

# gabarito professor - print de ambos 

comissao1, comissao2 = calcular_comissao(vendas)
print("Comissão por quantidade: ", comissao1)
print("Comissão por percentual: ", comissao2)



