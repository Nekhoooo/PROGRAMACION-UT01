"""Datos de un estudiante"""

nombre = input("Introduce tu nombre: ")
edad = int(input("Introduce tu edad: "))
nota_1_raw = input("Introduce la primera nota: ")
nota_2_raw = input("Introduce la segunda nota: ")
nota_3_raw = input("Introduzca la tercera nota: ")
#Variables nuevas para que lea la coma decimal
nota_1 = float(nota_1_raw.replace(",", "."))
nota_2 = float(nota_2_raw.replace(",", "."))
nota_3 = float(nota_3_raw.replace(",", "."))
nota_media = round((nota_1 + nota_2 + nota_3) / 3, 2) #Nota media redondeada a 2 decimales

print("Hola,", nombre, end= ". ")
print("El año que viene tendrás", edad + 1, "años.") #Suma un año para que se muestre la edad del año que viene
print("Tu nota media es:", nota_media)