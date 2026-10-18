"""
Escribir un programa que tome un archivo encriptado usando el cifrado de Vigenere
y lo desencripte. O sea, el programa recibe como parámetros el archivo en algún
formato prefijado (como .pdf, .txt) encriptado con Vigenere con una llave conocida,
y devuelve un archivo, con el texto desencriptado.
"""

import sys

ALFABETO = ("a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "ñ", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z")
CANT_ARGS = 3

class VigenereDesencriptador:
    def __init__(self, llave, archivo, resultado):
        self.llave = llave
        self.archivo = archivo
        self.resultado = resultado

    def desencriptar(self):
        with open(self.archivo, "r") as contenido, open(self.resultado, "w") as resultante:
            llave_idx_actual = 0
            while True:
                caracter = contenido.read(1)
                if not caracter:
                    break
                desencriptado = self.desencriptar_caracter(caracter, self.llave[llave_idx_actual])
                resultante.write(desencriptado)
                llave_idx_actual = (llave_idx_actual + 1) % len(self.llave)

    def desencriptar_caracter(self, caracter, offset):
        car_minuscula = caracter.lower()
        if car_minuscula not in ALFABETO:
            return caracter
        posicion = ALFABETO.index(car_minuscula)
        nueva_posicion = (posicion - offset) % len(ALFABETO)
        desencriptado = ALFABETO[nueva_posicion]
        if car_minuscula == caracter:
            return desencriptado
        return desencriptado.upper()
            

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
        print("Cantidad de argumentos invalida\nUso: ./comando [llave] [archivo encriptado] [resultado]", file=sys.stderr)
        raise ValueError
    llave = parsear_llave(sys.argv[1])
    return VigenereDesencriptador(llave, sys.argv[2], sys.argv[3])

def main():
    try:
        desencriptador = leer_argumentos()
        desencriptador.desencriptar()
    except ValueError:
        return
    print(f"{desencriptador.archivo} desencriptado con llave {",".join(map(lambda x: str(x), desencriptador.llave))}, guardado en {desencriptador.resultado}")

if __name__ == "__main__":
    main()

