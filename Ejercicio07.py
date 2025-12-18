import os
direccionActual = os.getcwd()
archivo_original = "Ejercicio07_original.png"
archivo_copia = "Ejercicio07_copia.png"

with open(archivo_original, "rb") as origen:
    with open(archivo_copia, "wb") as destino:
        destino.write(origen.read())

with open(archivo_original, "r") as origen:
    with open(archivo_copia, "w") as destino:
        destino.write(origen.read())
