# Gerar as idades de 10 pessoas com idades no intervalo 1 a 105

import random

count = 0

while count < 10:
    idade = random.randint(1, 105)
    print(f"Idade: {idade}")
    count += 1