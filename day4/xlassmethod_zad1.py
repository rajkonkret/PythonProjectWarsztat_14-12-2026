# classmethod

class Osoba:
    def __init__(self, imie, nazwisko):
        self.imie = imie
        self.nazwisko = nazwisko

    # zamiennik braku przeciążenia konstruktora
    @classmethod
    def z_nazwy_pelnej(cls, nazwa_pelna):
        imie, nazwisko = nazwa_pelna.split()
        # return  Osoba(a, b)
        return cls(imie, nazwisko)


osoba1 = Osoba("Jan", "Kowalski")
print(osoba1.imie, osoba1.nazwisko)

# Jan Kowalski
a, b = "Jan Kowalski".split()
osoba2 = Osoba(a, b)
print(osoba2.imie, osoba2.nazwisko)

osoba3 = Osoba.z_nazwy_pelnej("Magda Tkacz")
print(osoba3.imie, osoba3.nazwisko)
