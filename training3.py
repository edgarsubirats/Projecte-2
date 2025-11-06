#Exercici 2: Escriu un programa que donat dos nombres enters que introduirem per teclat ens calculi la suma, la resta, la multiplicació i la divisió.

def operacions():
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
    
if __name__ == "__main__":
    operacions()