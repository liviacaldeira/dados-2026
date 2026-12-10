# Trabalho valendo 10 pontos em 09.12.2026 - Entrega em grupo


# Função responsável por exibir o mapa da sala de cinema
def mapa(sala):

    # Percorre as 10 fileiras da sala (de 0 até 9)
    for f in range(0,10):

        # Percorre as 12 poltronas de cada fileira (de 0 até 11)
        for p in range(0,12):

            # Exibe o valor da poltrona atual.
            # end=" " faz com que os valores sejam exibidos na mesma linha,
            # separados por um espaço, em vez de pular uma linha a cada poltrona.
            print(sala[f][p], end=" ")

        # Depois de exibir as 12 poltronas, pula uma linha
        # para começar a exibir a próxima fileira.
        print()


# Função responsável por realizar a reserva de um assento
def reserva(fileira, poltrona):

    # Tenta executar os comandos abaixo.
    # Caso o índice da lista não exista, o except será executado.
    try:

        # Verifica se o assento escolhido está livre (valor 0)
        if sala[fileira][poltrona] == 0:

            # Altera o valor do assento de 0 para 1,
            # indicando que ele foi reservado.
            sala[fileira][poltrona] = 1

            # Informa que a reserva foi realizada com sucesso
            print("Assento reservado com sucesso!")

            # Retorna True para indicar que a reserva deu certo
            return True

        # Caso o assento já esteja ocupado (valor 1)
        else:

            # Informa que o assento já foi reservado
            print("Assento já reservado.")

            # Retorna False para indicar que a reserva não foi realizada
            return False

    # Captura o erro caso a fileira ou a poltrona não exista na lista
    except IndexError:

        # Exibe uma mensagem informando que o assento é inválido
        print("Fileira ou poltrona inválidos.")


# Cria uma lista vazia que representará a sala de cinema
sala = []

# Repete o processo 10 vezes para criar as 10 fileiras
for i in range(10):

    # Adiciona uma nova lista com 12 posições preenchidas com zero.
    # Cada zero representa uma poltrona livre.
    sala.append([0] * 12)


# Inicializa a variável que contabiliza os assentos reservados
total = 0

# Inicializa a variável que armazenará a fileira escolhida pelo usuário
fileira = 0

# Inicializa a variável que armazenará a poltrona escolhida pelo usuário
poltrona = 0


# Inicia um laço de repetição que continuará enquanto não houver um break
while True:

    # Verifica se todos os 120 assentos já foram reservados
    if total == 120: break

    # Chama a função mapa para exibir a situação atual da sala
    mapa(sala)

    # Solicita ao usuário que informe a fileira e a poltrona desejadas
    print("Digite a fileira e a poltrona do assento (ou -1 para finalizar):")

    # Recebe o número da fileira informado pelo usuário e converte para inteiro
    fileira = int(input("Fileira: "))

    # Recebe o número da poltrona informado pelo usuário e converte para inteiro
    poltrona = int(input("Poltrona: "))


    # Pergunta se o usuário deseja continuar realizando compras.
    # lower() transforma a resposta em letras minúsculas.
    opcao = input("Digite s/n para continuar com as compras: ").lower()

    # Enquanto o usuário não digitar s ou n, solicita uma opção válida
    while opcao != 's' and opcao != 'n':

        # Solicita novamente uma resposta válida
        opcao = input("Digite uma opção válida (s/n): ").lower()


    # Chama a função reserva para tentar reservar o assento.
    # Subtraímos 1 da fileira e da poltrona porque as listas
    # começam na posição 0, mas o usuário informa números a partir de 1.
    # Se a reserva for realizada com sucesso, acrescenta 1 ao total.
    if reserva(fileira - 1, poltrona - 1): total += 1


    # Se o usuário escolher n, encerra o programa de reservas
    if opcao == 'n':
            break


# Exibe novamente o mapa da sala, mostrando a situação final dos assentos
mapa(sala)

# Calcula o valor total a pagar.
# Cada assento reservado custa R$ 25,00.
print(f"O total a ser pago é R${total * 25},00.")

# Exibe a quantidade de assentos reservados e sua porcentagem em relação aos 120 assentos
print(f"Assentos reservados: {total}, {(total/120)*100:.2f}% do total")

# Exibe a quantidade de assentos livres e sua porcentagem em relação aos 120 assentos
print(f"Assentos livres: {120-total}, {((120-total)/120)*100:.2f}% do total")
