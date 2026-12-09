"""Faça um programa que converta da notação de 24 horas para a notação de 12 horas. Por exemplo, o programa deve converter 14:25 em 2:25 P.M. A entrada é dada em dois inteiros. Deve haver pelo menos duas funções: uma para fazer a conversão e uma para a saída. Registre a informação A.M./P.M. como um valor ‘A’ para A.M. e ‘P’ para P.M. Assim, a função para efetuar as conversões terá um parâmetro formal para registrar se é A.M. ou P.M. Inclua um loop que permita que o usuário repita esse cálculo para novos valores de entrada todas as vezes que desejar."""



# Função responsável por converter o horário de 24h para 12h
def converter(hora, minuto, periodo):

    # Verifica o valor da variável hora
    match hora:

        # Caso a hora seja 0 (meia-noite)
        case 0:
            hora = 12          # Transforma 0 em 12
            periodo = "A"      # Define o período como A.M.

        # Caso a hora seja exatamente 12 (meio-dia)
        case 12:
            periodo = "P"      # Define o período como P.M.

        # Caso a hora seja menor que 12
        case hora if hora < 12:
            periodo = "A"      # Define o período como A.M.

        # Caso nenhuma das condições anteriores seja atendida
        case _:
            hora = hora - 12   # Subtrai 12 para converter a hora
            periodo = "P"      # Define o período como P.M.

    # Devolve os valores convertidos para quem chamou a função
    return hora, minuto, periodo


# Função responsável por exibir o horário convertido
def exibir_horario(hora, minuto, periodo):

    # Exibe o horário com dois dígitos nos minutos
    print(f"Horário convertido: {hora}:{minuto:02d} {periodo}.M.")


# Inicia um loop para permitir várias conversões
while True:

    # Solicita ao usuário a hora no formato de 24 horas
    hora = int(input("Digite a hora (0 a 23): "))

    # Solicita ao usuário os minutos
    minuto = int(input("Digite os minutos (0 a 59): "))

    # Chama a função de conversão e recebe os valores retornados
    hora, minuto, periodo = converter(hora, minuto, "")

    # Chama a função responsável por mostrar o resultado
    exibir_horario(hora, minuto, periodo)

    # Pergunta se o usuário deseja realizar outra conversão
    continuar = input("Deseja converter outro horário? (s/n): ")

    # Verifica se a resposta é diferente de "s"
    if continuar.lower() != "s":

        # Encerra o loop
        break

# Informa que o programa foi encerrado
print("Programa encerrado!")