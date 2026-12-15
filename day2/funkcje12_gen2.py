import time


def wznowienie(n, k):
    print("Wstrzymanie działąnia")
    yield 1001

    print("Wznowienie działania")
    n = 3 * n
    yield n - k

    print("Wznowieie działania - mnozenie")
    yield n * k

    print("Wznowienie działania - dzielenie")
    yield n / k


# print(20 * "-")
# for i in wznowienie(6, 8):
#     if i == 1001:
#         continue  # pomija ten krok
#     time.sleep(1)
#     print(f"Yield zwraca wartośc: {i}")

print(20 * "-")


def gen4():
    i = 1
    while True:
        yield i * i
        i += 1


generator4 = gen4()
print(next(generator4))
print(next(generator4))
print(next(generator4))
print(next(generator4))
print(next(generator4))
print(next(generator4))


def gen5():
    i = 1
    while True:
        command = yield i * i
        print(command)
        if command == "OK":
            print("Jestem generatorem")
        elif command == "stop":
            break  # zatrzymanie generatora
        i += 1


g5 = gen5()
print(next(g5))
print(next(g5))
print(next(g5))
g5.send("OK")

try:
    g5.send("stop")
except StopIteration:
    print("Koniec danych")
# Koniec danych
# next(g5)  # StopIteration

g5.close()  # zatrzymanie generatora i przekaznie do gc by usunął


def fibo_with_index(n):
    a, b = 0, 1
    for ind in range(n):
        yield ind, a
        a, b = b, a + b


fib = fibo_with_index(10)
print(next(fib))  # (0, 0)
print(next(fib))  # (1, 1)
print(next(fib))  # (2, 1)
print(next(fib))  # (3, 2)
print(next(fib))  # (4, 3)

for i, n in fibo_with_index(5):
    print(f"Pozycja: {i}, element: {n}")
