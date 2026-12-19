"""
Requisitos del proyecto: Calculadora en Python
Etapa 1 (Operaciones básicas):
Mostrar un menú de opciones en consola: suma (+), resta (-), multiplicación (*) y división (/).
Pedir dos números (pensá si conviene usar float en vez de int para aceptar decimales como 2.5).
Calcular el resultado de la operación elegida y mostrarlo claro.

Etapa 2 (Casos especiales y errores):
Evitar que el programa explote con ZeroDivisionError si el usuario intenta dividir por 0 (avisar que no se puede dividir por cero).
Manejar con try / except ValueError si el usuario ingresa texto en lugar de números.
Manejar qué pasa si elige una operación que no está en el menú.

Etapa 3 (Bucle y modularización):
Permitir hacer varias operaciones seguidas sin tener que ejecutar el script de nuevo, hasta que elija salir.
Separar la lógica en funciones pequeñas (por ejemplo, funciones para cada operación o una función calcular(a, b, operacion)).
"""

def cargar_numeros():
    a = pedir_numero(mensaje='Ingrese el primer número: ')
    b = pedir_numero(mensaje='Ingrese el segundo número: ')
    return a, b

def pedir_numero(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print('Error: Por favor, ingrese un número válido.')

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        print('Error: No se puede dividir por cero.')
        return None
    return a / b

while True:
    print ('Elegi una operacion que quieras calcular (Selecciona el número que corresponde la operación)')
    print ('1) Suma')
    print ('2) Resta')
    print ('3) Multiplicación')
    print ('4) División')
    print ('5) Salir')

    try:
        operacion = int(input('Ingrese el número de la operación que desea realizar: '))
    except ValueError:
        print('Error: Por favor, ingrese un número válido.')
        continue

    if operacion in (1, 2, 3, 4):
        a, b = cargar_numeros()

    match operacion:
        case 1:
            print(f'El resultado de la suma es: {sumar(a, b)}')
        case 2:
            print(f'El resultado de la resta es: {restar(a, b)}')
        case 3:
            print(f'El resultado de la multiplicación es: {multiplicar(a, b)}')
        case 4:
            resultado = dividir(a, b)
            if resultado is not None:
                print(f'El resultado de la división es: {resultado}')
        case 5:
            print('Saliendo de la calculadora. ¡Hasta luego!')
            break
        case _:
            print('Operación inválida. Por favor, seleccione una opción del 1 al 5.')
    
