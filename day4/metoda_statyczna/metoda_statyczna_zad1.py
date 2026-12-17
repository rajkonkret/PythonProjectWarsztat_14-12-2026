# metoda statyczna - nie potrzebują obiektu klasy

class Matematyka:

    # def dodaj(self, a, b):
    #     return a + b

    @staticmethod
    def dodaj(a, b):
        return a + b


# kalk = Matematyka()
# print(kalk.dodaj(5, 6))

print(Matematyka.dodaj(5, 90))  # 95
print(Matematyka.dodaj(5, 90))  # 95
print(Matematyka.dodaj(1, 3))  # 95
print(Matematyka.dodaj(4, 45))  # 95
