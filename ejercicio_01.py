productos = [
    {"nombre": "Cuaderno", "precio": 30, "disponible": True},
    {"nombre": "Lápiz", "precio": 10, "disponible": False},
    {"nombre": "Mochila", "precio": 250, "disponible": True}
]

print("Productos disponibles:")

for producto in productos:
    if producto["disponible"]:
        print(producto["nombre"], "-", producto["precio"], "pesos")

        productos = [
    {"nombre": "Cuaderno", "precio": 30, "disponible": True},
    {"nombre": "Lápiz", "precio": 10, "disponible": False},
    {"nombre": "Mochila", "precio": 250, "disponible": True}
]

        print("Productos disponibles:")

for producto in productos:
    if producto["disponible"]:
        print(producto["nombre"], "-", producto["precio"], "pesos")

        costo_dos_unidades = productos[0]["precio"] * 2

print("Costo de dos unidades del primer producto:", costo_dos_unidades, "pesos")