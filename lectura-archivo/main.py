with open("texto.txt", "r", encoding="utf-8") as archivo:
    contenido = archivo.read().lower()

for signo in ".,¡!¿?":
    contenido = contenido.replace(signo, "")

palabras = contenido.split()
palabras_ordenadas = sorted(palabras)
palbrasNoRepetidas = sorted(set(palabras))
# palbrasNoRepetidas = sorted(palbrasNoRepetidas)

frecuencias = {}
for palabra in palabras:
    if palabra in frecuencias:
        frecuencias[palabra] += 1
    else:
        frecuencias[palabra] = 1

ordenado = sorted(frecuencias.items(), key=lambda item: item[1], reverse=True)
print(ordenado)
