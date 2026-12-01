# Modifica o exercício anterior para que o programa indique os divisores de qualquer número inserido
# O programa inserido termina quando for respondido N ou n qunado responde a "Deseja ver mais algum número?"

while True:
    num = int(input("Digite um número: "))

    for i in range(1, num + 1):
        if num % i == 0:
            print(f"{i} é divisor de {num}")

    repetir = input("Deseja ver mais algum número? (Y/N): ")
    if repetir == "N" or repetir == "n":
        break
    elif repetir == "Y" or repetir == "y":
        continue
    else:
        print("A resposta é inválida.")