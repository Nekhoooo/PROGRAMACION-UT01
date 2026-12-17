"""Presupuesto de vallado y césped de una parcela"""
print(__doc__)
print("-------------Antiguo---------------")
print("Parcela de", 32.5, "x", 18, "metros")
print("Vallado:", (32.5 * 2 + 18 * 2) * 12.75, "euros")
print("Césped:", 32.5 * 18 * 4.25, "euros")
print("-" * 35)
"""
^^^^^^^^^^^^^^^^^^
Antiguo
----------------------
Nuevo
vvvvvvvvvvvvvvvvvvv
"""

parcela_largo, parcela_ancho = 32.5, 18
precio_valla = 12.75
precio_cesped = 4.25
parcela_perimetro = (parcela_largo + parcela_ancho) * 2
parcela_area = parcela_largo * parcela_ancho
coste_valla = parcela_perimetro * precio_valla
coste_cesped = parcela_area * precio_cesped
precio_total = coste_valla + coste_cesped
print("-------------Nuevo-----------------")
print("Parcela de:", parcela_largo, "x", parcela_ancho, "metros")
print("Perímetro:", parcela_perimetro, "metros")
print("Área:", parcela_area, "metros cuadrados")
print("Vallado:", coste_valla, "euros")
print("Césped", coste_cesped, "euros")
print("Precio total:", precio_total, "euros")
print("-----------------------------------")