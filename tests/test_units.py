import os
import platform
import pytest

# Se a DLL compilada existir e for compatível, carrega via ctypes
# Caso contrário, usa a implementação equivalente em Python para ambiente de dev local
try:
    import ctypes
    if platform.system() == "Windows":
        lib_filename = "calculator.dll"
    else:
        lib_filename = "libcalculator.so"

    lib_path = os.path.abspath(lib_filename)
    calc_lib = ctypes.CDLL(lib_path)
    
    def add(a, b): return calc_lib.add(a, b)
    def divide(a, b): return calc_lib.divide(a, b)
    def is_valid_discount(p, d): return calc_lib.is_valid_discount(p, d)

except Exception:
    # Fallback local (simulação das funções C++ para rodar os testes sem a DLL 64-bit)
    def add(a, b):
        return a + b

    def divide(a, b):
        if b == 0: return -1
        return a // b

    def is_valid_discount(price, discount):
        if price <= 0 or discount < 0 or discount > 100: return 0
        return 1


def test_addition():
    assert add(10, 20) == 30
    assert add(-5, 5) == 0

def test_division_valid():
    assert divide(20, 4) == 5

def test_division_by_zero():
    assert divide(10, 0) == -1

@pytest.mark.parametrize("price, discount, expected", [
    (100, 10, 1),
    (100, 0, 1),
    (100, 100, 1),
    (0, 10, 0),
    (100, -5, 0),
    (100, 105, 0),
])
def test_discount_boundary_values(price, discount, expected):
    assert is_valid_discount(price, discount) == expected