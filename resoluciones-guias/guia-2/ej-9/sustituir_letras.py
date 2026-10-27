#!/bin/python3

"""
Programa que toma un texto y sustituye una letra
"""

import sys

def sustituir_letra(texto, letra, sustituta):
    return texto.replace(letra, sustituta)

def sustituir(texto, tabla):
    nuevo = []
    for linea in texto:
        for letra in linea:
            nueva = tabla.get(letra, letra)
            nuevo.append(nueva)
    return "".join(nuevo)

def parsear_tabla(archivo):
    tabla = {}  # letra, sustituta
    with open(archivo, "r") as archivo:
        for linea in archivo:
            linea = linea.strip().lower()
            entrada = linea.split(" ")
            letra = entrada[0]
            sustituta = entrada[1]
            tabla[letra] = sustituta
    return tabla

def main():
    tabla = sys.argv[1]
    sys.stdout.write("Ingrese texto a desencriptar: \n")
    texto = sys.stdin.read()
    tabla = parsear_tabla(tabla)
    nuevo = sustituir(texto, tabla)
    print(nuevo)

if __name__ == "__main__":
    main()
