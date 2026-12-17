"""Calcula lo que paga cada alumno por el viaje de fin de curso."""

IVA = 0.10
SEGURO = 6.5
PLAZOS = 3

alumnos = int(input("Alumnos que viajan: "))
precio_autobus = float(input("Precio del autobús (€): ").replace(",", "."))
precio_noche = 48.5
noches = 3

coste_hotel = precio_noche * noches
coste_autobus = precio_autobus / alumnos
total_alumno = (coste_hotel + coste_autobus) * (1 + IVA) + SEGURO
print("Total por alumno:", round(total_alumno, 2), "€")
plazo = round(total_alumno / PLAZOS, 2)
print("Pagará en", PLAZOS, "plazos de ", plazo, " €")

#Línea 15, no deja ejectutar por error de indentación. Hay una sangría donde no se espera una
#Línea 8, al poner precio del bus. La variable precio_autobus no admite comas (",")
#Línea 13, en la variable coste_autobus intenta dividir un float con un string.
#Línea 17, no se puede concatenar un float, solo strings.
#Error de lógica. El IVA no se suma, se multiplica. Además, el seguro se tiene que sumar
#luego de la operacion del IVA