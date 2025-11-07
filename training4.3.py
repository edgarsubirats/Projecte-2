#Exercici 3: Escriu un programa que llegeixi 10 nombres, quan acabi ha d'indicar si "hi havia almenys un nombre negatiu" o "no hi ha cap nombre negatiu".
#Aqui definim les variables que utilitzarem per al codi
n_negatiu = False
nombre = 0
vegades = 0
#En el bucle while en la variable creada com a vegades anirem sumant 1 fins arribar a 10
while vegades < 10:
    vegades += 1 
    nombre = int(input("Introdueix un nombre:"))
#Si el nombre introduit es menor que 0, la variable n_negatiu passarà a ser True
    if nombre < 0:
        n_negatiu = True
if n_negatiu:
    print("Hi havia almenys un nombre negatiu")
else:
    print("No hi ha cap nombre negatiu")
    
