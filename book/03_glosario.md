# 3. Glosario de símbolos y siglas

Este capítulo va **antes** de las fórmulas a propósito: así, quien lea la metodología sabe cómo se pronuncia y qué representa cada símbolo.

## 3.1 Datos del problema

| Símbolo | Cómo se lee | Significado | Valor en la instancia |
|---|---|---|---|
| n | “ene” | Número de nodos: centro de distribución + clientes | 24 |
| i, j | “i”, “jota” | Índices de nodos: i es el nodo actual y j el siguiente | 0 a 23 |
| 0 | “nodo cero” | Centro de distribución: de ahí salen y ahí regresan todos los viajes | (0, 0) |
| xᵢ, yᵢ | “equis sub i”, “ye sub i” | Coordenadas del nodo i | — |
| d<sub>ij</sub> | “de sub i jota” | Distancia Manhattan: \|xᵢ − xⱼ\| + \|yᵢ − yⱼ\| | d<sub>0,17</sub> = 19 |
| d<sub>i0</sub> | “de sub i cero” | Distancia de regreso del cliente i al centro | — |
| qᵢ | “cu sub i” | Demanda del cliente i | Total 835 |
| C | “ce” o “capacidad” | Capacidad de cada vehículo | 250 |
| carga | — | Unidades a bordo en el viaje actual | 0 a 250 |
| ⌈ ⌉ | “techo de” | Redondeo hacia arriba | ⌈835/250⌉ = 4 |

## 3.2 Colonia de hormigas

| Símbolo | Cómo se lee | Significado | Valor |
|---|---|---|---|
| m | “eme” | Hormigas por iteración | 24 |
| k | “ka” | Índice de la hormiga | 1 a 24 |
| t | “te” | Iteración | 1 a 200 |
| N<sub>k</sub> | “ene sub ka” | Clientes factibles: no visitados y que caben en el vehículo | — |
| τ<sub>ij</sub> | “tau sub i jota” | Feromona del arco i–j: la memoria de la colonia | — |
| τ<sub>0</sub> | “tau cero” | Feromona inicial = 1/(n·L<sub>vc</sub>) | 1/(24·876) |
| L<sub>vc</sub> | “ele ve ce” | Distancia de la solución del vecino más cercano | 876 |
| η<sub>ij</sub> | “eta sub i jota” | Visibilidad = 1/d<sub>ij</sub> | η<sub>8,18</sub> = 1/8 |
| p<sub>ij</sub> | “pe sub i jota” | Probabilidad de ir de i a j | — |
| α (a) | “alfa” | Peso de la feromona | 1 |
| β (b) | “beta” | Peso de la distancia | 2 |
| ρ | “ro” | Evaporación por iteración | 0,1 |
| Q | “cu mayúscula” | Feromona que reparte cada hormiga | 1 |
| L<sub>k</sub> | “ele sub ka” | Distancia total de la hormiga k, con regresos | — |
| Δτ<sub>ij</sub><sup>k</sup> | “delta tau” | Feromona que deposita la hormiga k en el arco i–j | Q/L<sub>k</sub> |
| ← | “se actualiza como” | Reemplazo del valor por el cálculo de la derecha | — |
| Σ | “sumatoria” | Suma de términos | — |

## 3.3 Mejora y evaluación

| Término | Significado |
|---|---|
| 2-OPT (“dos-opt”) | Búsqueda local que quita dos arcos de un viaje, invierte el tramo intermedio y reconecta si baja la distancia |
| Brecha | (distancia del método − óptimo) / óptimo × 100 |
| Utilización | carga / C × 100 |
| Semilla | Número que fija la aleatoriedad para poder repetir una corrida |
| α de GRASP | Tamaño relativo de la lista de candidatos de GRASP (no es el α de ACO) |
| c<sub>km</sub> | Costo operativo de referencia por kilómetro |

## 3.4 Siglas

| Sigla | Se pronuncia | Nombre | Uso en este documento |
|---|---|---|---|
| ACO | “a-ce-o” | Ant Colony Optimization | Metaheurística principal |
| CVRP | “ce-uve-erre-pe” | Capacitated Vehicle Routing Problem | Problema central |
| VRP | “uve-erre-pe” | Vehicle Routing Problem | Familia de problemas |
| TSP | “te-ese-pe” | Traveling Salesman Problem | Antecedente sin capacidad |
| GRASP | “grasp” | Greedy Randomized Adaptive Search Procedure | Referencia de comparación |
| LRC | “ele-erre-ce” | Lista restringida de candidatos | Componente de GRASP |
| MILP | “milp” | Mixed Integer Linear Programming | Modelo exacto |
| HiGHS | “jais” | Solver de código abierto | Motor del modelo exacto |
| NP-difícil | “ene-pe difícil” | Clase de complejidad | Explica por qué el exacto no escala |
| ICTC | “i-ce-te-ce” | Índice de Costos del Transporte de Carga (DANE) | Fuente económica |
| COP | “ce-o-pe” | Peso colombiano | Moneda |
