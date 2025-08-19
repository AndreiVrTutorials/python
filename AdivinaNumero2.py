# version del anterior pero con dificultades

import random

# definimos jugar, es una alternativa a un public static void jugar(); de java

def jugar(): 
    print ("Bienvenid@ a AdivinaNumero 2")
    print("Estoy pensando en un numero del 1 al 100")

    print ("\nElija nivel de dificultad:")
    print("1. Facil (10 intentos)")
    print("2. Medio (7 intentos)")
    print("3. Dificil (5 intentos)")

    opcion = input("Opcion (1, 2, 3): ")
    opcion = int(opcion)

    if opcion == 1:
        intentos_restantes = 10
    elif opcion == 2:
        intentos_restantes = 7
    elif opcion == 3:
        intentos_restantes = 5
    else:
        print("Por introducir un valor erroneo, comienza en nivel Medio")
        intentos_restantes = 7

    numero_secreto = random.randint(1, 100)
    adivinado = False

    while intentos_restantes > 0 and not adivinado:
        intento = input("Su intento: ")

        if not intento.isdigit():
            print("Por favor, introduce un numero valido")
            continue
        intento = int(intento)

        print (f"Intentos restantes {intentos_restantes}")
        intentos_restantes -=1

        if intento < numero_secreto:
            print("El numero es mayor")
        elif intento > numero_secreto:
            print("El numero es menor")
        elif intento == numero_secreto:
            print(f"ENORABUENA!!!, El numero {intento} es el correcto")
            print(f"\nNumero de intentos = {10 - intentos_restantes if opcion == 1 else 7 - intentos_restantes if opcion == 2 else 5 - intentos_restantes}")
            adivinado = True

    if not adivinado:
        print("Numero no adivinado. Sin intentos")
        print(f"\nEl numero a adivinar era: {numero_secreto}") 

# Bucle para repetir el juego siempre que el usuario lo desee
while True:
    jugar()
    partida = input("\nDesea otra partida? (s/n)")
    if partida.lower() != 's':
        print("Gracias por jugar!!!!")
