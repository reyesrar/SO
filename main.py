import csv
import copy
import sys
from fifo import fifo_scheduler
from lifo import lifo_scheduler
from rr import rr_scheduler

DEFAULT_CSV = 'data.csv'

def read_csv(path):
    LISTA = []
    with open(path, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            proc = {
                'id': row['id'],
                'ti': int(row['ti']),
                't': int(row['t']),
                'rem': int(row['t']),
                'tf': None,
                'T': None,
                'E': None,
                'I': None,
                'completed': False
            }
            LISTA.append(proc)
    return LISTA

def print_results(name, resultados, metrics):
    print(f"\n--- {name} ---")
    print("id\tti\tt\ttf\tT\tE\tI")
    for r in resultados:
        I_fmt = f"{r['I']:.4f}" if r['I'] is not None else "N/A"
        print(f"{r['id']}\t{r['ti']}\t{r['t']}\t{r['tf']}\t{r['T']}\t{r['E']}\t{I_fmt}")

    print(f"Promedios: avg_T={metrics['avg_T']:.4f}, avg_E={metrics['avg_E']:.4f}, avg_I={metrics['avg_I']:.4f}")
    print(f"Tiempo de ejecución (CONT_REND): {metrics['CONT_REND']:.6f} s")

def compare_methods(stats):
    scores = {name: 0 for name in stats}

    best_T = min(stats, key=lambda n: stats[n]['avg_T'])
    scores[best_T] += 1

    best_E = min(stats, key=lambda n: stats[n]['avg_E'])
    scores[best_E] += 1

    best_I = max(stats, key=lambda n: stats[n]['avg_I'])
    scores[best_I] += 1

    winner = max(scores, key=lambda n: scores[n])
    return winner, scores

def pedir_quantum():
    while True:
        try:
            q = int(input("Ingresa el quantum (Q) para Round Robin: "))
            if q <= 0:
                print("El quantum debe ser un número positivo.")
                continue
            return q
        except ValueError:
            print("Entrada inválida. Por favor ingresa un número entero.")

def main():
    csv_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_CSV

    LISTA_ORIGINAL = read_csv(csv_path)
    if not LISTA_ORIGINAL:
        print("No hay actividades en el CSV. Asegúrate de tener columnas: id, ti, t")
        return

    # Pedir quantum al usuario
    Q = pedir_quantum()

    # FIFO
    acts_fifo = copy.deepcopy(LISTA_ORIGINAL)
    resultados_fifo, metrics_fifo = fifo_scheduler(acts_fifo)

    # LIFO
    acts_lifo = copy.deepcopy(LISTA_ORIGINAL)
    resultados_lifo, metrics_lifo = lifo_scheduler(acts_lifo)

    # RR
    acts_rr = copy.deepcopy(LISTA_ORIGINAL)
    resultados_rr, metrics_rr = rr_scheduler(acts_rr, Q)

    print_results("FIFO", resultados_fifo, metrics_fifo)
    print_results("LIFO", resultados_lifo, metrics_lifo)
    print_results(f"RR (Q={Q})", resultados_rr, metrics_rr)

    stats = {"FIFO": metrics_fifo, "LIFO": metrics_lifo, "RR": metrics_rr}
    winner, scores = compare_methods(stats)

    print("\n--- Comparación ---")
    print("Puntajes por métricas:", scores)
    print("Método ganador según puntaje:", winner)

if __name__ == '__main__':
    main()
