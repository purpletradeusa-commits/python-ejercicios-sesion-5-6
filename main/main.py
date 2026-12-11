# PRACTICA DE PYTHON - AXITY
# Alumno: J. Guadalupe Gonzalez Hernandez
# Guarda esta carpeta main dentro de PythonCurso_JGuadalupeGonzalez.
# Desde la terminal de la carpeta principal: python .\main\main.py

from datetime import datetime


# 1. DECORADOR: agrega mensajes antes y despues de una funcion.
def decorador_logs(funcion):
    def envoltura(*args, **kwargs):
        fecha = datetime.now().strftime("%d/%m/%Y %H:%M")
        print(f"[{fecha}] antes de ejecutar la función")

        resultado = funcion(*args, **kwargs)

        fecha = datetime.now().strftime("%d/%m/%Y %H:%M")
        print(f"[{fecha}] después de ejecutar la función")
        return resultado

    return envoltura


# 2. FUNCION CON TYPE HINTS: recibe precio e IVA y devuelve el total.
def calcular_precio_final(precio: float, iva: float) -> float:
    return precio * (1 + iva)


# 3. FUNCION PRINCIPAL: reune los ejercicios que ya practicaste.
@decorador_logs
def main():
    # DATOS PERSONALES: los textos van entre comillas.
    nombre = "J. Guadalupe González Hernández"
    curso = "Python - Axity"

    print("Hola, soy", nombre)
    print("Curso:", curso)
    print("Tipo del nombre:", type(nombre))
    print()

    # LISTA DE PRODUCTOS: precios enteros y disponibilidad booleana.
    # PRACTICA: cambia False por True en el Lapiz y ejecuta otra vez.
    productos = [
        {"nombre": "Cuaderno", "precio": 30, "disponible": True},
        {"nombre": "Lápiz", "precio": 10, "disponible": False},
        {"nombre": "Mochila", "precio": 250, "disponible": True}
    ]

    print("Productos disponibles:")
    for producto in productos:
        if producto["disponible"]:
            print(producto["nombre"], "-", producto["precio"], "pesos")

    # OPERACION: el primer producto esta en la posicion cero.
    # PRACTICA: cambia el precio del Cuaderno de 30 a 40.
    costo_dos_unidades = productos[0]["precio"] * 2
    print("Costo de dos unidades del primer producto:", costo_dos_unidades, "pesos")
    print()    

    # TIPOS E IVA: 100 es int; 0.16 es float.
    # La tasa de 16 % es el dato elegido para este ejercicio.
    # PRACTICA: cambia precio a 200 y comprueba que el total sea 232.00.
    precio = 100
    iva = 0.16
    total = calcular_precio_final(precio, iva)

    print("Tipo del precio:", type(precio))
    print("Tipo del IVA:", type(iva))
    print(f"Precio final con IVA: ${total:.2f}")
    print()


# 4. LLAMADA: ejecuta la funcion principal y sus mensajes del decorador.
main()
