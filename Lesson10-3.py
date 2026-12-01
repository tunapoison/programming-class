# Gerar 20 números no intervalo 1 a 999
# Mostra e conta os números que são pares
# Indica quantos números impares foram sortados

import random

conta = 0
par = 0
impar = 0

while conta < 20:
    num = random.randint(1, 999)
    if num % 2 == 0:
        print(f"{num} é par")
        par += 1
    else:
        print(f"{num} é ímpar")
        impar += 1
    conta += 1

print(f"Foram sorteados {par} números pares.")
print(f"Foram sorteados {impar} números ímpares.")