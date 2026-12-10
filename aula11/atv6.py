estoque = {'Notebook', 'Mouse', 'Teclado', 'Monitor'}
pedido = {'Mouse', 'Monitor', 'Impressora'}

# Quais são os produtos diponiveis?
print(estoque.intersection(pedido))

# Quais são os produtos indisponveis?
print(pedido.difference(estoque)) 