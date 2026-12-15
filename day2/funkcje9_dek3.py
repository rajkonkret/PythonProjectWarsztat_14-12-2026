# napisać dekorator mierzący czas wykonania funkcji
# time.time()
# time.perf_counter()
import time
import numpy as np


# numpy - praca na tablicach/macierzach

def measure_time(func):
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        execution_time = time.perf_counter() - start_time

        print(f"Czas wykonania funkcji: {func.__name__}: {execution_time}")

        return result

    return wrapper


lista1 = list(range(10_000_000))
lista2 = list(range(10_000_000))

array1 = np.arange(10_000_000, dtype=np.int64)
array2 = np.arange(10_000_000, dtype=np.int64)


@measure_time
def my_time():
    time.sleep(1)


@measure_time
def add_with_for():
    result = []

    for i in range(len(lista1)):
        suma = lista1[i] + lista2[i]
        result.append(suma)
    return "OK FOR"


@measure_time
def add_lc():
    result = [lista1[i] + lista2[i] for i in range(len(lista1))]
    return "OK Lc"


@measure_time
def add_zip():
    result = [a + b for a, b in zip(lista1, lista2)]
    return "OK ZIP"


@measure_time
def add_np():
    result = array1 + array2  # broadcasting
    return "OK ZIP"


my_time()  # Czas wykonania funkcji: my_time: 1.0005788999988
add_with_for()  # Czas wykonania funkcji: add_with_for: 1.1236367999954382
add_lc()  # Czas wykonania funkcji: add_lc: 0.9507408999925246
add_zip()  # Czas wykonania funkcji: add_zip: 0.8894393999944441
add_np()  # Czas wykonania funkcji: add_np: 0.043300000004819594
