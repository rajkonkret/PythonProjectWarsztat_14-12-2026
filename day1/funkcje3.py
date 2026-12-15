# funkcje wyższego rzędu
# funkcja, która przyjmuje inną funkcję jako argument

def witaj(imie):
    return f"Miło Cię widzieć {imie}"


def konkurs(imie, miejsce, punkty):
    return f"Uczestnik konkursu: {imie}, miejsce: {miejsce}, liczba punktów: {punkty}"


def bonus(punkty):
    if punkty > 50:
        bn = punkty + 10
    else:
        bn = punkty
    return f"Liczbaa punktów z bonusem: {bn}"


def osoba(funkcja, *args):
    # funkcja wyższego rzędu
    # *args - dowolna ilośc argumentów przekazanych pozycyjnie
    return funkcja(*args)  # witaj(*args)


def multiosoba(*args):
    print(bonus(args[2]))
    print(f"Imie: {args[0]}")
    print(konkurs(*args))

    return "opublikowano wyniki konkurus"


print(osoba(witaj, "Leon"))
print(osoba(konkurs, "Leon", "Szczebrzeszyn", 89))
# Uczestnik konkursu: Leon, miejsce: Szczebrzeszyn, liczba punktów: 89

print(multiosoba("Anna", "Toruń", 90))


# Liczbaa punktów z bonusem: 100
# Imie: Anna
# Uczestnik konkursu: Anna, miejsce: Toruń, liczba punktów: 90
# opublikowano wyniki konkurus

# https://naukapythona.pl/

def fun_args(*args):  # dowolna ilość argumentó pozycyjnych
    print(args)
    print(type(args))


fun_args()
fun_args(1, 2, 3)
fun_args(1, 2, 3, 4, 5, 6, 7, 8, 9)


# ()
# <class 'tuple'>
# (1, 2, 3)
# <class 'tuple'>
# (1, 2, 3, 4, 5, 6, 7, 8, 9)
# <class 'tuple'>

def fun_kwargs(**kwargs):  # dowolna ilośc arg po nazwie (słownikowe)
    print(kwargs)
    print(type(kwargs))


fun_kwargs()
fun_kwargs(a=10)
fun_kwargs(a=10, b=56, name="Radek")


# {}
# <class 'dict'>
# {'a': 10}
# <class 'dict'>
# {'a': 10, 'b': 56, 'name': 'Radek'}
# <class 'dict'>


def all_args(*args, **kwargs):
    print(args, kwargs)


all_args()
all_args(1, 2, 3)
all_args(a=10)
all_args(1, 2, z=90)
# () {}
# (1, 2, 3) {}
# () {'a': 10}
# (1, 2) {'z': 90}
