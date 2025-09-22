agenda = [
    {"nombre":"Ana","telefono":"111"},
    {"nombre":"Luis","telefono":"222"},
    {"nombre":"Marta","telefono":"333"}
]

def buscar_nombre(nombre):
    for r in agenda:
        if r["nombre"]==nombre:
            return r["telefono"]
    return None

def buscar_telefono(tel):
    for r in agenda:
        if r["telefono"]==tel:
            return r["nombre"]
    return None

print("Teléfono de Ana:", buscar_nombre("Ana"))
print("Nombre del 222:", buscar_telefono("222"))
