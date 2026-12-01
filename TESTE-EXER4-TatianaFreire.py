# nºs ímpares num intervalo dado e a sua soma

impar = 0
soma = 0

menor = int(input("Digite o menor número do intervalo: "))
maior = int(input("Digite o maior número do intervalo: "))

for i in range(menor, maior + 1):
    if i % 2 != 0:
        impar += 1
        soma += i

print(f"Existe {impar} números ímpares no intervalo.")
print(f"A soma dos números ímpares é {soma}.")