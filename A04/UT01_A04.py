"""Muestre el intérprete y si es un entorno virtual."""

import sys

print("Intérprete:", sys.executable)
print("¿Entorno virtual?", sys.prefix != sys.base_prefix)