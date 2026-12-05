cantidadTerminos = int(input("Cantidad de términos: "))

primero = 0
segundo = 1

for i in range(cantidadTerminos):
    print(primero, end=" ")
    siguiente = primero + segundo
    primero = segundo
    segundo = siguiente