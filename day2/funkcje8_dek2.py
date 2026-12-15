# zrobic dekorator
# wypisze wynik duzymi literami
from functools import wraps

print("radek".upper())  # RADEK


def uppercase_decorator(func):
    def wew(*args, **kwargs):
        # *args - dowolna ilosc pozycyjnych
        # **kwargs - dowolna ilośc nazwanych
        return func(*args, **kwargs).upper()

    return wew


@uppercase_decorator
def nasza_funkcja():
    return "Hello World"


@uppercase_decorator
def nasza_funkcja_message(message):
    return "Hello World" + message


print(nasza_funkcja())
# HELLO WORLD

print(nasza_funkcja_message("Radek"))  # HELLO WORLDRADEK


# wypisac tekst na czerwono
# https://en.wikipedia.org/wiki/ANSI_escape_code

def color_decorator(func):
    def wrapper(*args, **kwargs):
        # *args - dowolna ilosc pozycyjnych
        # **kwargs - dowolna ilośc nazwanych
        result = func(*args, **kwargs)
        return "\033[31m" + result + "\033[0m"

    return wrapper


@color_decorator
def nasza_funkcja_kolor(message):
    return f"Podałeś: {message}"


print(nasza_funkcja_kolor("Test koloru"))


# kolejnośc ma znaczenie
@color_decorator
@uppercase_decorator
def nasza_funkcja_dwa_dekoratory(message):
    return f"Podałeś: {message}"


print(nasza_funkcja_dwa_dekoratory("Test dwa"))

# colorama
from colorama import Fore, Style, init

# pip install colorama


init(autoreset=True)


def czerwony_bold(func):
    def wrapper(*args, **kwargs):
        wynik = func(*args, **kwargs)

        print(Style.BRIGHT + Fore.RED + str(wynik) + Style.RESET_ALL)

        return wynik

    return wrapper


@czerwony_bold
def komunikat():
    return "Uwaga! Wystąpił bład!"


komunikat()


def color_decorator_wraps(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        # *args - dowolna ilosc pozycyjnych
        # **kwargs - dowolna ilośc nazwanych
        result = func(*args, **kwargs)
        return "\033[31m" + result + "\033[0m"

    return wrapper


@color_decorator_wraps
def komunikat_wraps(message):
    return f"Podałeś: {message}"


print(komunikat_wraps("Radek"))
print(komunikat_wraps.__name__)  # -> wrapper


# po dodaniu @wraps -> komunikat_wraps
# "__module__", "__name__", "__qualname__", "__doc__", "__annotate__", "__type_params__"

def dekor_z_arg(slowa):
    def dekor(func):
        def wew():
            print("Dekorator przekazał:", slowa)
            return func()

        return wew

    return dekor


@dekor_z_arg("HElo")
def funkcja_argument():
    print("Oryginalna funkcja")


funkcja_argument()
# komunikat_wraps
# Dekorator przekazał: HElo
# Oryginalna funkcja
