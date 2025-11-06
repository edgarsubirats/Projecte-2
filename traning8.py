#Exercici 3: Escriu un programa que llegeixi per teclat un nombre i ens digui si és positiu o negatiu (considerem el zero com a positiu).
num = input("Introdueix un nombre: ")
if int(num)>=0:
    print("El nombre és positiu")
else:
    print("El nombre és negatiu")