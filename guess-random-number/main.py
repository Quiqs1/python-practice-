import random

numero = random.randint(1, 20)

for i in range(10):
    intento = int(input("Ingresa el numero por adivinar: "))
    if intento == numero:
        print("Número Correcto!")
        break
    else:
        print(f"Te quedan {9-i} intentos")
else:
    print("Perdiste")
