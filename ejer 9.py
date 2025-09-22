import random, time

def radix(arr):
    arr = arr[:]
    max1 = max(arr)
    exp = 1
    while max1 // exp > 0:
        conteo = [0] * 10
        salida = [0] * len(arr)
        for i in arr:
            conteo[i // exp % 10] += 1
        for i in range(1, 10):
            conteo[i] += conteo[i - 1]
        for i in range(len(arr) - 1, -1, -1):
            idx = arr[i] // exp % 10
            conteo[idx] -= 1
            salida[conteo[idx]] = arr[i]
        arr = salida[:]
        exp *= 10
    return arr

arr = [random.randint(1, 500) for _ in range(10000)]

bins = [[] for _ in range(501)]
start = time.time()
for x in arr:
    bins[x].append(x)
bin = []
for b in bins:
    bin.extend(b)
t_bin = time.time() - start

start = time.time()
radix = radix(arr)
t_radix = time.time() - start

print("Tiempo binsort:", t_bin)
print("Tiempo radixsort:", t_radix)
