contratos=[
 {"dia":1,"mes":5,"anio":2024,"num":1},
 {"dia":12,"mes":4,"anio":2023,"num":2},
 {"dia":7,"mes":7,"anio":2025,"num":3}
]

for c in contratos:
    c["clave"]=c["anio"]*10000+c["mes"]*100+c["dia"]

ordenados=sorted(contratos,key=lambda x:x["clave"],reverse=True)
for c in ordenados:
    print(c)
