class A:
    """
    Kalsa A
    """

    def method(self):
        print("Metoda z klasy A")


a = A()
a.method()


# Metoda z klasy A


class B:
    """
    Kalsa B
    """

    def method(self):
        print("Metoda z kalsy B")


b = B()
b.method()  # Metoda z kalsy B


class C(B, A):
    """
    Klasa dziedziczy po klasie B i A
    """


c = C()
c.method()
# Metoda z kalsy B
print(C.__mro__)


# (<class '__main__.C'>, <class '__main__.B'>, <class '__main__.A'>, <class 'object'>)

class D(A, B):
    """
    Dziedziczy po A i B
    """


d = D()
d.method()  # Metoda z klasy A
print(D.__mro__)


# (<class '__main__.D'>, <class '__main__.A'>, <class '__main__.B'>, <class 'object'>)

class E(A, B):
    def method(self):
        print("Metoda z kalsy E")


e = E()
e.method()  # Metoda z kalsy E
print(E.__mro__)
# (<class '__main__.E'>, <class '__main__.A'>, <class '__main__.B'>, <class 'object'>)
