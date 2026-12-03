# 6. Resultados

## 6.1 ACO

En la corrida ilustrativa (semilla 4), la mejor solución del ACO mide **694 km** y se encuentra en la iteración 92:

| Vehículo | Secuencia | Carga | Utilización | Distancia | Regreso |
|---|---|---:|---:|---:|---:|
| Vehículo 1 | 0 → 3 → 12 → 10 → 5 → 4 → 6 → 0 | 229 | 91,6 % | 170 | 64 |
| Vehículo 2 | 0 → 23 → 21 → 14 → 15 → 11 → 7 → 22 → 0 | 250 | 100,0 % | 214 | 53 |
| Vehículo 3 | 0 → 16 → 13 → 19 → 18 → 8 → 1 → 2 → 0 | 240 | 96,0 % | 236 | 41 |
| Vehículo 4 | 0 → 17 → 9 → 20 → 0 | 116 | 46,4 % | 74 | 27 |
| **Total** | | **835** | | **694** | **185** |


**La colonia aprende:** el costo promedio de las 24 hormigas baja de 1.133 km en la primera iteración a 909 km en la última. El promedio no llega al óptimo porque la elección sigue siendo probabilística: la colonia conserva capacidad de exploración.

![La colonia aprende: ACO frente a ACO mejorado](../assets/gif2_colonia_aprende.gif)

## 6.2 ACO mejorado (ACO + 2-OPT)

| Semilla | ACO | Iteración | ACO + 2-OPT | Iteración |
|---:|---:|---:|---:|---:|
| 0 | 712 | 76 | 682 | 36 |
| 1 | 710 | 49 | 682 | 165 |
| 2 | 696 | 106 | 682 | 2 |
| 3 | 712 | 19 | 682 | 65 |
| 4 | 694 | 92 | 682 | 58 |

El ACO obtiene en promedio **704,8 km** (brecha 3,3 %). El ACO mejorado obtiene **682 km en las 5 semillas**, que es el óptimo certificado. La mejora viene principalmente del **orden de cada viaje**. Por ejemplo, en el viaje 0 → 17 → 20 → 9 → 2 → 1 → 8 → 18 → 0 (172 km), 2-OPT invierte el tramo 9 … 18 y el viaje queda 0 → 17 → 20 → 18 → 8 → 1 → 2 → 9 → 0 (166 km). Se quitan los arcos 20–9 (13) y 18–0 (75) y se ponen 20–18 (48) y 9–0 (34). El viaje **termina más cerca del centro** y el regreso baja de 75 a 34.

## 6.3 Solución óptima: los 4 vehículos

| Vehículo | Secuencia | Carga | Utilización | Distancia | Regreso |
|---|---|---:|---:|---:|---:|
| Vehículo 1 | 0 → 3 → 12 → 4 → 6 → 10 → 5 → 0 | 229 | 91,6 % | 158 | 43 |
| Vehículo 2 | 0 → 22 → 7 → 11 → 15 → 14 → 21 → 23 → 0 | 250 | 100,0 % | 214 | 40 |
| Vehículo 3 | 0 → 16 → 19 → 13 → 18 → 8 → 1 → 2 → 0 | 240 | 96,0 % | 236 | 41 |
| Vehículo 4 | 0 → 17 → 9 → 20 → 0 | 116 | 46,4 % | 74 | 27 |
| **Total** | | **835** | | **682** | **151** |


Esta solución **agrupa a los clientes exactamente igual** que el modelo exacto. Dos de las rutas se recorren en sentido contrario, con la misma distancia. Los regresos suman **151 km** (22,1 % del total). El vehículo 4 queda con baja utilización (46,4 %): es un hallazgo operativo para la siguiente fase, en la que se puede evaluar una flota heterogénea o el equilibrio de cargas.

![Los 4 vehículos recorren la ruta óptima](../assets/gif3_camiones_ruta_optima.gif)

**Arcos con mayor feromona al final (ACO mejorado):**

| Arco | τ final | d<sub>ij</sub> |
|---|---:|---:|
| 5–10 | 0,2288 | 4 |
| 7–22 | 0,2264 | 39 |
| 21–23 | 0,2179 | 8 |
| 7–11 | 0,2142 | 15 |
| 1–2 | 0,2031 | 11 |
| 8–18 | 0,2014 | 8 |
| 17–20 | 0,2000 | 10 |
| 0–16 | 0,1868 | 40 |

Los arcos más reforzados son, en su mayoría, conexiones cortas que forman parte de la solución óptima. También aparecen arcos largos, como 7–22 (39 km), que son necesarios para articular un viaje completo: la colonia no se limita a elegir siempre lo más cercano.

## 6.4 Sensibilidad

| Método | Parámetros | Mejor | Promedio | Desv. est. | Iteración prom. | Brecha prom. |
|---|---|---:|---:|---:|---:|---:|
| ACO | β=2, ρ=0,1 | 694 | 704,8 | 8,1 | 68,4 | 3,34 % |
| ACO | β=2, ρ=0,3 | 696 | 707,2 | 5,9 | 95,8 | 3,70 % |
| ACO | β=5, ρ=0,1 | 712 | 716,8 | 2,4 | 35,6 | 5,10 % |
| ACO + 2-OPT | β=2, ρ=0,1 | 682 | 682,0 | 0,0 | 65,2 | 0,00 % |
| ACO + 2-OPT | β=2, ρ=0,3 | 682 | 686,0 | 4,9 | 56,0 | 0,59 % |
| ACO + 2-OPT | β=5, ρ=0,1 | 698 | 698,0 | 0,0 | 6,2 | 2,35 % |

- **β = 5** vuelve a la hormiga “miope”: se parece al vecino más cercano, converge rápido y obtiene peores resultados. Incluso el ACO mejorado se queda en 698, porque 2-OPT corrige el orden pero no la **agrupación** de clientes.
- **ρ = 0,3** hace que la colonia olvide más rápido. El ACO mejorado todavía alcanza 682, pero no en todas las semillas (promedio 686).
- **Configuración recomendada:** β = 2 y ρ = 0,1.
