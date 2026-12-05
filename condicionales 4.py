edad = int(input("Edad: "))

if edad >= 0 and edad <= 12:
    print("Clasificación: Niño")
elif edad >= 13 and edad <= 17:
    print("Clasificación: Adolescente")
elif edad >= 18 and edad <= 59:
    print("Clasificación: Adulto")
else:
    print("Clasificación: Adulto mayor")