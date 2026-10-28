from test_euclides import test_extendido

def euclides(a, b):
    """
    Algoritmo de Euclides para calcular el mcd entre a y b, (a : b).
    Retorna la combinación lineal entre a y b: (a : b) = al + bk
    """

    x = a
    y = b
    if b > a:
        x = b
        y = a

    factores = {x: (1, 0), y: (0, 1)}

    while y != 0:
        # (x : y) = (y : r_y(x))
        r = x % y

        # x = qy + r => x - qy = r
        # en definitiva r = lx - ky
        l = 1   # factor de x en r
        q = -(x // y)  # factor de y en r
        k = 0

        lx, kx = factores[x]
        l = lx
        k = kx

        ly, ky = factores[y]
        l += ly * q
        k += ky * q
        
        factores[r] = (l, k)
        x = y
        y = r

    l, k = factores[x]
    if b > a:
        return x, k, l
    return x, l, k

# forma medio rustica para hacer un pequeño test sin importar dependencias
test_extendido(euclides)
