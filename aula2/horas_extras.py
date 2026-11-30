# Uma empresa paga R$10.00 por hora normal trabalhada e R$ 15.00 por hora extra. Escreva um algoritmo que leia o total de horas normais trabalhadas e o total de horas extras trabalhadas por um empregado em um ano e calcule o salário anual deste trabalhador. 
# Exemplo : Entrada :  Digite o número de horas trabalhadas no ano : 1760 
# Digite o número de horas extras trabalhadas no ano : 400 
# Saída : Seu salário anual é de : R$ 23600


hora_normal = float(input ("Digite o total de horas normais trabalhadas: "))
hora_extra = float(input ("Digite o total de horas extras trabalhadas: "))
salario_normal = (hora_normal)*10
salario_extra = (hora_extra)*15

print(f"O seu salário anual é de: R$ {salario_normal+salario_extra} ")