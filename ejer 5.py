def quicksort_parejas(M,E):
    if len(M)<=1:
        return M,E
    pivote=M[len(M)//2]
    izqM,izqE,midM,midE,derM,derE=[],[],[],[],[],[]
    for m,e in zip(M,E):
        if m<pivote:
            izqM.append(m);izqE.append(e)
        elif m==pivote:
            midM.append(m);midE.append(e)
        else:
            derM.append(m);derE.append(e)
    iM,iE=quicksort_parejas(izqM,izqE)
    dM,dE=quicksort_parejas(derM,derE)
    return iM+midM+dM,iE+midE+dE

Maestro=[5,2,9,1]
Esclavo=['a','b','c','d']
M2,E2=quicksort_parejas(Maestro,Esclavo)
print(M2,E2)
