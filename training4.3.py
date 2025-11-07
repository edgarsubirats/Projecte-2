#Exercici 3: Escriu un programa que llegeixi 10 nombres, quan acabi ha d'indicar si "hi havia almenys un nombre negatiu" o "no hi ha cap nombre negatiu".
n_negatiu = False
while True:
    nombre = input("Introdueix un nombre:")
    if int(nombre) < 0:
        n_negatiu = True
    if int(nombre) == 10:
        break
if n_negatiu:
    print("Hi havia almenys un nombre negatiu")
else:
    print("No hi ha cap nombre negatiu")
    
