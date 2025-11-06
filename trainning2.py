#Exercici 1: Escriu un programa que calculi l'àrea d'un quadrat on la mida del lateral s'ha d'introduir per teclat.

def costat():
    costat = float(input("Introdueix la mida del costat del quadrat: "))
    if costat < 0:
        print("El costat no pot ser menor o igual a cero.")
        return
    area = costat * costat
    print("L'àrea del quadrat és: {area}")



