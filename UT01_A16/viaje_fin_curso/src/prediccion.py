"""Viaje de fin de curso a Granada."""

PLAZAS_AUTOBUS = 55
PRECIO_AUTOBUS = 1320

alumnos, profesores = 47, 4
viajeros = alumnos + profesores
alumnos, profesores = profesores, alumnos
print(__doc__, viajeros, sep="\n", end=" viajeros\n")
print("Alumnos:", alumnos, "| Profesores:", profesores)

libres = PLAZAS_AUTOBUS - viajeros
por_viajero = PRECIO_AUTOBUS / viajeros
print(libres, libres // 3, libres % 3, PRECIO_AUTOBUS // viajeros)
print(round(por_viajero, 2), round(por_viajero), int(por_viajero))

noches: int = 3
noches = noches + 0.5
print(type(noches), noches * 2, 2 + noches ** 2)

hotel = "48,5"
total_hotel = float(hotel.replace(",", ".")) * noches
print(f"[{total_hotel:>9.2f}][{'Hotel':-^11}][{viajeros:04d}]")
print(r"C:\viajes\nuevo" + "\t|", "Granada" * 0 == "", sep="")

hay_plazas = libres > 0 or viajeros / 0 > 1
reserva = hay_plazas and "nada" in "Granada" and not libres > 10
print(hay_plazas, reserva, 3 < libres <= 4, 10 - 4 - 3 * 2 ** 2)
print(bool("False"), bool(0.0), True * 3 + 0.5, str(libres) * 2)
print("Plazas libres: " + libres)