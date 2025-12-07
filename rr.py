from time import perf_counter

def rr_scheduler(activities, Q):
    LISTA_ORDENADA = sorted(activities, key=lambda x: x['ti'])
    RESULTADOS = []
    COLA = []
    reloj = 0
    i = 0
    n = len(LISTA_ORDENADA)
    T_INICIO = perf_counter()

    while i < n or COLA:
        # Encolar llegadas cuyo ti <= reloj
        while i < n and LISTA_ORDENADA[i]['ti'] <= reloj:
            COLA.append(LISTA_ORDENADA[i])
            i += 1

        if not COLA:
            # No hay procesos listos: avanzar reloj al siguiente ti
            reloj = LISTA_ORDENADA[i]['ti']
            continue

        proc = COLA.pop(0)
        ejecutar = min(Q, proc['rem'])
        reloj += ejecutar
        proc['rem'] -= ejecutar

        # Encolar procesos que llegaron durante este slice
        while i < n and LISTA_ORDENADA[i]['ti'] <= reloj:
            COLA.append(LISTA_ORDENADA[i])
            i += 1

        if proc['rem'] == 0:
            proc['tf'] = reloj
            proc['T'] = proc['tf'] - proc['ti']
            proc['E'] = proc['T'] - proc['t']
            proc['I'] = proc['t'] / proc['T'] if proc['T'] > 0 else 1
            proc['completed'] = True
            RESULTADOS.append(proc)
        else:
            # No terminó: reencolar al final
            COLA.append(proc)

    T_FINAL = perf_counter()
    CONT_REND = T_FINAL - T_INICIO

    m = len(RESULTADOS)
    avg_T = sum(r['T'] for r in RESULTADOS) / m if m else 0
    avg_E = sum(r['E'] for r in RESULTADOS) / m if m else 0
    avg_I = sum(r['I'] for r in RESULTADOS) / m if m else 0

    METRICS = {'avg_T': avg_T, 'avg_E': avg_E, 'avg_I': avg_I, 'CONT_REND': CONT_REND}
    return RESULTADOS, METRICS
