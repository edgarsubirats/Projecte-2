#Exercici 2: Escriu un programa que llegeixi tres nombres diferents i ens digui quin és el major
num1 = input("Introdueix el primer nombre: ")
num2 = input("Introdueix el segon nombre: ")
num3 = input("Introdueix el tercer nombre: ")
if int(num1) > int(num2) and int(num1) > int(num3):
    print("El nombre major és:", num1)
elif int(num2) > int(num1) and int (num2) > int(num3):
    print("El nombre major és:", num2)
else: 
    print("El nombre major és:", num3)