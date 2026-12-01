# Indique os divisores de 1500 utilizando ciclo while

divisor = 1

while divisor < 1500 + 1:
    if 1500 % divisor == 0:
        print(f"{divisor} é divisor de 1500")
    divisor += 1