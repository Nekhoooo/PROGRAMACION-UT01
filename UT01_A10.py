"""Revisión de orden de operadores y comprobración de año bisiesto"""
"""
a) 5 + 3 * 2 ** 2 ||-> 5 + 3 * 4 -> 5 + 12 -> 17
b) (5 + 3) * 2 ** 2 ||-> 8 * 2 ** 2 -> 8 * 4 -> 32
c) 17 // 5 * 5 + 17 % 5 ||-> 3 * 5 + 2 -> 15 + 2 -> 17
d) -9 // 4 y -9 % 4 ||-> -2 y -1
e) not 3 > 2 or 1 == 1.0 ||-> False
f) 4 > 2 > 1 ||-> True
g) "casa" < "Casa" ||-> False
h) 3 > 2 and "a" in "hola" or 1 / 0 > 0 ||-> True (por cortocircuito)
i) 2 ** -1 ||-> 0.5
"""
print("a)", 5 + 3 * 2 ** 2)
print("b)", (5 + 3) * 2 ** 2)
print("c)", 17 // 5 * 5 + 17 % 5)
print("d)", -9 // 4, -9 % 4)
print("e)", not 3 > 2 or 1 == 1.0)
print("f)", 4 > 2 > 1)
print("g)", "casa" < "Casa")
print("h)", 3 > 2 and "a" in "hola" or 1 / 0 > 0)
print("i)", 2 ** -1)


anio = 2000
es_bisiesto = anio % 4 == 0 and anio % 100 != 0 or anio % 400 == 0
#
print("¿El año", anio, "es bisiesto?", es_bisiesto)