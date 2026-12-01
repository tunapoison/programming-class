# Mostrar multiplos do intervalo 75 a 207

n = int(input("Digite um número: "))

conta = 0

for i in range(75, 207 + 1, n):
    print(i)
    conta += 1

print(f"Existem {conta} múltiplos de {n} no intervalo 75 a 207.")