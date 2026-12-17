"""Pasar kilómetros a metros y millas"""

METROS_POR_KM = 1000
KM_POR_MILLA = 1.609344

maraton = 42.195
metros = maraton * METROS_POR_KM
millas = maraton / KM_POR_MILLA

print("""\"maratón\"""")

print("Metros:\t", metros)
print("Millas:\t", millas)

print(r"C:\DAW\ut01")