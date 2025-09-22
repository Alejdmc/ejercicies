def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivote = arr[len(arr)//2]
    izq = [x for x in arr if x < pivote]
    mid = [x for x in arr if x == pivote]
    der = [x for x in arr if x > pivote]
    return quicksort(izq) + mid + quicksort(der)

def mediana(x):
    ordenado = quicksort(x)
    n = len(ordenado)
    return ordenado[n//2]

x = [7, 2, 9, 4, 5]
print("Mediana:", mediana(x))
