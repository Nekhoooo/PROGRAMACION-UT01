"""Factura alineada en formato europeo"""
#Constantes
IVA = 0.21
#Variables
concepto1 = "Portátil"
unidades1 = 1
precio1 = 849
concepto2 = "Ratón"
unidades2 = 2
precio2 = 19.95
concepto3 = "Monitor"
unidades3 = 2
precio3 = 189.90
importe1 = unidades1 * precio1
importe2 = unidades2 * precio2
importe3 = unidades3 * precio3
base_imponible = importe1 + importe2 + importe3
base_iva = base_imponible * IVA
total = base_imponible + base_iva

print(f"{'Concepto':<12}{'Uds.':>5}{'Precio':>9}{'Importe':>11}")
print("-" * 37)
print(f"{'Portátil':<12}{unidades1:>5}{precio1:>8.2f}€{importe1:>10.2f}€".replace(".", ","))
print(f"{'Ratón':<12}{unidades2:>5}{precio2:>8.2f}€{importe2:>10.2f}€".replace(".", ","))
print(f"{'Monitor':<12}{unidades3:>5}{precio3:>8.2f}€{importe3:>10.2f}€".replace(".", ","))
print("-" * 37)
print(f"Base Imponible {base_imponible:>21.2f}€".replace(".", ","))
print(f"IVA (21%) {base_iva:>26.2f}€".replace(".", ","))
print(f"Total {total:>30.2f}€".replace(".", ","))