# Leitura de 4 números inteiros
# Determinar se é par e superior a dez
# Determinar se é ímpar e inferior a 10

conta=0

while conta < 4:
    num = int(input("Digite um número: "))
    conta += 1

    if num % 2 == 0 and num > 10:
            print("O número é par e superior a dez.")
    elif num % 2 != 0 and num < 10:
            print("O número é ímpar e inferior a dez.")