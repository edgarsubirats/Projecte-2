#Exercici 1: Escriu un programa que demani l'edat per teclat i ens mostri un missatge que digui "Ets major d'edat" si el valor és igual o major a 18, o bé, "Ets menor d'edat" sí el valor és inferior a 18.
edat = (input("Introdueix la teva edat: "))
if int(edat) >= 18:
    print("Ets major d'edat")
else:
    print("Ets menor d'edat")  
