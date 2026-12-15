# dekorator - funkcja, która przyjmuje inną funkcję jako argument
# wykorzystuje mechanizm funkcji zagnieżdzonej
def dekor(func):
    def wew():
        print("Dekorator, dodakowy wynik")
        return func()

    return wew


@dekor
def nasza_funkcja():
    print("Funkcja, którą chcemy udekorować")


nasza_funkcja()
# Funkcja, którą chcemy udekorować

# po dodaniu dekoratora
# Dekorator, dodakowy wynik
# Funkcja, którą chcemy udekorować
