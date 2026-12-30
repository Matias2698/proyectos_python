'''
Requisitos del proyecto: Conversor de Unidades
Etapa 1 (Menú principal y submenús):
Mostrar un menú principal con 4 opciones: 1) Longitud, 2) Masa / Peso, 3) Temperatura y 4) Salir.
Al elegir una categoría, entrar a su propio submenú con al menos dos conversiones (ida y vuelta) y una opción para volver al menú principal:
Longitud: Kilómetros a Millas (km * 0.621371) y Millas a Kilómetros (millas / 0.621371).
Masa: Kilogramos a Libras (kg * 2.20462) y Libras a Kilogramos (libras / 2.20462).
Temperatura: Celsius a Fahrenheit ((c * 9/5) + 32) y Fahrenheit a Celsius ((f - 32) * 5/9).

Etapa 2 (Validación y navegación fluida):
Reutilizá tu función pedir_numero(mensaje) con try / except ValueError para pedir el valor a convertir.
Validá tanto las opciones del menú principal como las de cada submenú (que no rompa si ingresan letras o un número fuera de rango).
Si el usuario elige "Volver al menú principal" dentro de un submenú, debe regresar al menú de categorías sin cerrar el programa completo.

Etapa 3 (Bonus de diseño limpio - Opcional):
En lugar de tener un bloque gigantesco adentro de main(), creá una función por cada categoría (menu_longitud(), menu_masa(), menu_temperatura()). Así el bucle principal solo se encarga de redirigir.
(Opcional extra) Si te animás, podés guardar los factores de conversión lineal (como km/millas o kg/libras) en un diccionario en vez de escribir funciones separadas para cada multiplicación.
'''

def pedir_numero(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print('Error: Por favor, ingrese un número válido.')

def menu_longitud():
    factores_conversion = {
        1: 0.621371,
        2: 1 / 0.621371
    }

    while True:
        print('Conversión de Longitud:')
        print('1) Kilómetros a Millas')
        print('2) Millas a Kilómetros')
        print('3) Volver al menú principal')

        try:
            opcion = int(input('Ingrese el número de la conversión que desea realizar: '))
        except ValueError:
            print('Error: Por favor, ingrese un número válido.')
            continue

        if opcion in factores_conversion:
            cantidad = pedir_numero('Ingrese la cantidad a convertir: ')
            resultado = cantidad * factores_conversion[opcion]
            if opcion == 1:
                print(f'{cantidad} kilómetros son {resultado:.2f} millas.')
            else:
                print(f'{cantidad} millas son {resultado:.2f} kilómetros.')
        elif opcion == 3:
            break
        else:
            print('Error: Opción no válida. Por favor, seleccione una opción del menú.')

def menu_masa():
    factores_conversion = {
        1: 2.20462,
        2: 1 / 2.20462
    }
    
    while True:
        print('Conversión de Masa / Peso:')
        print('1) Kilogramos a Libras')
        print('2) Libras a Kilogramos')
        print('3) Volver al menú principal')

        try:
            opcion = int(input('Ingrese el número de la conversión que desea realizar: '))
        except ValueError:
            print('Error: Por favor, ingrese un número válido.')
            continue

        if opcion in factores_conversion:
            cantidad = pedir_numero('Ingrese la cantidad a convertir: ')
            resultado = cantidad * factores_conversion[opcion]
            if opcion == 1:
                print(f'{cantidad} kilogramos son {resultado:.2f} libras.')
            else:
                print(f'{cantidad} libras son {resultado:.2f} kilogramos.')
        elif opcion == 3:
            break
        else:   
            print('Error: Opción no válida. Por favor, seleccione una opción del menú.')
            

def menu_temperatura():
    factors_conversion = {
        1: lambda c: (c * 9/5) + 32,
        2: lambda f: (f - 32) * 5/9
    }

    while True:
        print('Conversión de Temperatura:')
        print('1) Celsius a Fahrenheit')
        print('2) Fahrenheit a Celsius')
        print('3) Volver al menú principal')

        try:
            opcion = int(input('Ingrese el número de la conversión que desea realizar: '))
        except ValueError:
            print('Error: Por favor, ingrese un número válido.')
            continue

        if opcion in factors_conversion:
            c = pedir_numero('Ingrese la temperatura en Celsius: ')
            f = factors_conversion[opcion](c)
            if opcion == 1:
                print(f'{c} grados Celsius son {f:.2f} grados Fahrenheit.')
            elif opcion == 2:
                print(f'{f:.2f} grados Fahrenheit son {c:.2f} grados Celsius.')
        elif opcion == 3:
                break
        else:
            print('Error: Opción no válida. Por favor, seleccione una opción del menú.')

def main ():
    while True:
        print('Seleccione una categoría de conversión:')
        print('1) Longitud')
        print('2) Masa / Peso')
        print('3) Temperatura')
        print('4) Salir')

        try:
            opcion = int(input('Ingrese el número de la categoría que desea: '))
        except ValueError:
            print('Error: Por favor, ingrese un número válido.')
            continue

        if opcion == 1:
            menu_longitud()
        elif opcion == 2:
            menu_masa()
        elif opcion == 3:
            menu_temperatura()
        elif opcion == 4:
            print('Saliendo del programa...')
            break
        else:
            print('Error: Opción no válida. Por favor, seleccione una opción del menú.')

main()