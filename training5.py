#Exercici 4: (casting) Escriu un programa que donat dos nombres en coma flotan ens retorni un enter.
def convertir_a_enter():
    numero1 = float(input("Introdueix el primer nombre:"))
    numero2 = float(input("Introdueix el segon nombre:"))
    enter1 = int(numero1)
    enter2 = int(numero2)
    print(f"El primer nombre com a enter és: {enter1}")
    print(f"El segon nombre com a enter és: {enter2}")
if __name__ == "__main__":
    convertir_a_enter()