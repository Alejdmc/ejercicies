import random,time,bisect

lista=[random.uniform(0,20000) for _ in range(999)]
x=float(input("Número a buscar: "))

lst=lista.copy()
inicio=time.time()
for i in range(len(lst)):
    for j in range(0,len(lst)-i-1):
        if lst[j]>lst[j+1]:
            lst[j],lst[j+1]=lst[j+1],lst[j]
t_burbuja=time.time()-inicio

lst2=lista.copy()
inicio=time.time()
gap=len(lst2)//2
while gap>0:
    for i in range(gap,len(lst2)):
        temp=lst2[i]
        j=i
        while j>=gap and lst2[j-gap]>temp:
            lst2[j]=lst2[j-gap]
            j-=gap
        lst2[j]=temp
    gap//=2
t_shell=time.time()-inicio

def radix(arr):
    arr=[int(a) for a in arr]
    max1=max(arr)
    exp=1
    while max1//exp>0:
        counting=[0]*10
        output=[0]*len(arr)
        for i in arr:
            counting[i//exp%10]+=1
        for i in range(1,10):
            counting[i]+=counting[i-1]
        for i in range(len(arr)-1,-1,-1):
            idx=arr[i]//exp%10
            counting[idx]-=1
            output[counting[idx]]=arr[i]
        arr=output[:]
        exp*=10
    return arr

lst3=lista.copy()
inicio=time.time()
lst3=radix(lst3)
t_radix=time.time()-inicio

i=bisect.bisect_left(lst3,x)
existe=i<len(lst3) and lst3[i]==x
print("Tiempo bubble:",t_burbuja)
print("Tiempo shell:",t_shell)
print("Tiempo radix:",t_radix)
print("Existe x?",existe)
