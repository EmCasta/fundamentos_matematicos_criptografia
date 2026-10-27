#!/bin/python3

"""
Contador de frecuencias relativas de las letras en un cyphertext
"""

import sys

ABECEDARIO = "abcdefghijklmnopqrstuvwxyz"

def frecuencia_relativa(texto):
    texto = texto.strip().lower().split(" ")
    letras = []
    for palabra in texto:
        for letra in palabra:
            if letra not in ABECEDARIO:
                continue
            letras.append(letra)
    frecuencias = {}
    for letra in letras:
        frecuencias[letra] = frecuencias.get(letra, 0) + 1
    for frec in frecuencias:
        frecuencias[frec] /= len(letras)
    return frecuencias

def pretty_print(frecuencias):
    print("\nLetra | Frecuencia")
    print("-"*18)
    items = list(frecuencias.items())
    items.sort(key=lambda x: x[1], reverse=True)
    for letra, frec in items:
        print(f"{letra.upper():>5} |{frec:>11.6f}")

def main():
    sys.stdout.write("Ingrese texto cifrado por sustitución: \n")
    texto = sys.stdin.read()
    frecuencias = frecuencia_relativa(texto)
    pretty_print(frecuencias)

if __name__ == "__main__":
    main()
