import csv
import multiprocessing as mp
import random
import statistics
import time
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sorts.bubblesort import bubbleSort
from sorts.heapsort import heapSort
from sorts.quicksort import quickSort


ALGORITHMS = {
    "Bubble Sort": bubbleSort,
    "Quick Sort": quickSort,
    "Heap Sort": heapSort,
}

SIZES = [1000, 10000, 100000]
RUNS = 3
TIMEOUT_SECONDS = 300
OUTPUT_DIR = Path("resultados")
CSV_FILE = OUTPUT_DIR / "resultados_benchmark.csv"


def generate_random_array(size):
    random.seed(size)
    return [random.randint(0, size * 10) for _ in range(size)]

def sort_worker(algorithm_name, values, queue):
    algorithm = ALGORITHMS[algorithm_name]
    start = time.perf_counter()
    sorted_values, movements = algorithm(values)
    elapsed = time.perf_counter() - start

    if sorted_values != sorted(values):
        raise ValueError(f"{algorithm_name} nao ordenou corretamente.")

    queue.put((elapsed, movements))

def run_sort(algorithm_name, values):
    queue = mp.Queue()
    process = mp.Process(target=sort_worker, args=(algorithm_name, values.copy(), queue))

    process.start()
    process.join(TIMEOUT_SECONDS)

    if process.is_alive():
        process.terminate()
        process.join()
        if process.is_alive():
            process.kill()
            process.join()
        return None, None, "timeout"

    if process.exitcode != 0:
        return None, None, "erro"

    elapsed, movements = queue.get()
    return elapsed, movements, "ok"

def calculate_results():
    rows = []

    for size in SIZES:
        original_values = generate_random_array(size)

        for algorithm_name in ALGORITHMS:
            times = []
            movements = []
            statuses = []

            for run_number in range(1, RUNS + 1):
                print(f"Executando {algorithm_name} com {size} elementos - execucao {run_number}")
                elapsed, movement_count, status = run_sort(algorithm_name, original_values)
                times.append(elapsed)
                movements.append(movement_count)
                statuses.append(status)

                if status != "ok":
                    remaining_runs = RUNS - run_number
                    times.extend([None] * remaining_runs)
                    movements.extend([None] * remaining_runs)
                    statuses.extend([status] * remaining_runs)
                    break

            valid_times = [value for value in times if value is not None]
            valid_movements = [value for value in movements if value is not None]

            mean_time = statistics.mean(valid_times) if valid_times else None
            standard_deviation = statistics.stdev(valid_times) if len(valid_times) > 1 else 0
            mean_movements = round(statistics.mean(valid_movements)) if valid_movements else None

            row = {
                "algoritmo": algorithm_name,
                "tamanho": size,
                "tempo_execucao_1": times[0],
                "tempo_execucao_2": times[1],
                "tempo_execucao_3": times[2],
                "tempo_medio": mean_time,
                "desvio_padrao": standard_deviation,
                "movimentacoes": mean_movements,
                "status": "ok" if all(status == "ok" for status in statuses) else "timeout/erro",
            }
            rows.append(row)

            print(
                f"{algorithm_name:>11} | n={size:<6} | "
                f"media={format_time(mean_time)} | status={row['status']}"
            )

    return rows


def format_time(value):
    if value is None:
        return "n/a"
    return f"{value:.6f}s"

def save_csv(rows):
    OUTPUT_DIR.mkdir(exist_ok=True)
    fieldnames = [
        "algoritmo",
        "tamanho",
        "tempo_execucao_1",
        "tempo_execucao_2",
        "tempo_execucao_3",
        "tempo_medio",
        "desvio_padrao",
        "movimentacoes",
        "status",
    ]

    with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

def generate_charts(rows):
    valid_rows = [row for row in rows if row["tempo_medio"] is not None]
    algorithms = list(ALGORITHMS.keys())

    generate_line_chart(valid_rows, algorithms)
    generate_bar_chart(valid_rows, algorithms)
    generate_grouped_bar_chart(valid_rows, algorithms)

def generate_line_chart(rows, algorithms):
    plt.figure(figsize=(10, 6))

    for algorithm in algorithms:
        values = [find_mean_time(rows, algorithm, size) for size in SIZES]
        plt.plot(SIZES, values, marker="o", label=algorithm)

    plt.title("Crescimento do tempo medio conforme o tamanho do vetor")
    plt.xlabel("Tamanho do vetor")
    plt.ylabel("Tempo medio (s)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "linha_tempo_medio_por_tamanho.png", dpi=160)
    plt.close()

def generate_bar_chart(rows, algorithms):
    fig, axes = plt.subplots(1, len(SIZES), figsize=(15, 5), squeeze=False)

    for index, size in enumerate(SIZES):
        values = [find_mean_time(rows, algorithm, size) for algorithm in algorithms]
        axis = axes[0][index]
        axis.bar(algorithms, values)
        axis.set_title(f"{size} elementos")
        axis.set_xlabel("Algoritmo")
        axis.set_ylabel("Tempo medio (s)")
        axis.tick_params(axis="x", rotation=25)
        axis.grid(axis="y", alpha=0.3)

    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "barras_tempo_medio_por_tamanho.png", dpi=160)
    plt.close(fig)

def generate_grouped_bar_chart(rows, algorithms):
    x_positions = range(len(SIZES))
    bar_width = 0.8 / len(algorithms)

    plt.figure(figsize=(11, 6))

    for algorithm_index, algorithm in enumerate(algorithms):
        offsets = [position + algorithm_index * bar_width for position in x_positions]
        values = [find_mean_time(rows, algorithm, size) for size in SIZES]
        plt.bar(offsets, values, width=bar_width, label=algorithm)

    center_offsets = [
        position + bar_width * (len(algorithms) - 1) / 2
        for position in x_positions
    ]
    plt.xticks(center_offsets, [str(size) for size in SIZES])
    plt.title("Comparacao dos algoritmos lado a lado")
    plt.xlabel("Tamanho do vetor")
    plt.ylabel("Tempo medio (s)")
    plt.legend()
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "barras_agrupadas_1000_10000_100000.png", dpi=160)
    plt.close()

def find_mean_time(rows, algorithm, size):
    for row in rows:
        if row["algoritmo"] == algorithm and row["tamanho"] == size:
            return row["tempo_medio"]
    return 0


def main():
    rows = calculate_results()
    save_csv(rows)
    generate_charts(rows)

    print(f"\nCSV: {CSV_FILE}")
    print(f"Grafico de linha: {OUTPUT_DIR / 'linha_tempo_medio_por_tamanho.png'}")
    print(f"Grafico de barras: {OUTPUT_DIR / 'barras_tempo_medio_por_tamanho.png'}")
    print(f"Grafico de barras agrupadas: {OUTPUT_DIR / 'barras_agrupadas_1000_10000_100000.png'}")


if __name__ == "__main__":
    mp.freeze_support()
    main()
