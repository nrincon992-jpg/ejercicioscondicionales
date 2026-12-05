cantidadNotas = int(input("Cantidad de notas: "))

sumaNotas = 0
for i in range(cantidadNotas):
    nota = float(input())
    sumaNotas = sumaNotas + nota

promedio = sumaNotas / cantidadNotas
print("El promedio de las notas es:", promedio)