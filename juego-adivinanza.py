

import random
from tkinter import W

numero_secreto = random.randint(0,100)
cant_intentos = 0
adivinado = False

print("Bienvenido al juego de adivinar el número rey")

while not adivinado and cant_intentos < 6:
    entrada = input("introduce un numero del 0 al 99: ")
    numero = int(entrada)
    if numero == numero_secreto:
        print("Felicidades! Adivinaste el número!")
        adivinado = True
    elif numero < numero_secreto:
        print("Un poco más...")
        cant_intentos +=1 
    else:
        print("un poco menos..., mas cerca de", numero_secreto) #ACÁ HAGO TRAMPA PARA ADIVINAR MÁS RÁPIDO 
        cant_intentos +=1
if not cant_intentos < 6:
    print("Se terminaron los intentos locu")
 



       
