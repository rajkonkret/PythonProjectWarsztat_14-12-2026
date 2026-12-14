# https://peps.python.org/pep-0008/
# lower_case_with_underscores -> snake_case
import sys
from pstats import add_callers

print("")
print('')
# Blake

print("pierwsza linia")
print('druga linia')
# pierwsza linia
# druga linia
# ctrl alt l - formatowanie kodu

# ctrl / - komentarz
# print("trzecia linia')
#   File "C:\Users\CSComarch\PycharmProjects\PythonProjectWarsztat_14-12-2026\day1
#   \wprowadzenie.py", line 14
#     print("trzecia linia')
#           ^
# SyntaxError: unterminated string literal (detected at line 14)
#
# Process finished with exit code 1

"""
Komentarz
    wielolinijkowy - docstring"""

info = """
tekst 
wielolinijkowy
    zachowuje
        formatowanie"""
print(info)
# "tekst
# wielolinijkowy
#     zachowuje
#         formatowanie"

# typownaie dynamiczne
print(type(info))  # <class 'str'>, tekstowy
info = 90
print(type(info))  # <class 'int'>

print(sys.int_info)
# sys.int_info(bits_per_digit=30, sizeof_digit=4,
# default_max_str_digits=4300, str_digits_check_threshold=640)

print("12" + "48")  # 1248, łaczenie tekstów
print(12 * "40")  # 404040404040404040404040

# type hint
info: str = "Radek"
info = 90
print(info)
# mypy, pyright, ruff

print(int(12) * int(40))  # 480
# isinstance

# float - liczby zmiennoprzecinkowe
print(sys.float_info)
# sys.float_info(max=1.7976931348623157e+308, max_exp=1024, max_10_exp=308,
# min=2.2250738585072014e-308, min_exp=-1021,
# min_10_exp=-307, dig=15, mant_dig=53, epsilon=2.220446049250313e-16, radix=2,
# rounds=1)

# problem zaokrąglenia
print(0.1 + 0.9)  # 1.0
print(0.1 + 0.2)  # 0.30000000000000004
# For example, in a floating-point arithmetic with five base-ten digits,
# the sum 12.345 + 1.0001 = 13.3451 might be rounded to 13.345.
# decimal() - pozwala ominąc problem zaokrąglen

# boolean
# True, False
print(bool(100))  # True
print(bool("radek"))  # True

print(bool(""))  # False

print(bool("0"))  # True
print(bool(0))  # False

# complex

# kolekcje, sekwencje
# moze przechowywac dowolna ilość danych, dowolne typu na raz

# lista - zachowuje kolejnośc przy dodawaniu eleemntów, mutowalna
imiona = ['Jan', "Piotr", "Anna", "Rafał", "Nadia", "Michał"]
print(imiona)
# ['Jan', 'Piotr', 'Anna', 'Rafał', 'Nadia', 'Michał']
#    0       1        2       3        4        5
#    -6      -5       -4      -3       -2       -1
print(imiona[len(imiona) - 1])  # Michał
print(imiona[-1])  # Michał

print(imiona[-2])  # Nadia
print(imiona[1])  # Piotr

# slicowanie - fragment listy
print(imiona[2:4])  # ['Anna', 'Rafał'], z prawej otwarty
print(imiona[1:])  # z ostatnim włacznie, ['Piotr', 'Anna', 'Rafał', 'Nadia', 'Michał']

print(imiona[10:35])  # []
print(imiona[3:0])  # []
print(imiona[-3:0])  # []
print(imiona[0:-3])  # ['Jan', 'Piotr', 'Anna']

imiona_p = imiona[::2]  # [start:stop:krok] #
print(imiona_p)  # ['Jan', 'Anna', 'Nadia']

lista_p = []
lista_p2 = list()
print(lista_p)  # []
print(lista_p2)  # []

lista_p.append("Karol")
print(lista_p)  # ['Karol']
lista_p.append("Radek")
lista_p.append("Anna")
lista_p.append("Tomek")
lista_p.append("Marek")
print(lista_p)
# ['Karol', 'Radek', 'Anna', 'Tomek', 'Marek']

