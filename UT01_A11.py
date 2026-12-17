"""Conversiones de tipo y temperatura en Fahrenheit"""

"""
a) int("15") + 5
b) int(7.8)
c) int(-7.8) 
d) float("2.50")
e) str(3) * 3
f) round(4.5)
g) round(5.5)
h) round(3.14159, 3)
i) True + True + 0.5
j) bool("0")
k) int("7.0")
l) float("1,5")
"""

print("a)", int("15") + 5)        #a) 20
print("b)", int(7.8))         #b) 7
print("c)", int(-7.8))        #c) -7
print("d)", float("2.50"))        #d) 2.5
print("e)", str(3) * 3)       #e) 3 3 3
print("f)", round(4.5))       #f) 4
print("g)", round(5.5))       #g) 6
print("h)", round(3.14159, 3))        #h) 3.142 (porque es par, no porque redondea al mayor
print("i)", True + True + 0.5)        #i) 2.5
print("j)", bool("0"))        #j) ValueError -> True al tener algo entre comillas
#print(int("7.0"))   #k) 7 -> ValueError ya que no se puede pasar por int antes que float
#print(float("1,5"))        #l) ValueError

#Hay que poner un input que se transforme en float para que se puedan poner decimales
temperatura = float(input("Temperatura en °C: "))
#float(temperatura.replace("\'", ".")) <-- No funciona, hay que poner una nueva variable
#Fórmula de conversor de Celsius a Fahrenheit
FAHRENHEIT = temperatura * 9 / 5 + 32
print(temperatura, "ºC son ",FAHRENHEIT, "ºF")
