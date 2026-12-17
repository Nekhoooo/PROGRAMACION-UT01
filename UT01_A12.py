"""Programas de partida"""
#Parte A
"""Calculadora de préstamos"""

capital = 12000 #euros prestados
interes_anual = 4.5 #tipo nominal anual
anios = 5

#Tasa mensual
i = interes_anual / 100 / 12
#Número total de pagos
n = anios * 12
#Cuota fija mensual a pagar
cuota = capital * i / (1 - (1 + i) ** -n)
#Monto total pagado
total = cuota * n
print(cuota)
print(total - capital)

#Parte B
#ORIGINAL
# Programa
# Variable con la base
base = 7
# Variable con la altura
altura = 4
# Calcula base por altura entre dos
area = base * altura / 2 # Divide entre 2
# Muestra el área
print(area)

#CORREGIDO
"""Fórmula área"""
base = 7
altura = 4
#Fórmula de área de un triángulo
area = base * altura / 2
print(area)