lista_p.insert(1, "Jan")
print(lista_p)  # ['Karol', 'Jan', 'Radek', 'Anna', 'Tomek', 'Marek']

lista_p.remove("Jan")  # pierwszy z lewej
print(lista_p)  # ['Karol', 'Radek', 'Anna', 'Tomek', 'Marek']

# garbage collector
del imiona[3]
print(imiona)  # ['Jan', 'Piotr', 'Anna', 'Nadia', 'Michał']

del lista_p2
# ['Jan', 'Piotr', 'Anna', 'Nadia', 'Michał']
# print(lista_p2)  # NameError: name 'lista_p2' is not defined. Did you mean: 'lista_p'?

# numerowanie kolekcji
# 111 Radek
for i in enumerate(imiona, 111):
    print(i)
# (111, 'Jan')
# (112, 'Piotr')
# (113, 'Anna')
# (114, 'Nadia')
# (115, 'Michał')
# krotka - tuple - niemutowalna kolekcji, do odczytu
# pozwala lepiej zaradzać pamięcia

# (115, 'Michał') => 115 Michał
for i in enumerate(imiona, 111):
    print(i[0], i[1])
# 111 Jan
# 112 Piotr
# 113 Anna
# 114 Nadia
# 115 Michał
a, b = (115, 'Michał')  # rozpakowanie krotki
print(a, b)  # 115 Michał

for index, wartosc in enumerate(imiona, 111):
    print(index, wartosc)
    print(f"index -> {index}, wartosc -> {wartosc}")
# 111 Jan
# 112 Piotr
# 113 Anna
# 114 Nadia
# 115 Michał
# index -> 115, wartosc -> Michał

print(
    "index -> {}, wartosc -> {}".format(index, wartosc),
)  # index -> 115, wartosc -> Michał

print("index:", index, "wartosc:", wartosc)  # index: 115 wartosc: Michał

# dedykowana do logów, lazy
print("a: %i b: %s" % (index, wartosc))  # a: 115 b: Michał

nowe_imie = imiona  # kopia referencja, adres w pamieci
print(nowe_imie)
print(imiona)
# ['Jan', 'Piotr', 'Anna', 'Nadia', 'Michał']
# ['Jan', 'Piotr', 'Anna', 'Nadia', 'Michał']
nowa_lista = imiona.copy()  # kopia elementów

imiona.clear()  # usunięcie wszystkich elementów z listy
print(nowe_imie)  # []
print(imiona)  # []

print(id(imiona))  # 2268558056512
print(id(nowe_imie))  # 2268558056512
print(nowa_lista)  # ['Jan', 'Piotr', 'Anna', 'Nadia', 'Michał']

nowe_imie.append("Radek")
print(imiona)
print(nowe_imie)
# ['Radek']
# ['Radek']

pimie = imiona[:]
qimie = list(imiona)
print(id(pimie))  # 2183234666304
print(id(qimie))  # 2183236826688
print(id(imiona))  # 2183231888448

# zbiór, set
# przechowuje unikalne wartości
# nie zachowuje kolejności
# nie ma indeksu
# hashowane

drzewa = {'jodła', 'buk', "Świerk", 'dąb', "klon"}
print(drzewa)
# {'Świerk', 'dąb', 'buk', 'jodła', 'klon'}

drzewa.add("osika")
drzewa.add("osika")
drzewa.add("osika")
drzewa.add("osika")
print(drzewa)
# {'osika', 'klon', 'Świerk', 'buk', 'jodła', 'dąb'}
print(type(drzewa))  # <class 'set'>

# pusty zbiór
pusty_zbior = set()
print(pusty_zbior)  # set()

lista = [1, 2, 3, 44, 5, 7, 7, 6, 6, 5, 1, 2, 3]
zbior = set(lista)
print(zbior)  # {1, 2, 3, 5, 6, 7, 44} - brak zachowania kolejności

# słownik - klucz:wartosc
# { "name":"John", "age":30, "city":None } # none -> null
# json - słownik jest odwzorowaniem jsona
pusty_slownik = {}
print(type(pusty_slownik))
print(pusty_slownik)  # {}

