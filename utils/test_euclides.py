import sys

def _test_helper_simple(euclides, x, y, expected):
    assert euclides(x, y) == expected, f"({x} : {y}) debe ser {expected}"
    print(f"{f"({x} : {y}) = {expected} ":.<20}...\033[92mOK\033[0m")

def _test_helper_extendido(euclides, x, y, expected):
    mcd, a, b = euclides(x, y)
    assert mcd == expected, f"({x} : {y}) debe ser {expected}"
    assert x * a + y * b == expected, f"{x}*{a} + {y}*{b} debe ser {expected}"
    print(f"{f"({x} : {y}) = {expected} = {x}*{a} + {y}*{b}":.<45}...\033[92mOK\033[0m")

def test_simple(euclides):
    print(f"Testing \033[33m{sys.argv[0]}\033[0m...")
    # algunos asserts para testear que anda
    _test_helper_simple(euclides, 1, 2, 1)
    _test_helper_simple(euclides, 10, 5, 5)
    _test_helper_simple(euclides, 0, 300, 300)
    _test_helper_simple(euclides, 505, 2, 1)
    _test_helper_simple(euclides, 1840, 10, 10)
    _test_helper_simple(euclides, 6, 8, 2)

def test_extendido(euclides):
    print(f"Testing \033[33m{sys.argv[0]}\033[0m...")
    _test_helper_extendido(euclides, 1, 2, 1)
    _test_helper_extendido(euclides, 10, 5, 5)
    _test_helper_extendido(euclides, 0, 300, 300)
    _test_helper_extendido(euclides, 25, 7, 1)
    _test_helper_extendido(euclides, 17, 5, 1)
    _test_helper_extendido(euclides, 1234, 6789, 1)
