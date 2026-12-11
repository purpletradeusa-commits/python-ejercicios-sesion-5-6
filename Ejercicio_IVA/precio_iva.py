def calcular_precio_final(precio: float, iva: float) -> float:
    return precio * (1 + iva)

precio = 100
iva = 0.16

total = calcular_precio_final(precio, iva)

print("Tipo del precio:", type(precio))
print("Tipo del IVA:", type(iva))
print(f"Precio final con IVA: ${total:.2f}")