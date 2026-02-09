#!/usr/bin/env python3
"""Convierte números de un archivo a binario y hexadecimal.
"""
# pylint: disable=invalid-name  # Nombre solicitado: convertNumbers.py
import os
import sys
import time

HEX_DIGITS = "0123456789ABCDEF"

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
                    if "." in line:
                        val = int(float(line))
                    else:
                        val = int(line)
                    numbers.append(val)
                except (ValueError, OverflowError) as e:
                    print(f"Error en línea {line_num}, no se toma en cuenta: {e}", file=sys.stderr)
    except OSError as e:
        print(f"Error, no se pudo leer el archivo: {e}", file=sys.stderr)
        sys.exit(1)

    if len(numbers) == 0:
        print("Error: no hay números válidos en el archivo.", file=sys.stderr)
        sys.exit(1)

    rows = []
    idx_num = 0
    while idx_num < len(numbers):
        n = numbers[idx_num]
        value = n
        if value < 0:
            value = (1 << 32) + value
        if value == 0:
            bin_str = "0"
        else:
            digits_bin = []
            num_b = value
            while num_b > 0:
                digits_bin.append(num_b % 2)
                num_b = num_b // 2
            i_b = len(digits_bin) - 1
            result_bin = []
            while i_b >= 0:
                result_bin.append(str(digits_bin[i_b]))
                i_b = i_b - 1
            bin_str = "".join(result_bin)
        value = n
        if value < 0:
            value = (1 << 32) + value
        if value == 0:
            hex_str = "0"
        else:
            digits_hex = []
            num_h = value
            while num_h > 0:
                digits_hex.append(num_h % 16)
                num_h = num_h // 16
            i_h = len(digits_hex) - 1
            result_hex = []
            while i_h >= 0:
                result_hex.append(HEX_DIGITS[digits_hex[i_h]])
                i_h = i_h - 1
            hex_str = "".join(result_hex)
        rows.append((n, bin_str, hex_str))
        idx_num = idx_num + 1

    lines = ["Id\tValor\tBinario\tHexadecimal"]
    idx = 1
    while idx <= len(rows):
        n, bin_str, hex_str = rows[idx - 1]
        lines.append(f"{idx}\t{n}\t{bin_str}\t{hex_str}")
        idx = idx + 1
    result_text = "\n".join(lines)

    total_time = time.perf_counter() - time_start
    result_text += f"\n\nTiempo de ejecución: {total_time:.6f} segundos"
    print(result_text)

    base_name = os.path.splitext(os.path.basename(filepath))[0]
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    results_dir = os.path.join(parent_dir, "results")
    os.makedirs(results_dir, exist_ok=True)
    outpath = os.path.join(results_dir, base_name + "_ConvertionResults.txt")
    try:
        with open(outpath, "w", encoding="utf-8") as out:
            out.write(result_text)
    except OSError as e:
        print(f"Error, no se pudo generar el archivo  {outpath}: {e}", file=sys.stderr)
