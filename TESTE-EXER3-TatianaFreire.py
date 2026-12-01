# Área trapézio e volume esfera - match case

print("0 - Área de um trapézio")
print("1 - Volume de uma esfera")

opcao = int(input("Que opção pretende realizar?: "))

match opcao:
    case 0:
        basemaior = float(input("Digite o comprimento da base maior (cm): "))
        basemenor = float(input("Digite o comprimento da base menor (cm): "))
        altura = float(input("Digite o comprimento da altura (cm): "))
        area_trapezio = ((basemaior + basemenor)/2)*altura
        print(f"A área do trapézio é {area_trapezio:.2f} cm^2.")
    case 1:
        raio = float(input("Digite a comprimento do raio (cm): "))
        volume_esfera = (4/3)*3.14*raio*raio*raio
        print(f"O volume da esfera é {volume_esfera:.2f} cm^3.")
    case _:
        print("Valor incorreto!")