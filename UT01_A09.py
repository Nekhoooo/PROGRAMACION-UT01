"""Conversor de segundos a horas, minutos y segundos"""
#Parecido al binario. Dividir la cantidad de segundos. Por cada conversion, el resultado es tu "objetivo" y
#el resto es el siguiente numero a dividir hasta los segundos, donde el resto de la division de los minutos
#son los segundos restantes

#Constantes
SEGUNDOS_EN_DIAS = 86400
SEGUNDOS_EN_HORA = 3600

#Variables
segundos_totales = 200000
hora = (segundos_totales % SEGUNDOS_EN_DIAS) // SEGUNDOS_EN_HORA
minutos = (segundos_totales % SEGUNDOS_EN_HORA) // 60
segundos = segundos_totales % 60

print(segundos_totales, "segundos son", hora, "h", minutos, "m", segundos, "s")

#7384: 2 3 4
#59: 0 0 59
#3600: 1 0 0
#86399: 23 59 59

#Segunda parte: Variables
dias = segundos_totales // SEGUNDOS_EN_DIAS

print(segundos_totales, "segundos son", dias, "D", hora, "H", minutos, "M", segundos, "S")
#200000: 2 7 33 20

#Originalmente, en la hora, con poner 'segundos totales // 3600' es suficiente cuando los segundos no
#superan las 24 horas. Una vez superadas, hay que añadirle el resto de la conversión a días para que puedas
#sacar las horas correctamente