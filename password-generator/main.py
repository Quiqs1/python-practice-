# Generador de contraseñas aleatorias con longitud que el usuario determina
import string
import secrets


def obtener_caracteres():
    contrasena = ""
    respuesta = input("¿Quieres incluir letras? \n Y o N ").upper()
    if respuesta == "Y":
        contrasena += string.ascii_letters
    respuesta = input("¿Quieres incluir simbolos? \n Y o N ").upper()
    if respuesta == "Y":
        contrasena += string.punctuation
    respuesta = input("¿Quieres incluir numeros? \n Y o N ").upper()
    if respuesta == "Y":
        contrasena += string.digits
    return contrasena


contrasena = obtener_caracteres()
while contrasena == "":
    print("Lo siento, la contraseña debe contener letras, simbolos o numeros ")
    contrasena = obtener_caracteres()

contrasena_final = ""
longitud = int(input("Indica la longitud de tu contraseña: "))
while longitud <= 0:
    longitud = int(input(
        "Lo siento, la contraseña debe ser mayor a 0. \n Ingresa un número válido: "))

for i in range(longitud):
    contrasena_final += secrets.choice(contrasena)

print(contrasena_final)
