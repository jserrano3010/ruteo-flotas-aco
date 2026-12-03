# 7. Comparación, valor económico y escalabilidad

## 7.1 Comparación de métodos

Todos los métodos resuelven el mismo CVRP: 23 clientes, capacidad 250 y regreso obligatorio. Las heurísticas usan 5 semillas y 200 iteraciones.

| Método | Mejor (km) | Promedio | Brecha | Tiempo de corrida | Tiempo hasta su mejor | Costo por despacho (COP) |
|---|---:|---:|---:|---:|---:|---:|
| Vecino más cercano | 876 | — | 28,4 % | < 0,001 s | — | 975.864 |
| GRASP sin 2-OPT (α = 0,1) | 738 | 758,4 | 11,2 % | 0,008 s | 0,004 s | 844.858 |
| GRASP sin 2-OPT (α = 0,3) | 824 | 853,6 | 25,2 % | 0,008 s | 0,003 s | 950.910 |
| GRASP sin 2-OPT (α = 0,5) | 968 | 1.011,2 | 48,3 % | 0,008 s | 0,003 s | 1.126.477 |
| ACO | 694 | 704,8 | 3,3 % | 0,58 s | 0,20 s | 785.147 |
| **ACO + 2-OPT** | 682 | 682,0 | 0,0 % | 0,62 s | 0,20 s | 759.748 |
| Modelo exacto (MILP) | 682 | — | 0,0 % | 11,90 s | 11,90 s | 759.748 |

*Brecha y costo calculados con el promedio cuando existe. Los tiempos se midieron en un equipo de 2 núcleos con Python sin paralelizar.*

**Lectura:**

1. **El aprendizaje por feromonas aporta.** Con el mismo número de iteraciones, ACO (704,8 km en promedio) supera a GRASP sin búsqueda local (758,4 km).
2. **2-OPT cierra la brecha.** Integrado al aprendizaje, lleva a ACO al óptimo en todas las semillas con casi el mismo tiempo.
3. **Velocidad.** El ACO mejorado encuentra el óptimo en ≈ 0,2 s; el modelo exacto necesita ≈ 11,9 s, unas **59 veces más**.

## 7.2 Escalabilidad

Con 23 clientes, el modelo exacto todavía es viable, y por eso lo usamos como **árbitro** de la calidad. Pero el CVRP es NP-difícil (Lenstra y Rinnooy Kan, 1981). A medida que crece el número de clientes, el tiempo de los métodos exactos aumenta mucho más rápido que el de una metaheurística, cuyo costo por iteración crece de forma polinomial (para ACO, del orden de m·n² por iteración). Las instancias de referencia actuales, de 100 a 1.000 clientes (Uchoa et al., 2017), son precisamente el terreno donde las metaheurísticas híbridas se vuelven indispensables. **Validar el método en ese rango es el siguiente hito de I+D.**

## 7.3 Valor económico (ilustrativo)

Con c<sub>km</sub> ≈ **COP 1.114** (capítulo 5):

| Comparación frente a la solución del ACO mejorado (682 km) | km evitados por despacho | COP por despacho | COP al año (300 despachos) |
|---|---:|---:|---:|
| Regla básica (vecino más cercano, 876 km) | 194 | 216.116 | 64.834.800 |
| GRASP sin 2-OPT, mejor corrida (738 km) | 56 | 62.384 | 18.715.200 |
| ACO, mejor corrida (694 km) | 12 | 13.368 | 4.010.400 |

El valor crece con el tamaño de la operación: más clientes, más vehículos y más despachos diarios multiplican los kilómetros evitables. Estas cifras son un **orden de magnitud** con supuestos explícitos. La siguiente fase debe reemplazarlos por datos reales de costo, distancia vial y frecuencia de despacho.
