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
