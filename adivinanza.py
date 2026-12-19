"""
Requisitos del proyecto
Etapa 1 (Núcleo del juego):
La computadora elige un número secreto al azar entre 1 y 100.
Le pide al usuario que ingrese un número por consola.
Si el número es menor al secreto, le dice "Más alto"; si es mayor, "Más bajo".
Se repite hasta que adivine, y al final muestra cuántos intentos le llevó.

Etapa 2 (A prueba de errores):
Si el usuario escribe algo que no es un número entero (por ejemplo, "abc"), el programa no debe romperse con un error rojo: debe avisar y volver a pedir el número (sin contar ese error como intento válido o avisando claramente).
Si escribe un número fuera del rango (por ejemplo, 150 o -5), avisarle que debe estar entre 1 y 100.

Etapa 3 (Toque extra opcional):
Permitir elegir dificultad al inicio (por ejemplo: Fácil con 10 intentos, Difícil con 5 intentos) o preguntar al terminar si quiere jugar otra partida.
"""

import random

def adivinar_numero(max_intentos, intentos):
    while intentos <= max_intentos:
        try:
            numeroElejido = int(input("Elegi un número entro 1 y 100: "))
            if numeroElejido < 1 or numeroElejido > 100:
                print("El número debe estar entre 1 y 100. Intenta de nuevo.")
                continue
        except ValueError:
            print("Eso no es un número válido. Intenta de nuevo.")
            continue
        if numeroElejido < numeroAzar:
            print("Más alto")
        elif numeroElejido > numeroAzar:
            print("Más bajo")
        else:
            print (f"Adivinaste en {intentos} intentos")
            break

        intentos += 1
        if intentos > max_intentos:
                print(f"Te quedaste sin intentos. El número secreto era {numeroAzar}.")
                 

def elegir_dificultad():
    while True:
        try:
            dificultad = int(input("Elige la dificultad (1- Fácil con 10 intentos, 2- Difícil con 5 intentos): "))
            if dificultad == 1:
                max_intentos = 10
                break
            elif dificultad == 2:
                max_intentos = 2
                break
            else:
                print("Por favor, elige 1 o 2.")
        except ValueError:
            print("Eso no es un número válido. Intenta de nuevo.")
    return max_intentos

def jugar_otra_vez():
    while True:
        try:
            respuesta = input("¿Quieres jugar otra vez? (s/n): ").lower()
            if respuesta == 's':
                elegir_dificultad()
                adivinar_numero(max_intentos, intentos)
            elif respuesta == 'n':
                print("Gracias por jugar. ¡Hasta luego!")
                break
            else:
                print("Por favor, responde con 's' o 'n'.")
        except ValueError:
            print("Eso no es una respuesta válida. Intenta de nuevo.")

print("Bienvenido al juego de adivinanza!")
print("-" * 40)

max_intentos = elegir_dificultad()

numeroAzar = random.randint(1, 100)

intentos = 1

adivinar_numero(max_intentos, intentos)
jugar_otra_vez()
