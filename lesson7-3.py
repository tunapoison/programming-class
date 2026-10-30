# Conta quantos números foram inseridos pelo utilizador. Quando for inserido um zero termina o programa.

nums = []

while True:
    num = int(input("Digite um número: "))
    nums.append(nums)

    if num == 0:
        print(f"Foram inseridos {len(nums)} números.")
        break