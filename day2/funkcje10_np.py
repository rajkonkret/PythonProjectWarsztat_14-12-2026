import numpy as np
import tracemalloc

# tracemalloc.start()
#
# lista1 = list(range(10_000_000))
# lista2 = list(range(10_000_000))
#
# current, peak = tracemalloc.get_traced_memory()
# tracemalloc.stop()
#
# print(f"Current memory usage: {current / 1024 ** 2} MB")
# print(f"Peak memory usage: {peak / 1024 ** 2} MB")
# #

# Current memory usage: 762.8765563964844 MB
# Peak memory usage: 762.8765563964844 MB
tracemalloc.start()

# array1 = np.arange(10_000_000, dtype=np.int64)
# array1 = np.arange(10_000_000, dtype=np.int8)
array1 = np.arange(10_000_000, dtype=np.int16)
# array2 = np.arange(10_000_000, dtype=np.int64)
# array2 = np.arange(10_000_000, dtype=np.int8)
array2 = np.arange(10_000_000, dtype=np.int16)

current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()

print(f"Current memory usage: {current / 1024 ** 2} MB")
print(f"Peak memory usage: {peak / 1024 ** 2} MB")
# Current memory usage: 152.5884552001953 MB int64
# Peak memory usage: 152.5884552001953 MB
# Current memory usage: 19.074050903320312 MB int8
# Peak memory usage: 19.074050903320312 MB
# Current memory usage: 38.14753723144531 MB int16
# Peak memory usage: 38.14753723144531 MB
