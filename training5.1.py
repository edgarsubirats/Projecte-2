# Exercici 1
def exercici1():
    exercici1= print("Hola món")

# Exercici 2
def exercici2():
    execici2 = float(input("Introdueix la mida del costat del quadrat: "))
    if exercici2 < 0:
        print("El costat no pot ser menor o igual a cero.")
        return
    area = exercici2 * exercici2
    print("L'àrea del quadrat és: {area}")

# Exercici 3
def exercici3():
    numero1 = float(input("Introduieix el primer nombre:"))
    numero2 = float(input("Introduieix el segon nombre:"))

    suma = numero1 + numero2
    resta = numero1 - numero2
    multiplicacio = numero1 * numero2
    if numero2 != 0:
        divisio = numero1 / numero2
    print(f"La suma és: {suma}")
    print(f"La resta és: {resta}")
    print(f"La multiplicació és: {multiplicacio}")
    print(f"La divisió és: {divisio}")

# Exercici 4
def exercici4():
    paraula1 = input("Introdueix la primera paraula: ")
    paraula2 = input("Introdueix la segona paraula: ")
    paraula3 = input("Introdueix la tercera paraula: ")
    print(f"La frase és: {paraula1} {paraula2} {paraula3}")

#Exercici 5
def exercici5():
    numero1 = float(input("Introdueix el primer nombre:"))
    numero2 = float(input("Introdueix el segon nombre:"))
    enter1 = int(numero1)
    enter2 = int(numero2)
    print(f"El primer nombre com a enter és: {enter1}")
    print(f"El segon nombre com a enter és: {enter2}")

#Exercici 6
def exercici6():
    edat = (input("Introdueix la teva edat: "))
    if int(edat) >= 18:
        print("Ets major d'edat")
    else:
        print("Ets menor d'edat")

#Exercici 7
def exercici7():
    num1 = input("Introdueix el primer nombre: ")
    num2 = input("Introdueix el segon nombre: ")
    num3 = input("Introdueix el tercer nombre: ")
    if int(num1) > int(num2) and int(num1) > int(num3):
        print("El nombre major és:", num1)
    elif int(num2) > int(num1) and int (num2) > int(num3):
        print("El nombre major és:", num2)
    else: 
        print("El nombre major és:", num3)

#Exercici 8
def exercici8():
    num = input("Introdueix un nombre: ")
    if int(num)>=0:
        print("El nombre és positiu")
    else:
        print("El nombre és negatiu")

#Exercici 9
def exercici9():
    numero = 0
    while numero < 201:
        print(numero)
        numero += 2

#Exercici 10
def exercici10():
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

#Exercici 11
def exercici11():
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

while True:
    print("\n--- Menú d'Exercicis ---")
    print("1. Saludar a l'usuari")
    print("2. Calcular l'àrea d'un quadrat")
    print("3. Operacions bàsiques entre dos nombres")
    print("4. Concatenar tres paraules")
    print("5. Convertir nombres a enters")
    print("6. Comprovar si és major d'edat")
    print("7. Trobar el nombre més gran entre tres nombres")
    print("8. Comprovar si un nombre és positiu o negatiu")
    print("9. Imprimir nombres parells fins a 200")
    print("10. Seqüencia de notes amb 10")
    print("11. Comprovar nombres negatius en una llista de 10 nombres")
    print("12. S per sortir")
    
    exercici = input("Introdueix el número de l'exercici que vols executar (1-11) o 'sortir' per acabar: ")
    match exercici:
        case '1':
            exercici1()
        case '2':
            exercici2()
        case '3':
            exercici3()
        case '4':
            exercici4()
        case '5':
            exercici5()
        case '6':
            exercici6()
        case '7':
            exercici7()
        case '8':
            exercici8()
        case '9':
            exercici9()
        case '10':
            exercici10()
        case '11':
            exercici11()
        case 's':
            print("Fins aviat!")
            break
        case _:
            print("Número d'exercici no vàlid. Si us plau, intenta-ho de nou.")