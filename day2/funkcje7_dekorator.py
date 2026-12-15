# dekorator - funkcja, która przyjmuje inną funkcję jako argument
# wykorzystuje mechanizm funkcji zagnieżdzonej
def dekor(func):
    def wew():
        pass

    return wew


def nasza_funkcja():
    print("Funkcja, którą chcemy udekorować")


nasza_funkcja()
