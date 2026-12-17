# kalsa abstrakcyjna
# nie można stworzyc obietku tej klasy
# posiada metedę abstrakcyjna

from abc import ABC, abstractmethod


class Prototyp(ABC):
    """
    Klasa abstrakcyjna
    """

    def __init__(self, x):
        self.x = x

    def msg(self):
        print("Metoda nieabstrakcyjna klasy abstrakcyjna")

    @abstractmethod
    def policz(self):
        pass

    @abstractmethod
    def info(self, msg):
        pass
