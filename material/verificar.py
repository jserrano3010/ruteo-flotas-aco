"""Verificación de factibilidad de las soluciones publicadas en data/resultados_aco.json."""
import json
from pathlib import Path
from motor import D, q, CAP, costo, viajes
R = json.loads((Path(__file__).resolve().parent.parent / 'data' / 'resultados_aco.json').read_text(encoding='utf-8'))

def verificar(nombre, lista_viajes, total):
    visitados = [c for v in lista_viajes for c in v['ruta'][1:-1]]
    assert sorted(visitados) == list(range(1, 24)), f'{nombre}: cada cliente debe visitarse una vez'
    for v in lista_viajes:
        assert v['ruta'][0] == v['ruta'][-1] == 0, f'{nombre}: cada viaje sale y regresa al nodo 0'
        assert sum(q[i] for i in v['ruta'][1:-1]) == v['carga'] <= CAP, f'{nombre}: capacidad'
        assert costo(v['ruta']) == v['dist'], f'{nombre}: distancia'
    assert sum(v['dist'] for v in lista_viajes) == total, f'{nombre}: total'
    print(f'{nombre}: {total} · cargas {[v["carga"] for v in lista_viajes]} · OK')

if __name__ == '__main__':
    verificar('ACO', R['aco']['ilustrativa']['viajes'], R['aco']['ilustrativa']['costo'])
    verificar('ACO + 2-OPT', R['aco2']['ilustrativa']['viajes'], R['aco2']['ilustrativa']['costo'])
    verificar('Modelo exacto', R['exacto']['rutas'], 682)
    a = sorted(tuple(sorted(v['ruta'][1:-1])) for v in R['aco2']['ilustrativa']['viajes'])
    b = sorted(tuple(sorted(v['ruta'][1:-1])) for v in R['exacto']['rutas'])
    assert a == b
    print('El ACO mejorado y el modelo exacto agrupan a los clientes en los mismos 4 vehículos.')
