# Verifica se o número sorteado (1 a 20) e um número pedido são iguais
# Termina quando os números forem iguais

import random

while True:
    sorteado = random.randint(1, 20)
    num = int(input("Digite um número (1-20): "))
    if sorteado == num:
        print("O número inserido foi igual ao sorteado.")
        break