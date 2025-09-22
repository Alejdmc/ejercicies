def shell(valor):
    n = len(valor)
    idx = list(range(n))
    gap = n//2
    while gap > 0:
        for i in range(gap, n):
            temp_val = valor[i]
            temp_idx = idx[i]
            j = i
            while j >= gap and valor[j-gap] < temp_val:
                valor[j] = valor[j-gap]
                idx[j] = idx[j-gap]
                j -= gap
            valor[j] = temp_val
            idx[j] = temp_idx
        gap //= 2
    return idx

m = 3
notas = [
    [3,4,5,2,5],
    [5,5,5,5,5],
    [2,3,2,3,4]
]

media_alumno = [sum(n)/5 for n in notas]

media_asig = [sum(notas[i][j] for i in range(m))/m for j in range(5)]

media_total = sum(media_alumno)/m

indices_ordenados = shell(media_alumno.copy())

print("Media por alumno:", media_alumno)
print("Media por asignatura:", media_asig)
print("Media total:", media_total)
print("Orden de alumnos por media descendente:", indices_ordenados)
