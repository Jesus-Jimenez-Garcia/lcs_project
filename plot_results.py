# plot_results.py
import csv
import matplotlib.pyplot as plt
import os

# CSV generado por experiments.py
csv_file = "experiments_results.csv"

if not os.path.exists(csv_file):
    print(f"[ERROR] No se encontró {csv_file}. Ejecuta primero experiments.py")
    exit(1)

# Inicializar estructuras
algoritmos = ["Recursiva", "Hirschberg", "DP"]
datos = {alg: {"longitudes": [], "wall_time": [], "cpu_time": [], "memoria": []} for alg in algoritmos}

with open(csv_file, newline='') as f:
    reader = csv.DictReader(f)
    for row in reader:
        alg = row["algoritmo"]
        if alg not in algoritmos:
            continue
        datos[alg]["longitudes"].append(int(row["len_A"]))
        datos[alg]["wall_time"].append(float(row["wall_time"]))
        # Tratar valores nulos de CPU time
        try:
            datos[alg]["cpu_time"].append(float(row["cpu_time"]))
        except ValueError:
            datos[alg]["cpu_time"].append(0.0)
        datos[alg]["memoria"].append(int(row["memoria_bytes"]))

# Función que grafica y guarda
def graficar(x, ys, y_label, title, filename, log_scale=False):
    plt.figure(figsize=(8,5))
    for alg, y in ys.items():
        plt.plot(x[alg], y, marker='o', label=alg)
    plt.xlabel("Longitud de cadena A")
    plt.ylabel(y_label)
    plt.title(title)
    plt.legend()
    if log_scale:
        plt.yscale("log")
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()
    print(f"[INFO] Gráfica guardada en {os.path.abspath(filename)}")

# Crear gráficas
graficar(
    {alg: datos[alg]["longitudes"] for alg in algoritmos},
    {alg: datos[alg]["wall_time"] for alg in algoritmos},
    "Wall time (s)",
    "Tiempo de ejecución vs longitud de cadena",
    "wall_time.png",
    log_scale=True
)

graficar(
    {alg: datos[alg]["longitudes"] for alg in algoritmos},
    {alg: datos[alg]["cpu_time"] for alg in algoritmos},
    "CPU time (s)",
    "Tiempo de CPU vs longitud de cadena",
    "cpu_time.png",
    log_scale=True
)

graficar(
    {alg: datos[alg]["longitudes"] for alg in algoritmos},
    {alg: datos[alg]["memoria"] for alg in algoritmos},
    "Memoria máxima (bytes)",
    "Memoria máxima vs longitud de cadena",
    "memoria.png",
    log_scale=True
)
