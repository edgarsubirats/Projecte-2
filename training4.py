#Exercici 3: Escriu un programa on introduirem per teclat tres paraules per separat i ha d'imprimir una frase feta amb totes tres paraules.

def paraules():
    paraula1 = input("Introdueix la primera paraula: ")
    paraula2 = input("Introdueix la segona paraula: ")
    paraula3 = input("Introdueix la tercera paraula: ")
    print(f"La frase és: {paraula1} {paraula2} {paraula3}")

if __name__ == "__main__":
    paraules()