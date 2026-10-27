#!/bin/python3

"""
Desencriptador de Cesar con offset dado.

El offset para desencriptar el texto del ejerciico 10 es 15!

"""

import sys

ABECEDARIO = "abcdefghijklmnopqrstuvwxyz"

def descifrar(texto, desplazamiento):
    texto = texto.strip().lower()
    desencriptado = []
    for letra in texto:
        if not letra in ABECEDARIO:
            desencriptado.append(letra)
            continue
        indice = ABECEDARIO.index(letra)
        nuevo = (indice - desplazamiento) % len(ABECEDARIO)
        letra_nueva = ABECEDARIO[nuevo]
        desencriptado.append(letra_nueva)
    return "".join(desencriptado)

def main():
    offset = int(sys.argv[1])
    sys.stdout.write("Ingrese el texto a desencriptar: \n")
    contenido = sys.stdin.read()
    nuevo = descifrar(contenido, offset)
    print(nuevo)

if __name__ == "__main__":
    main()
