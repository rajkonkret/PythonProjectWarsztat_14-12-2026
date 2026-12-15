# lambda - skrócony zapis funkcji
# lambda zwraca wynik
# funkcja anonimowa - nie ma nazwy, możliwośc wykonania w miejscu deklaracji
from functools import reduce, lru_cache


def liczymy(x, y):
    return x + y


print(liczymy(7, 9))  # 16

liczmym2 = lambda x, y: x + y
print(liczmym2(9, 34))  # 43
# mapowanie
liczby = [3, 6, 9, 23, 45, 67, 89, 100, 200, 500]

# stworzyc liste z tymi wartosciami, podniesionymi do potęgi 2
lista_wyn = []
for i in liczby:
    lista_wyn.append(i ** 2)
print(lista_wyn)
# [9, 36, 81, 529, 2025, 4489, 7921, 10000, 40000, 250000]

# list comprehensions
print([i ** 2 for i in liczby])


# [9, 36, 81, 529, 2025, 4489, 7921, 10000, 40000, 250000]

def zmien(x):
    return x ** 2


lista_wyn2 = []
for i in liczby:
    lista_wyn2.append(zmien(i))
print(lista_wyn2)
# [9, 36, 81, 529, 2025, 4489, 7921, 10000, 40000, 250000]

# map() - na kolekcji wykonuje zadaną funkcję
# funkcja wyższego rzędu

print(f"Zastosowanie map(): {list(map(zmien, liczby))}")
# Zastosowanie map(): [9, 36, 81, 529, 2025, 4489, 7921, 10000, 40000, 250000]

# lambda jako funkcja anonimowa
print(f"Zastosowanie map(): {list(map(lambda z: z ** 2, liczby))}")
print(f"Zastosowanie map(): {list(map(lambda z: z ** 3, liczby))}")
print(f"Zastosowanie map(): {list(map(lambda z: z ** 4, liczby))}")

# filtrowanie danych
for i in liczby:
    if i < 10:
        print(i, end=" : ")
# 3 : 6 : 9 :
# sep
# string inserted between values, default a space.
# end
# string appended after the last value, default a newline.
# file
print()

# filter()
print(f"Zastosowanie filter(): {list(filter(lambda z: z < 10, liczby))}")
print(f"Zastosowanie filter(): {list(filter(lambda z: z > 10, liczby))}")
print(f"Zastosowanie filter(): {list(filter(lambda z: z > 100, liczby))}")
# Zastosowanie filter(): [3, 6, 9]
# Zastosowanie filter(): [23, 45, 67, 89, 100, 200, 500]
# Zastosowanie filter(): [200, 500]

# x> 10 x <100
print(f"Zastosowanie filter(): {list(filter(lambda x: x > 10 and x < 100, liczby))}")
print(f"Zastosowanie filter(): {list(filter(lambda x: 10 < x < 100, liczby))}")
# Zastosowanie filter(): [23, 45, 67, 89]

r0 = {'miasto': "Kielce"}
r1 = {"miasto": "Kielce", 'ZIP': "25-900"}

print(r0['miasto'])
print(r1['miasto'])
# Kielce
# Kielce

print(r1['ZIP'])
# print(r0['ZIP']) # KeyError: 'ZIP'

# def d_zip(row):
#     return row.setdefault("ZIP", "00-000")
d_zip = lambda row: row.setdefault("ZIP", "00-000")
print(d_zip(r0))
print(d_zip(r1))
print(r0)
print(r1)
# 25-900
# {'miasto': 'Kielce', 'ZIP': '00-000'}
# {'miasto': 'Kielce', 'ZIP': '25-900'}

lata = [(2000, 29.7), (1001, 33.12), (2010, 32.92)]
print(max(lata))  # (2010, 32.92)
print(min(lata))  # (1001, 33.12)

print(max(lata, key=lambda c: c[1]))  # (1001, 33.12)

print(max(map(lambda c: c[1], lata)))  # 33.12
print(max(map(lambda c: (c[1], c[0]), lata)))  # (33.12, 1001)

a = 10


def funkcja():
    a = 15  # zmienna lokalna
    print(a)


print(a)  # 10
funkcja()  # 15
print(a)  # 10


def funkcja_glob():
    global a
    a = 17
    print(a)


print(a)  # 10
funkcja_glob()  # 17
print(a)  # 17

print(50 * "-")
# reduce()
#  reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates ((((1+2)+3)+4)+5)
print(reduce(lambda x, y: x + y, [1, 2, 3, 4, 5]))  # 15

# *, lista
liczby = [10, 20, 30, 40, 50]
wynik = reduce(lambda x, y: x * y, liczby)
print("Wynik reduce:", wynik)  # Wynik reduce: 12000000


@lru_cache(maxsize=512)
def fib_cached(n):
    if n < 2:
        return n
    return fib_cached(n - 1) + fib_cached(n - 2)


print(fib_cached(5))
print(fib_cached(10))
print(fib_cached.cache_info())
# CacheInfo(hits=9, misses=11, maxsize=512, currsize=11)
print(fib_cached(15))  # 610
print(fib_cached.cache_info())
# CacheInfo(hits=15, misses=16, maxsize=512, currsize=16)

fib_cached.cache_clear()
print(fib_cached.cache_info())
# CacheInfo(hits=0, misses=0, maxsize=512, currsize=0)

imiona = ['Radek', 'Tomek', "Zenek", "Anna", 'Kornelia']

print(imiona)
print(sorted(imiona))
print(sorted(imiona, key=len))
# ['Anna', 'Radek', 'Tomek', 'Zenek', 'Kornelia']

pracownicy = [
    {"imie": "Anna", "pensja": 7500, "wiek": 32},
    {"imie": "Radek", "pensja": 17500, "wiek": 41},
    {"imie": "Tomek", "pensja": 6500, "wiek": 29},
    {"imie": "Marek", "pensja": 12000, "wiek": 35},
]

# pracownik z najwyższą pensją
# najmłodszy
najlepiej_oplacany = max(
    pracownicy,
    key=lambda osoba: osoba['pensja'],
)
print(najlepiej_oplacany)  # {'imie': 'Radek', 'pensja': 17500, 'wiek': 41}

najmlodszy = min(
    pracownicy,
    key=lambda osoba: osoba['wiek'],
)
print(najmlodszy)
# {'imie': 'Tomek', 'pensja': 6500, 'wiek': 29}

# itemgetter
from operator import itemgetter

posortowani = sorted(
    pracownicy,
    key=itemgetter('pensja'),  # lambda osoba: osoba['pensja']
)

print(posortowani)

