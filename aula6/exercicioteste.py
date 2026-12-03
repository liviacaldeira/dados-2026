 # exercicio lista - some todos os elementos de uma lista

lista =  [10, 40, 20, 30]
soma = 0
maior = 0
menor = 9999

for i in lista:
     soma = soma + i 
     if i >  maior:
          maior = i
     if i < menor:
          menor = i
    
print(f"A soma da lista é: {soma} ")
print(f"O maior valor é: {maior}")
print(f"O menor valor é: {menor}")