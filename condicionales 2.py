numero1 = int(input("Número 1: "))
numero2 = int(input("Número 2: "))
numero3 = int(input("Número 3: "))

if numero1 >= numero2 and numero1 >= numero3:
    print("El número mayor es:", numero1)
elif numero2 >= numero1 and numero2 >= numero3:
    print("El número mayor es:", numero2)
else:
    print("El número mayor es:", numero3)