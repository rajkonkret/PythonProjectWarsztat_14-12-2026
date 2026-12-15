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


print(20 * "-")
for i in wznowienie(6, 8):
    if i == 1001:
        continue  # pomija ten krok
    time.sleep(1)
    print(f"Yield zwraca wartośc: {i}")
