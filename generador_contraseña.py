'''
Etapa 1: Armar la bolsa de caracteres
1) Armar la bolsa de caracteres: Importá el módulo string y juntá en una sola variable de texto las letras minúsculas, mayúsculas, números y símbolos (string.ascii_lowercase + string.ascii_uppercase + ...).
2) Pedir la longitud: Reutilizá tu función pedir_numero (adaptada a int) para pedir cuántos caracteres quiere el usuario.
3) Construir la contraseña: Usando un bucle que se repita tantas veces como la longitud elegida, andá eligiendo un carácter al azar por vuelta (random.choice o secrets.choice) y acumulándolo hasta formar la contraseña final.
Etapa 2: Personalización y validación
1) Función auxiliar para preguntas s/n:
    Creá una función reutilizable (por ejemplo preguntar_si_no(mensaje)) que valide que el usuario responda únicamente 's' o 'n' (ignorando mayúsculas y espacios con .strip().lower()) y devuelva True o False.
2) Armado dinámico de la bolsa_caracteres:
    Empezá con bolsa_caracteres = "" (vacía) y andá sumándole (+=) cada bloque de string (ascii_lowercase, ascii_uppercase, digits, punctuation) solo si la respuesta del usuario para ese tipo fue True.
3) Validar que no quede la bolsa vacía:
    Si el usuario responde 'n' a las cuatro preguntas, bolsa_caracteres queda vacía y secrets.choice("") va a explotar con un IndexError. Controlá que bolsa_caracteres no esté vacía (y si lo está, avisale que debe elegir al menos una opción y volvé a preguntar).
4) Modularizar:
    Llevá la lógica de generación a una función generar_contraseña(longitud, bolsa) y manejá el flujo desde main() con la opción de generar otra contraseña antes de salir.
'''

import string, secrets

def pedir_numero(mensaje):
    while True:
        try:
            long_contraseña = int(input(mensaje))
            if 6 <= long_contraseña <= 64:
                return long_contraseña
            else:
                print('Error: Por favor, ingrese un número entre 6 y 64.')
        except ValueError:
            print('Error: Por favor, ingrese un número válido.')

def preguntar_si_no (mensaje):
    while True:
        respuesta = input(f'{mensaje} (s/n): ').strip().lower()
        if respuesta == 's':
            return True
        elif respuesta == 'n':
            return False
        else:
            print('Error: Por favor, responda con "s" o "n".')

def generar_contraseña (grupos, longitud):
    caracteres = []
    for grupo in grupos:
        caracteres.append(secrets.choice(grupo))

    faltantes = longitud - len(caracteres)
    bolsa = ''.join(grupos)
    for _ in range(faltantes):
        caracteres.append(secrets.choice(bolsa))
    secrets.SystemRandom().shuffle(caracteres)
    return ''.join(caracteres)
    

def main ():
    while True:
        grupos = []
        

        if preguntar_si_no('¿Queres incluir minusculas?'):
            grupos.append(string.ascii_lowercase)
        
        if preguntar_si_no('¿Queres incluir mayusculas?'):
            grupos.append(string.ascii_uppercase)
        
        if preguntar_si_no('¿Queres incluir números?'):
            grupos.append(string.digits)
        
        if preguntar_si_no('¿Queres incluir simbolos?'):
            grupos.append(string.punctuation)

        
        if grupos:
            longitud = pedir_numero('Ingrese la longitud de la contraseña: ')
            print(f'Contraseña generada: {generar_contraseña(grupos, longitud)}') 
            if preguntar_si_no('¿Generar otra contraseña?'):
                continue
            else:
                print('Saliendo del programa...')
                break
        else:
            print('Elija una de las opciones al menos')
            continue    

main()