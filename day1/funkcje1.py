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
