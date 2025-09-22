import random

def particion(arr, baj, alt):
    pivote = arr[alt]
    i = baj - 1
    for j in range(baj, alt):
        if arr[j] <= pivote:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i+1], arr[alt] = arr[alt], arr[i+1]
    return i + 1

def quicksort(arr, baj, alt):
    if baj < alt:
        p = particion(arr, baj, alt)
        quicksort(arr, baj, p - 1)
        quicksort(arr, p + 1, alt)

def mezclar_ordenadas(A, B):
    i = j = 0
    C = []
    while i < len(A) and j < len(B):
        if A[i] < B[j]:
            C.append(A[i]); i += 1
        else:
            C.append(B[j]); j += 1
    if i < len(A):
        C.extend(A[i:])
    if j < len(B):
        C.extend(B[j:])
    return C

if __name__ == "__main__":

    A = [random.randint(0, 100) for _ in range(100)]
    B = [random.randint(0, 100) for _ in range(60)]

    quicksort(A, 0, len(A) - 1)
    quicksort(B, 0, len(B) - 1)

    C = mezclar_ordenadas(A, B)

    print("len A:", len(A), "len B:", len(B), "len C:", len(C))
    print("Primeros 10 de A (ordenados):", A[:10])
    print("Primeros 10 de B (ordenados):", B[:10])
    print("Primeros 20 de C (mezcla):", C[:20])

    assert C == sorted(A + B), "ERROR: C no coincide con la mezcla ordenada de A y B"
    print("Verificación: OK — C está correctamente ordenada.")
