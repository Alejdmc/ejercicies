import random, time, bisect

A = sorted(random.randint(0,1999) for _ in range(2000))
B = [random.randint(0,1999) for _ in range(500)]

def busqueda_secuencial(A, x):
    for v in A:
        if v==x:
            return True
    return False

def busqueda_binaria(A, x):
    i = bisect.bisect_left(A,x)
    return i != len(A) and A[i]==x

start=time.time()
for b in B:
    busqueda_secuencial(A,b)
t1=time.time()-start

start=time.time()
for b in B:
    busqueda_binaria(A,b)
t2=time.time()-start

print("Tiempo secuencial:", t1)
print("Tiempo binaria:", t2)
