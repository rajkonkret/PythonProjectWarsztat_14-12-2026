from prototyp import Prototyp


class Regular(Prototyp):
    """
    Klasa dziedziczy po klasie abstrakcyjnej
    """

    def __init__(self, x, a):
        super().__init__(x)
        self.a = a
        self.b = x

    def policz(self):
        return (self.x / self.a) * 4

    def info(self, msg):
        return f"Wiadomośc: {str(msg)}"


if __name__ == '__main__':
    print()

