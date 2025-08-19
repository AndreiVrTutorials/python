import random

# pc elige un numero

numero_secreto = random.randint(1, 100)

print("Estoy pensando en un numero del 1 al 100... ")
print("Adivinalo!!")

# contador de intentos
cont = 0

# variable adivinado
adivinado = False

# bucle para adivinar

while not adivinado:
    intento = input("Tu intento: ")
    intento = int(intento)
    cont +=1

    if intento < numero_secreto:
        print("Numero muy bajo")
    elif intento > numero_secreto:
        print("Numero muy alto")
    else:
        print(f"Correcto! Adivinaste en {cont} intentos")
        adivinado = True