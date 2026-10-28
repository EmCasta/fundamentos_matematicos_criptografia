from test_euclides import test_simple

def euclides(a, b):
    """
    Algoritmo de Euclides para calcular el mcd entre a y b, (a : b)
    """

    x = a
    y = b
    if b > a:
        x = b
        y = a

    while y != 0:
        # (x : y) = (y : r_y(x))
        r = x % y

        x = y
        y = r

    return x

# forma medio rustica para hacer un pequeño test sin importar dependencias
test_simple(euclides)
