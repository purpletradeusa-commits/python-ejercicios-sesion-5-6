from datetime import datetime

def decorador_logs(funcion):
    def envoltura(*args, **kwargs):
        fecha = datetime.now().strftime("%d/%m/%Y %H:%M")
        print(f"[{fecha}] antes de ejecutar la función")

        resultado = funcion(*args, **kwargs)

        fecha = datetime.now().strftime("%d/%m/%Y %H:%M")
        print(f"[{fecha}] después de ejecutar la función")

        return resultado

    return envoltura


@decorador_logs
def saludar():
    print("Hola, JGuadalupe")


saludar()