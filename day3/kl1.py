# klasa - szablon, przepis
# cechy (zmienne)
# metody (funkcje)
# obiekty klasy (instancja)
# klasa musi zostac najpierw zadeklarowana
# tworzenie obiektu uruchamia metodę inicjalizującą __init__ - konnstruktor
# hermetyzacja, dziedziczenie, polimorfizm, abstrakcja

# KISS, DRY, SOLID
import math


class MyFirstClass:
    """
    Klasa w Pythona
    """

    def __init__(self, x=0, y=0):
        """
        Metoda inicjalizująca
        :param x:
        :param y:
        """
        # self - obiekt
        # self.x = x
        # self.y = y
        self.move(x, y)

    def move(self, x: int, y: int) -> None:
        """
        Zmienia x i y na nowe wartości
        :param x:
        :param y:
        :return:
        """
        self.x = x
        self.y = y

    def reset(self):
        self.move(0, 0)

    def calculate(self, other: "MyFirstClass") -> float:
        """
        For a two dimensional point (x, y),
         gives the hypotenuse using the Pythagorean theorem: sqrt(x*x + y*y).
        :param other:
        :return:
        """

        return math.hypot(self.x - other.x, self.y - other.y)

    def __str__(self) -> str:
        return f"{self.x, self.y}"


print(MyFirstClass.__doc__)
# Kalsa w Pythona

# print(print.__doc__)
#  cd .\day3
#  pydoc -b
# pydoc -w .\kl1.py

ob = MyFirstClass()
print(ob)  # <__main__.MyFirstClass object at 0x0000017624443B60>
print(ob.x)
print(ob.y)

point1 = MyFirstClass(5, 9)
print(point1.x)
print(point1.y)

point1.move(56, 93)
print(point1)
# po nadpisaniu __str__
# (56, 93)

# reset()
point1.reset()
print(point1)
# (0, 0)

point2 = MyFirstClass()
point2.move(78, 65)
print(point2)  # (78, 65)

print(point2.calculate(point1))  # 101.53324578678651
