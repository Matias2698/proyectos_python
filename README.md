# Proyectos en Python

Repositorio donde documento mi progreso aprendiendo Python a través de proyectos prácticos de línea de comandos (CLI), enfocados en lógica, modularización y buenas prácticas.

## Proyectos

| # | Proyecto | Descripción | Conceptos aplicados |
| :--- | :--- | :--- | :--- |
| 01 | [Juego de Adivinanza](./01-juego-adivinanza) | Juego interactivo para adivinar un número secreto por consola. | Bucles, condicionales, entrada/salida y validación básica. |
| 02 | [Calculadora](./02-calculadora) | Calculadora aritmética modular por menú. | Funciones, manejo de errores (`try/except`) y flujo de menú. |
| 03 | [Conversor de Unidades](./03-conversor-unidades) | Conversor con múltiples categorías y submenús. | Diccionarios, funciones `lambda`, submenús y modularización. |
| 04 | [Generador de Contraseñas](./04-generador-passwords) | Generador seguro que garantiza caracteres de cada categoría elegida. | Módulos `string` y `secrets`, manipulación de listas, `.join()` y `shuffle`. |

## Cómo ejecutar los proyectos

Solo necesitás tener instalado **Python 3**.

1. Cloná el repositorio o entrá a la carpeta local:
   ```bash
   git clone <git@github.com:Matias2698/proyectos_python.git>
   cd proyectos-python
   ```

2. Ejecutá el proyecto que quieras probar:
    ``` bash
    python3 04-generador-passwords/generador_passwords.py
    ```

## Estructura del repositorio
```Directory tree
python-proyectos/
├── 01-juego-adivinanza/
│   └── adivinanza.py
├── 02-calculadora/
│   └── calculadora.py
├── 03-conversor-unidades/
│   └── conversor.py
├── 04-generador-passwords/
│   └── generador_passwords.py
├── .gitignore
└── README.md
```