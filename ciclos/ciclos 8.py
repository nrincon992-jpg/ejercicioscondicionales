palabra = input("Palabra: ")

contadorVocales = 0
for letra in palabra:
    if letra in "aeiouAEIOUáéíóúÁÉÍÓÚ":
        contadorVocales = contadorVocales + 1

print("La palabra contiene", contadorVocales, "vocales.")