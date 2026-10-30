# Lê varios nomes de pessoas. Termina quando for inserido Fim. Indica quantos nomes foram inseridos

conta = 0

while True:
    nome = input("Digite um nome: ")
    conta += 1

    if nome == "Fim" or nome == "fim":
        print(f"Foram inseridos {conta} nomes.")
        break