numero = int(input("Número: "))

sumaImpares = 0
for i in range(1, numero + 1):
    if i % 2 != 0:
        sumaImpares = sumaImpares + i

print("La suma de los números impares es:", sumaImpares)