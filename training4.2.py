#Exercici 2: Escriu un programa que llegeixi una seqüència de notes (valors de 0 a 10) i finalitzarà la seqüència amb el valor -1. Quan finalitzi ens ha d'indicar si "Hi ha hagut alguna nota que té un 10" o "No hi ha cap 10".
nombre10 = False
while True:
    nota= input("Introdueix una nota del 0 al 10: ")
    if int(nota) == -1:
        print("Fi del programa.")
        break
    elif int(nota)==10:
        nombre10 = True
if nombre10:
    print("Hi ha hagut alguna nota que té un 10")
else:
    print("No hi ha cap 10")
