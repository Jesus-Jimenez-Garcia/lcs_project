import time
import csv
import tracemalloc

# Intentar importar resource para poder ejecutar en Linux y MAc
try:
    import resource
    HAS_RESOURCE = True
except ImportError:
    HAS_RESOURCE = False

from lcs_recursive import lcs_recursive
from lcs_dp import lcs_dp
from lcs_hirschberg import hirschberg


def medir(algoritmo, a, b):
    """
    Ejecuta un algoritmo de LCS y mide:
    - Tiempo real (wall time)
    - Tiempo de CPU (resource en Unix | process_time en Windows)
    - Memoria máxima (tracemalloc)
    - Resultado de la subsecuencia común más larga

    Devuelve un diccionario con las métricas medidas.
    """

    # === Tiempo CPU inicial ===
    if HAS_RESOURCE:
        cpu_start = resource.getrusage(resource.RUSAGE_SELF).ru_utime
    else:
        cpu_start = time.process_time()  # Windows

    # === Memoria ===
    tracemalloc.start()

    # === Tiempo real ===
    t0 = time.perf_counter()

    resultado = algoritmo(a, b)

    t1 = time.perf_counter()

    memoria = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()

    # === Tiempo CPU final ===
    if HAS_RESOURCE:
        cpu_end = resource.getrusage(resource.RUSAGE_SELF).ru_utime
        cpu_time = cpu_end - cpu_start
    else:
        cpu_time = time.process_time() - cpu_start

    return {
        "wall_time": t1 - t0,
        "cpu_time": cpu_time,
        "memoria_bytes": memoria,
        "lcs": resultado
    }


if __name__ == "__main__":

    # ======================================================
    # 5–7 parejas de cadenas con longitud creciente (≥1000)
    # ======================================================
    strings = [
        ("abcde", "acebd"),                        # pequeño (validación)
        ("a"*50 + "b"*50, "a"*50),                 # ~100
        ("abc"*400, "acb"*400),                    # ~1200 símbolos
        ("0123456789"*200, "2468"*200),            # ~2000 símbolos
        ("ABCDEFGH"*300, "ACEG"*600),              # ~2400 símbolos
        ("xyz"*500, "xzy"*500),                    # ~3000 símbolos
    ]

    # ======================================================
    # Apertura del CSV de resultados
    # ======================================================
    with open("experiments_results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        # Cabecera
        writer.writerow([
            "Caso",
            "Longitud A",
            "Longitud B",
            "Algoritmo",
            "Wall Time (s)",
            "CPU Time (s)",
            "Memoria (bytes)",
            "LCS Resultado"
        ])

        # ==================================================
        # Ejecución de casos
        # ==================================================
        for i, (A, B) in enumerate(strings):
            print(f"\n=== Caso {i+1} ===")
            print(f"Longitud A = {len(A)}, Longitud B = {len(B)}")

            # ========================
            # Versión recursiva pura
            # ========================
            if len(A) <= 20:
                r1 = medir(lcs_recursive, A, B)
                print("Recursiva:", r1)

                writer.writerow([
                    i + 1, len(A), len(B),
                    "Recursiva",
                    r1["wall_time"],
                    r1["cpu_time"],
                    r1["memoria_bytes"],
                    r1["lcs"]
                ])

            # ========================
            # Método de Hirschberg
            # ========================
            r2 = medir(hirschberg, A, B)
            print("Hirschberg:", r2)

            writer.writerow([
                i + 1, len(A), len(B),
                "Hirschberg",
                r2["wall_time"],
                r2["cpu_time"],
                r2["memoria_bytes"],
                r2["lcs"]
            ])

            # ========================
            # Programación dinámica
            # ========================
            r3 = medir(lcs_dp, A, B)
            print("DP:", r3)

            writer.writerow([
                i + 1, len(A), len(B),
                "DP",
                r3["wall_time"],
                r3["cpu_time"],
                r3["memoria_bytes"],
                r3["lcs"]
            ])

    print("\nResultados guardados en experiments_results.csv")

