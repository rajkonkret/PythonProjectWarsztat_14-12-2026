from typing import Tuple


def odejmij():
    print(10 - 4)


odejmij()  # 6


def odejmij(a, b, c):
    print(a - b - c)


odejmij(4, 5, 6)  # -7


# odejmij()

# argumenty o wartościach domyślnych
# przeciążanie funkcji - symulacja
def odejmij(a=0, b=0, c=0):
    print(a - b - c)


# po pozycji
odejmij()
odejmij(1, 2)
odejmij(1, 2, 3)
# 0
# -1
# -4

# po nazwie
odejmij(c=99)
odejmij(b=99, c=98, a=100)
# -4
# -99
# -97

# mieszane
odejmij(10, 2, c=89)  # -81


# odejmij(c=89, 1, 2)  # SyntaxError: positional argument follows keyword argument

# print(odejmij() + odejmij(6, 9))
# TypeError: unsupported operand type(s) for +: 'NoneType' and 'NoneType'

# funkcje zwracające wynik
def mnozenie(a, b):
    return a * b


print(mnozenie(6, 9))  # 54

zmienna = mnozenie(7, 56)
print("Zmienna:", zmienna)  # Zmienna: 392

print(mnozenie(5, 7) + mnozenie(7, 87))  # 644


# podpowiedzi typów
def mnozenie2(a: int, b: int) -> Tuple[int, int, int]:
    return a, b, a * b


print(mnozenie2(5, 6))  # (5, 6, 30)
print(mnozenie2("A", 9))  # ('A', 9, 'AAAAAAAAA')

a: int = "Radek"
print(a)
wynik = mnozenie2(2, 8)
print(wynik)
print(f"{wynik[0]} * {wynik[1]} = {wynik[2]}")

a, b, wynik = mnozenie2(2, 8)
print(f"{a} * {b} = {wynik}")  # 2 * 8 = 16

# narzędzia skanowania kodu mypy, pyright, ruff
#  pip install mypy
# (.venv) PS C:\Users\CSComarch\PycharmProjects\PythonProjectWarsztat_14-12-2026>
# mypy .\day1\funkcje1.py
# day1\funkcje1.py:11: error: Name "odejmij" already defined on line 4  [no-redef]
# day1\funkcje1.py:15: error: Too many arguments for "odejmij"  [call-arg]
# day1\funkcje1.py:22: error: Name "odejmij" already defined on line 4  [no-redef]
# day1\funkcje1.py:28: error: Too many arguments for "odejmij"  [call-arg]
# day1\funkcje1.py:29: error: Too many arguments for "odejmij"  [call-arg]
# day1\funkcje1.py:35: error: Unexpected keyword argument "c" for "odejmij"  [call-arg]
# day1\funkcje1.py:36: error: Unexpected keyword argument "b" for "odejmij"  [call-arg]
# day1\funkcje1.py:36: error: Unexpected keyword argument "c" for "odejmij"  [call-arg]
# day1\funkcje1.py:36: error: Unexpected keyword argument "a" for "odejmij"  [call-arg]
# day1\funkcje1.py:42: error: Too many arguments for "odejmij"  [call-arg]
# day1\funkcje1.py:42: error: Unexpected keyword argument "c" for "odejmij"  [call-arg]
# day1\funkcje1.py:69: error: Argument 1 to "mnozenie2" has incompatible type "str";
# expected "int"  [arg-type]
# day1\funkcje1.py:71: error: Incompatible types in assignment (expression has type
# "str", variable has type "int")  [assignment]
# day1\funkcje1.py:77: error: Incompatible types in assignment (expression has type
# "int", variable has type "tuple[int, int, int]")  [assignment]
# Found 14 errors in 1 file (checked 1 source file)
# (.venv) PS C:\Users\CSComarch\PycharmProjects\PythonProjectWarsztat_14-12-2026>
