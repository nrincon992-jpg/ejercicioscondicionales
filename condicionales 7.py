numero1 = float(input("Número 1: "))
numero2 = float(input("Número 2: "))
print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")
operacion = int(input("Operación: "))

if operacion == 1:
    print("Resultado:", numero1 + numero2)
elif operacion == 2:
    print("Resultado:", numero1 - numero2)
elif operacion == 3:
    print("Resultado:", numero1 * numero2)
elif operacion == 4:
    if numero2 != 0:
        print("Resultado:", numero1 / numero2)
    else:
        print("No se puede dividir entre cero.")
else:
    print("Opción no válida.")