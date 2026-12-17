# wyjątki

# print(2 / 0)
# C:\Users\CSComarch\PycharmProjects\PythonProjectWarsztat_14-12-2026\.venv\Scripts
# \python.exe C:\Users\CSComarch\PycharmProjects\PythonProjectWarsztat_14-12-2026
# \day4\wyjatki\wyjatki_zad1.py
# Traceback (most recent call last):
#   File "C:\Users\CSComarch\PycharmProjects\PythonProjectWarsztat_14-12-2026\day4
#   \wyjatki\wyjatki_zad1.py", line 3, in <module>
#     print(2 / 0)
#           ~~^~~
# ZeroDivisionError: division by zero
#
# Process finished with exit code 1

try:
    print(5 / 0)
except ZeroDivisionError as e:
    print("Bład:", e)


# tworzymy własny wyjątek
class MyException(Exception):
    def __init__(self, message):
        super().__init__(message)


# wprowadzamy liczbe
# x<=0
# ValueError
# Exception
# try - except - else - finally

try:
    x = int(input("Podaj liczbę cąlkowitą większą od zera:"))
    if x <= 0:
        raise MyException("Liczba musi być większa od zera")
except MyException:
    print("Wartość musi być większa od zera")
except ValueError as e:
    print("Bład wqartości:", e)
except Exception as e:
    print("Bład:", e)
else:  # gdy nie ma błędu
    print("Działąnie na x:", x * 2)
finally:  # wykona się zawsze
    print("Koniec")


def dzielenie(a, b):
    try:
        print("Jestem w try")
        return a / b
    except ZeroDivisionError:
        print("Jestem w except")
        return None  # nie stosujemy
    # finally: # dotyczy python starszych niz 3.14
    #     return 20


print(dzielenie(10, 2))
print(dzielenie(10, 0))
# C:\Users\CSComarch\PycharmProjects\PythonProjectWarsztat_14-12-2026\.venv\Scripts\python.exe C:\Users\CSComarch\PycharmProjects\PythonProjectWarsztat_14-12-2026\day4\wyjatki\wyjatki_zad1.py
# C:\Users\CSComarch\PycharmProjects\PythonProjectWarsztat_14-12-2026\day4\wyjatki\wyjatki_zad1.py:56: SyntaxWarning: 'return' in a 'finally' block
#   return 20
# Bład: division by zero
# Podaj liczbę cąlkowitą większą od zera:7
# Działąnie na x: 14
# Koniec
# Jestem w try
# 20
# Jestem w try
# Jestem w except
# 2