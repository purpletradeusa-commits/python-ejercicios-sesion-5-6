import tracemalloc
from colorama import Fore, Style
from time import perf_counter
from statistics import median

def medir_memoria(func):
  tracemalloc.start()

  try:
    func()
    _, pico = tracemalloc.get_traced_memory()
    return pico / 1024
  finally:
    tracemalloc.stop()
    
def medir_tiempo(func, repeticiones=20):
  tiempos = []

  for _ in range(repeticiones):
    inicio = perf_counter()
    func()
    fin = perf_counter()

    tiempos.append(fin - inicio)

  return median(tiempos)


# SIN GENERADOR
def sin_generador():
  with open("logs.log", "r", encoding="utf-8") as archivo:
    registros = archivo.readlines()

    total = 0

    for registro in registros:
      total += len(registro.strip())

    return total


# CON GENERADOR
def con_generador():
  with open("logs.log", "r", encoding="utf-8") as archivo:
    for linea in archivo:
      yield linea.strip()


# Consumimos el generador para procesar todos los registros
def procesar_con_generador():
  total = 0

  for registro in con_generador():
    total += len(registro)

  return total


# RESULTADOS

print(Fore.CYAN + "===== SIN GENERADOR =====")
print(f"Memoria utilizada: {medir_memoria(sin_generador):.2f}  KB")
print(f"Tiempo de ejecución: {medir_tiempo(sin_generador):.6f} segundos")

print(Fore.BLUE + "\n===== CON GENERADOR =====")
print(f"Memoria utilizada: {medir_memoria(procesar_con_generador):.2f} KB")
print(f"Tiempo de ejecución: {medir_tiempo(procesar_con_generador):.6f} segundos" + Style.RESET_ALL)