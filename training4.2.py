#Exercici 2: Escriu un programa que llegeixi una seqüència de notes (valors de 0 a 10) i finalitzarà la seqüència amb el valor -1. Quan finalitzi ens ha d'indicar si "Hi ha hagut alguna nota que té un 10" o "No hi ha cap 10".
nombre10 = False
#En el bucle while li estem dient que mentre sigui cert (True) ens demani una nota fins que es compleixi alguna de les condicions.
while True:
    nota= input("Introdueix una nota del 0 al 10: ")
#En la primera condicio li estem dient que si la nota es igual a -1 el programa es parara.
    if int(nota) == -1:
        print("Fi del programa.")
        break
#En la segona condicio li estem dient que si la nota es igual a 10 la variable nombre10 passarà a ser True.
    elif int(nota)==10:
        nombre10 = True
if nombre10:
    print("Hi ha hagut alguna nota que té un 10")
else:
    print("No hi ha cap 10")
