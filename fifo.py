from time import perf_counter

def fifo_scheduler(activities):
    # LISTA_ORDENADA según ti ascendente (convención del documento)
    LISTA_ORDENADA = sorted(activities, key=lambda x: x['ti'])
    RESULTADOS = []
    reloj = 0
    T_INICIO = perf_counter()

    while LISTA_ORDENADA:
        proc = LISTA_ORDENADA.pop(0)  # tomar la primera actividad (frente)
        if reloj < proc['ti']:
            reloj = proc['ti']
        reloj += proc['t']
        proc['tf'] = reloj
        proc['T'] = proc['tf'] - proc['ti']
        proc['E'] = proc['T'] - proc['t']
        proc['I'] = proc['t'] / proc['T'] if proc['T'] > 0 else 1
        proc['completed'] = True
        RESULTADOS.append(proc)

    T_FINAL = perf_counter()
    CONT_REND = T_FINAL - T_INICIO

    n = len(RESULTADOS)
    avg_T = sum(r['T'] for r in RESULTADOS) / n if n else 0
    avg_E = sum(r['E'] for r in RESULTADOS) / n if n else 0
    avg_I = sum(r['I'] for r in RESULTADOS) / n if n else 0

    METRICS = {'avg_T': avg_T, 'avg_E': avg_E, 'avg_I': avg_I, 'CONT_REND': CONT_REND}
    return RESULTADOS, METRICS
