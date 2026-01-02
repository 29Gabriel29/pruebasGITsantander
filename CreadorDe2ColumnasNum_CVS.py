# crea un CVS con 2 columnas de numeros
import csv
import random

rango_min = 1
rango_max = 100
cantidad_filas = 100

with open('numeros.csv', 'w') as file:
    writer = csv.writer(file)
    writer.writerow(['Numero 1', 'Numero 2'])
    for i in range(cantidad_filas):
        num1 = random.randint(rango_min, rango_max)
        num2 = random.randint(rango_min, rango_max)
        writer.writerow([num1, num2])

# leer el CSV y mostrar los numeros
with open('numeros.csv', 'r') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
