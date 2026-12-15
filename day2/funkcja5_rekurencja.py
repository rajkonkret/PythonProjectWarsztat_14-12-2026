# funkcja rekurencyjna
# funkcja wywołuje sama siebie
from functools import lru_cache


def silnia(n):
    if n == 0:
        return 1
    else:
        return n * silnia(n - 1)


print(silnia(5))


# nwd
def nwd(a, b):
    if b == 0:
        return a
    return nwd(b, a % b)  # % - modulo, reszta z dzielenia


print(nwd(48, 18))  # 6


@lru_cache(maxsize=512)
def fib_cached(n):
    if n < 0:
        raise ValueError("n nie może być ujemne")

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

#  zsumowac wszystkie wartości słownika
nested_data = {
    "a": 1,
    "b": {
        "c": 2,
        "d": [3, 4, {"e": 5}],
    },
    "f": [6, 7],
}


# isinstance

def sum_nested(data):
    total = 0

    if isinstance(data, dict):
        for value in data.values():
            total += sum_nested(value)
    elif isinstance(data, list):
        for item in data:
            total += sum_nested(item)
    elif isinstance(data, (int, float)):
        total += data

    return total


result = sum_nested(nested_data)
print("Sum nested is:", result)
# Sum nested is: 28
