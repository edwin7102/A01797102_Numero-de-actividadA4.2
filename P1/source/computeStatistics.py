#!/usr/bin/env python3
"""Calcula estadísticas descriptivas (media, mediana, moda, desviación, varianza)
a partir de un archivo de números. Muestra resultados en pantalla y se guarda en results/.
"""
# pylint: disable=invalid-name  # Nombre solicitado: computeStatistics.py
import math
import os
import sys
import time

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Error: no se proporcionó el archivo de entrada.", file=sys.stderr)
        sys.exit(1)

    filepath = sys.argv[1]
    if not os.path.isfile(filepath):
        print(f"Error, no fue posible encontrar el archivo: {filepath}", file=sys.stderr)
        sys.exit(1)

    time_start = time.perf_counter()

    numbers = []
    line_num = 0
    try:
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                line_num += 1
                line = line.strip()
                if not line:
                    continue
                try:
                    val = float(line) if "." in line else int(line)
                    numbers.append(val)
                except ValueError as e:
                    print(f"Error en línea {line_num} no se toma en cuenta: {e}",
                          file=sys.stderr)
    except OSError as e:
        print(f"Error, no se pudo leer el archivo: {e}", file=sys.stderr)
        sys.exit(1)

    if len(numbers) == 0:
        print("Error: no se encontraron números válidos en el archivo.", file=sys.stderr)
        sys.exit(1)

    n = len(numbers)

    total = 0
    i = 0
    while i < n:
        total = total + numbers[i]
        i = i + 1
    mean = total / n

    sorted_nums = sorted(numbers)
    mid = n // 2
    if n % 2 == 1:
        median = sorted_nums[mid]
    else:
        median = (sorted_nums[mid - 1] + sorted_nums[mid]) / 2.0

    values = []
    counts = []
    i = 0
    while i < n:
        x = numbers[i]
        found = False
        j = 0
        while j < len(values):
            if values[j] == x:
                counts[j] = counts[j] + 1
                found = True
                break
            j = j + 1
        if not found:
            values.append(x)
            counts.append(1)
        i = i + 1
    max_count = 0
    j = 0
    while j < len(counts):
        if counts[j] > max_count:
            max_count = counts[j]
        j = j + 1
    mode_candidates = []
    j = 0
    while j < len(counts):
        if counts[j] == max_count:
            mode_candidates.append(values[j])
        j = j + 1
    if len(mode_candidates) == n:
        mode_val = "Amodal"
    elif len(mode_candidates) == 1:
        mode_val = mode_candidates[0]
    else:
        mode_val = ", ".join(str(x) for x in sorted(mode_candidates))

    sum_sq_diff = 0
    i = 0
    while i < n:
        diff = numbers[i] - mean
        sum_sq_diff = sum_sq_diff + diff * diff
        i = i + 1
    if n > 1:
        variance = sum_sq_diff / (n - 1)
    else:
        variance = 0.0
    std_dev = math.sqrt(variance)

    total_time = time.perf_counter() - time_start

    lines = [
        f"Número de datos\t{n}",
        f"Media\t{mean}",
        f"Mediana\t{median}",
        f"Moda\t{mode_val}",
        f"Desviación\t{std_dev}",
        f"Varianza\t{variance}",
        "",
        f"Tiempo de ejecución: {total_time:.6f} segundos",
    ]
    result_text = "\n".join(lines)
    print(result_text)

    base_name = os.path.splitext(os.path.basename(filepath))[0]
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    results_dir = os.path.join(parent_dir, "results")
    os.makedirs(results_dir, exist_ok=True)
    outpath = os.path.join(results_dir, base_name + "_StatisticsResults.txt")
    try:
        with open(outpath, "w", encoding="utf-8") as out:
            out.write(result_text)
    except OSError as e:
        print(f"Error, no se pudo generar el archivo {outpath}: {e}", file=sys.stderr)
