#!/usr/bin/env python3
"""Contador de frecuencia de palabras de un archivo.
"""
# pylint: disable=invalid-name  # Nombre requerido: wordCount.py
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

    list_of_words = []
    word_to_index = {}
    freq = []
    line_num = 0
    try:
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                line_num += 1
                line = line.strip()
                if not line:
                    continue
                try:
                    tokens = line.split()
                    t = 0
                    while t < len(tokens):
                        word = tokens[t].strip()
                        if word:
                            if word not in word_to_index:
                                idx = len(list_of_words)
                                word_to_index[word] = idx
                                list_of_words.append(word)
                                freq.append(1)
                            else:
                                idx = word_to_index[word]
                                freq[idx] = freq[idx] + 1
                        t = t + 1
                except (ValueError, TypeError, AttributeError, IndexError) as e:
                    print(f"Error en línea {line_num} no se toma en cuenta: {e}", file=sys.stderr)
    except OSError as e:
        print(f"Error, no se pudo leer el archivo: {e}", file=sys.stderr)
        sys.exit(1)

    if len(list_of_words) == 0:
        print("Error: no se encontraron palabras válidas en el archivo.", file=sys.stderr)
        sys.exit(1)


    pairs = []
    i = 0
    while i < len(list_of_words):
        pairs.append((list_of_words[i], freq[i]))
        i = i + 1
    n_p = len(pairs)
    j = 0
    while j < n_p - 1:
        k = 0
        while k < n_p - 1 - j:
            if pairs[k][0] > pairs[k + 1][0]:
                tmp = pairs[k]
                pairs[k] = pairs[k + 1]
                pairs[k + 1] = tmp
            k = k + 1
        j = j + 1

    total_count = 0
    i = 0
    while i < len(pairs):
        total_count = total_count + pairs[i][1]
        i = i + 1

    lines = ["Palabra\tFrecuencia"]
    i = 0
    while i < len(pairs):
        lines.append(f"{pairs[i][0]}\t{pairs[i][1]}")
        i = i + 1
    lines.append("")
    lines.append(f"Número de palabras distintas: {len(list_of_words)}")

    total_time = time.perf_counter() - time_start
    result_text = "\n".join(lines)
    result_text += f"\n\nTiempo de ejecución: {total_time:.6f} segundos"
    print(result_text)

    base_name = os.path.splitext(os.path.basename(filepath))[0]
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    results_dir = os.path.join(parent_dir, "results")
    os.makedirs(results_dir, exist_ok=True)
    outpath = os.path.join(results_dir, base_name + "_WordCountResults.txt")
    try:
        with open(outpath, "w", encoding="utf-8") as out:
            out.write(result_text)
    except OSError as e:
        print(f"Error, no se pudo generar el archivo  {outpath}: {e}", file=sys.stderr)
