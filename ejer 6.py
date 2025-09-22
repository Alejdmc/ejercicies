empleados=[
    {"nombre":"Ana","ventas":5000,"antiguedad":3},
    {"nombre":"Luis","ventas":8000,"antiguedad":5},
    {"nombre":"Marta","ventas":4000,"antiguedad":1}
]
ordenados=sorted(empleados,key=lambda x:x["ventas"],reverse=True)
for e in ordenados:
    print(e)
