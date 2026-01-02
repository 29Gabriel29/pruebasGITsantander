# Script para leer numeros.csv y calcular estadísticas de cada columna
import csv
import statistics
import matplotlib.pyplot as plt

# Listas para almacenar los valores de cada columna
columna1 = []
columna2 = []

# Leer el archivo CSV
with open('numeros.csv', 'r') as file:
    reader = csv.reader(file)
    next(reader)  # Saltar el encabezado
    
    for row in reader:
        # Ignorar líneas vacías
        if row and len(row) >= 2:
            try:
                num1 = float(row[0])
                num2 = float(row[1])
                columna1.append(num1)
                columna2.append(num2)
            except (ValueError, IndexError):
                # Ignorar filas con datos inválidos
                continue

# Calcular estadísticas para la Columna 1
if columna1:
    media1 = statistics.mean(columna1)
    mediana1 = statistics.median(columna1)
    desviacion1 = statistics.stdev(columna1) if len(columna1) > 1 else 0
    
    print("=" * 50)
    print("ESTADÍSTICAS - COLUMNA 1 (Numero 1)")
    print("=" * 50)
    print(f"Media: {media1:.2f}")
    print(f"Mediana: {mediana1:.2f}")
    print(f"Desviación estándar: {desviacion1:.2f}")
    print(f"Cantidad de valores: {len(columna1)}")
else:
    print("No hay datos válidos en la Columna 1")

print()

# Calcular estadísticas para la Columna 2
if columna2:
    media2 = statistics.mean(columna2)
    mediana2 = statistics.median(columna2)
    desviacion2 = statistics.stdev(columna2) if len(columna2) > 1 else 0
    
    print("=" * 50)
    print("ESTADÍSTICAS - COLUMNA 2 (Numero 2)")
    print("=" * 50)
    print(f"Media: {media2:.2f}")
    print(f"Mediana: {mediana2:.2f}")
    print(f"Desviación estándar: {desviacion2:.2f}")
    print(f"Cantidad de valores: {len(columna2)}")
else:
    print("No hay datos válidos en la Columna 2")

print()
print("=" * 50)

# Crear gráfica de dispersión
if columna1 and columna2:
    plt.figure(figsize=(10, 6))
    plt.scatter(columna1, columna2, alpha=0.6, s=50, color='blue', edgecolors='black', linewidth=0.5)
    plt.xlabel('Columna 1 (Numero 1)', fontsize=12, fontweight='bold')
    plt.ylabel('Columna 2 (Numero 2)', fontsize=12, fontweight='bold')
    plt.title('Gráfica de Dispersión: Columna 1 vs Columna 2', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3, linestyle='--')
    plt.tight_layout()
    
    # Guardar la gráfica
    plt.savefig('grafica_dispersion.png', dpi=300, bbox_inches='tight')
    print("\nGráfica de dispersión guardada como 'grafica_dispersion.png'")
    
    # Mostrar la gráfica
    plt.show()
