anos = 0
a=80000
b=280000

while True:
    a = a + a * 0.03
    b = b + b * 0.015
    anos += 1

    if a >= b:
        print(f"Levou {anos} anos para o país A obter um PIB maior ou igual ao país B.")
        break