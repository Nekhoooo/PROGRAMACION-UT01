#precio_final  <-- Válido y adecuado, cumple por completo la convención de Python
#PrecioFinal  <-- Válido pero desaconsejado, no mayúsculas
#1er_premio  <-- No válido, empieza por un dígito
#_contador  <-- Válido y adecuado, cumple por completo la convención de Python
#total$  <-- No válido, contiene un caractér inválido
#importe total  <-- No válido, no se permiten espacios
#for  <-- Válido pero desaconsejado, "for" ya es una función dentro de Python
#For  <-- Válido pero desaconsejado, como la razón anterior, "for" ya es una función aparte de tener una mayúscula
#len  <-- Válido pero desaconsejado, "len" ya es una función dentro de Python
#anio_nacimiento  <-- Válido y adecuado, cumple por completo la convención de Python
#x1  <-- Válido pero desaconsejado, no indica qué contiene
#nombre-alumno  <-- No válido, contiene un caractér inválido
#MAX_ALUMNOS  <-- Válido pero desaconsejado, nada de mayúsculas y confundible con una constante


"""Calcula el precio final de un producto con descuento."""

precio_base = 80
porcentaje_descuento = 15
descuento = precio_base * porcentaje_descuento / 100
sum = precio_base - descuento
precio_final = sum
print("Precio final:", precio_final)