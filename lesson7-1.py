# Mostrar se um número é perfeito ou não

num = int(input("Digite um número: "))

div = []

for i in range(1, num):
    if num % i == 0:
        div.append(i)

soma = sum(div)

if soma == num:
    print("O número é perfeito.")
else:
    print("O número não é perfeito.")