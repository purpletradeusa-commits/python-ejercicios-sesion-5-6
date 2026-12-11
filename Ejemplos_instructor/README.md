# Curso Python - Ejemplos

Repositorio con los ejemplos y ejercicios desarrollados durante el curso de Python.
Cada carpeta corresponde a una sesión y contiene scripts independientes, comentados, que
ilustran los temas vistos en clase.

- **Sesión 1:** fundamentos del lenguaje (tipos de datos, listas, diccionarios, condicionales y ciclos).
- **Sesión 2:** funciones, docstrings, decoradores, generadores y medición de rendimiento.

---

## Requisitos

- **Python 3.10+** (el código usa anotaciones de tipo modernas como `list[dict[str, str | int | bool]]`, disponibles desde 3.9/3.10).
- **Extensión Jupyter**: Para su correcta ejecución dentro de VS Code, se requiere instalar la extensión `ms-toolsai.jupyter` o usar una alternativa web como [Try Jupyter!](https://jupyter.org/try-jupyter/lab/)
- Dependencias externas:
  - `colorama` — utilizado para dar color a la salida en consola.
  - `ipykernel` — incluido para poder ejecutar los scripts como celdas/notebooks en VS Code.

## Instalación

```bash
# Crear y activar el entorno virtual (Windows PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Instalar dependencias
pip install -r requirements.txt
```
