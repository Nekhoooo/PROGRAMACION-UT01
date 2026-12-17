"""Calculadora de viaje"""


IVA = 0.10
SEGURO = 6.5 #euros
PRESUPUESTO = 300
PLAZAS = 55

destino = input("Ingrese el destino: ")
alumnos = int(input("Ingrese el numero de alumnos: "))
profesores = int(input("Ingrese el numero de profesores: "))
noches = int(input("Ingrese el numero de noches: "))
hotel = float(input("Ingrese el precio por persona y noche: ").replace(",", "."))
precio_bus = float(input("Ingrese el precio del autobús: ").replace(",", "."))
precio_hotel = (alumnos + profesores) * (noches * hotel)
iva = (precio_hotel * IVA) + (precio_bus * IVA)
seguro = alumnos * SEGURO
precio_total = precio_hotel + iva + seguro + precio_bus
precio_alumnos = precio_total / alumnos

print(f"{' Viaje a ' + destino + ' ':=^46}")
print(f"{'Viajeros':<23}{alumnos + profesores:>23}")
print(f"{'Noches':<23}{noches:>23}")
print(f"{'Hotel':<23}{precio_hotel:>21_.2f} €".replace(".", ",").replace("_", "."))
print(f"{'Autobús':<23}{precio_bus:>21_.2f} €".replace(".", ",").replace("_", "."))
print(f"{'IVA (10 %)':<23}{iva:>21_.2f} €".replace(".", ",").replace("_", "."))
print(f"{'Seguro':<23}{seguro:>21_.2f} €".replace(".", ",").replace("_", "."))
print("-" * 46)
print(f"{'Total':<23}{precio_total:>21_.2f} €".replace(".", ",").replace("_", "."))
print(f"{'Por alumno':<23}{precio_alumnos:>21_.2f} €".replace(".", ",").replace("_", "."))
print(f"{'Peso del bus':<23}{precio_bus / (precio_bus + precio_hotel) * 100:>21_.1f} %".replace(".", ",").replace("_", "."))
print("¿Cabe en un autobús? ", alumnos + profesores < PLAZAS)
print("¿Supera el presupuesto? ", precio_alumnos > PRESUPUESTO)


