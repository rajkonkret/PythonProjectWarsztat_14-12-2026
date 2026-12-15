# generator - generuje wartości w momencie kiedy są potrzebne
# lazy
# pozwalają oszczędzic pamięć
import time


def kwadrat(n):
    for x in range(n):
        print(x ** 2)


kwadrat(5)


def kwadrat_gen(n):
    for x in range(n):
        yield x ** 2


kwa = kwadrat_gen(10)
print(kwa)  # <generator object kwadrat_gen at 0x00000160F2EBDA80>

# next() - wypisz kolejny eleemnt danych

print(next(kwa))
print(next(kwa))
print(next(kwa))
print(next(kwa))
print(next(kwa))

print("zrób cokolwiek")
print("Wykonaj zadanie...")

print(type(kwa))  # <class 'generator'>

print(next(kwa))
print(next(kwa))
print(next(kwa))
print(next(kwa))
print(next(kwa))

# dane wyczerpane
# print(next(kwa))  # StopIteration

try:
    print(next(kwa))
except StopIteration:
    print("Koniec danych")
# 81
# Koniec danych

kwa2 = kwadrat_gen(10)

for k in kwa2:
    print(k)
    print('przetwarzam dane...')
    time.sleep(2)

kwa3 = kwadrat_gen(5)
kwa4 = kwadrat_gen(5)

print(next(kwa3))
print(next(kwa3))
print(next(kwa3))

print(next(kwa4))
print(next(kwa4))
print(next(kwa4))

print(next(kwa3))
