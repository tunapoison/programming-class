# While loops

conta = 0
while conta <= 10: # ou while(conta<=10):
    print(conta)
    conta += 1

conta = 0
while True:
    print(conta)
    conta += 1
    if conta == 10000:
        break # termina o ciclo quando a conta chega a 10000 (0-9999)
# Conta de 0 a 9999 porque quando break == 10000 o ciclo é terminado pelo break, não contando esse número

conta = 0
while True: # infinito se não terminar o ciclo com break
    print(conta)
    conta += 1