osoba = {
    "id": 89,
    "imie": "Tadeusz",
    "rok": 1976,
    "miasto": "Łódź",
}
print(osoba)
# {'id': 89, 'imie': 'Tadeusz', 'rok': 1976, 'miasto': 'Łódź'}
print(type(osoba))
# <class 'dict'>

print(osoba['miasto'])  # Łódź
# print(osoba['Miasto'])  # KeyError: 'Miasto'

print(osoba.get('miasto'))  # Łódź
print(osoba.get('Miasto'))  # None
print(osoba.get('Miasto', "Barcelona"))  # Barcelona

if osoba.get("miasto"):
    print(osoba.get("miasto"))
# Łódź

print(osoba.keys())  # dict_keys(['id', 'imie', 'rok', 'miasto'])
print(osoba.values())  # dict_values([89, 'Tadeusz', 1976, 'Łódź'])
print(osoba.items())
# dict_items([('id', 89), ('imie', 'Tadeusz'), ('rok', 1976), ('miasto', 'Łódź')])

lista = [1, 2, 3, 4, 4, 7, 7, 6, 5, 1, 2, 3]
print(dict.fromkeys(lista))
# {1: None, 2: None, 3: None, 4: None, 7: None, 6: None, 5: None}
print(list(dict.fromkeys(lista)))
# [1, 2, 3, 4, 7, 6, 5] nie tracimy kolejnosci

# Counter

# pętle
# while - sterowana warunkiem
licznik = 0
while True:
    print("Dane")
    licznik += 1
    if licznik > 8:
        break

licznik = 0
while licznik < 8:
    licznik += 1
    print("Licznik dane 2")

# przekaski = ['hotdog', 'pizza', 'hamburger', "frytki"]
#
# choice = input("Podaj przekąskę:")
#
# # wybor = ""
# # while wybor not in przekaski:
# #     wybor = input("Podaj przekąskę")
#
# prompt = "Podaj przekąskę"

#  operator morsa, walrus operator
# while (choice := input(prompt)) not in przekaski:
#     print("Nie ma")
# # Podaj przekąskę:ser
# # Podaj przekąskępizza
#
# name = "Radek"
# # gdy długosc tekstu wieksza niz 4 wypisac:
# # Długośc wieksza ni 4, wynosi: ...
#
# if (length := len(name)) > 4:
#     print(f"Długoś tekstu większa niż 4, wynosi: {length}")
#     # Długoś tekstu większa niż 4, wynosi: 5

print(chr(223))  # ß, wypisuje znak o kodzie

name1 = "GROSS"
name2 = "groß"

print(name1.lower() == name2.lower())  # False
print(name1.casefold() == name2.casefold())  # True

odp = "Radek"

if odp == "radek":
    print("Radek")
elif odp == "Tomek":
    print("Tomek")
else:
    print("Nie znam Cię")
# Nie znam Cię

# od pythona 3.10 -> match case

# odp = input("Podaj imię: ")
#
# # strip() - z początku i konca usunie białe znaki
# # More specifically, make the first character have upper case and the rest lower case.
# match odp.casefold().strip().capitalize():
#     case "Radek":
#         print("Ok")
#     case "Tomek":
#         print("Też ok")
#     case _: # odpowiednik else
#         print("Nie znam")

# dane = [1, 2, 3]
dane = {"nazwa": "Radek", "wiek": 43}
match dane:
    case [a, b, c]:
        print(f"Lista z trzema elementami {a=}, {b=}, {c=}")

    case {"nazwa": n, "wiek": w}:
        print(f"Słownik: {n}, wiek: {w}")

    case _:
        print("Błędny typ danych")
# Lista z trzema elementami a=1, b=2, c=3
# Słownik: Radek, wiek: 43


lista = [1, 2]
lista2 = [3, 4]

lista.append(lista2)
print(lista)  # [1, 2, [3, 4]]

lista = [1, 2]
lista2 = [3, 4]
lista.extend(lista2)  # rozpakowanie sekwencji
print(lista)  # [1, 2, 3, 4]
