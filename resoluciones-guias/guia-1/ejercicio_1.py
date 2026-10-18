"""
Escribir un programa que tome un archivo de textos y lo encripte usando
el cifrado de Vigenere. O sea, el programa recibe como parámetros un archivo
en algún formato prefijado (como .pdf, .txt, etc) y una llave para Vigenere,
y devuelve un archivo, con el texto encriptado con esa llave.

El programa recibe llave, archivo .txt a encriptar y nombre de archivo resultante
"""

import sys

ALFABETO = ("a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "ñ", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z")
CANT_ARGS = 3

class VigenereEncriptador:
    def __init__(self, llave, archivo, resultado):
        self.llave = llave
        self.archivo = archivo
        self.resultado = resultado

    def encriptar(self):
        with open(self.archivo, "r") as contenido, open(self.resultado, "w") as resultante:
            llave_idx_actual = 0
            while True:
                caracter = contenido.read(1)
                if not caracter:
                    break
                encriptado = self.encriptar_caracter(caracter, self.llave[llave_idx_actual])
                resultante.write(encriptado)
                llave_idx_actual = (llave_idx_actual + 1) % len(self.llave)

    def encriptar_caracter(self, caracter, offset):
        car_minuscula = caracter.lower()
        if car_minuscula not in ALFABETO:
            return caracter
        posicion = ALFABETO.index(car_minuscula)
        nueva_posicion = (posicion + offset) % len(ALFABETO)
        encriptado = ALFABETO[nueva_posicion]
        if car_minuscula == caracter:
            return encriptado
        return encriptado.upper()
            

def parsear_llave(llave):
    elementos = llave.strip().split(",")
    if len(elementos) == 0:
        print("Llave invalida\n.Formato: n1,n2,n3,...nk", file=sys.stderr)
        raise ValueError
    llave = []
    for elem in elementos:
        if not elem.isdecimal():
            print("Formato de llave invalido. Debe contener caracteres numericos.", file=sys.stderr)
            raise ValueError
        numero = int(elem)
        llave.append(numero)
    return llave

def leer_argumentos():
    if len(sys.argv) != 3 + 1:  # 3 + nombre de script
        print("Cantidad de argumentos invalida\nUso: ./comando [llave] [archivo .txt] [resultado]", file=sys.stderr)
        raise ValueError
    llave = parsear_llave(sys.argv[1])
    return VigenereEncriptador(llave, sys.argv[2], sys.argv[3])

def main():
    try:
        encriptador = leer_argumentos()
        encriptador.encriptar()
    except ValueError:
        return
    print(f"{encriptador.archivo} encriptado con llave {",".join(map(lambda x: str(x), encriptador.llave))}, guardado en {encriptador.resultado}")

if __name__ == "__main__":
    main()

