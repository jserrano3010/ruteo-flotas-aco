# 5. Metodología

## 5.1 Instancia piloto

- **Nodos:** 24. El nodo 0 es el centro de distribución en (0, 0); los nodos 1 a 23 son clientes.
- **Demanda total:** 835 unidades. **Capacidad por vehículo:** C = 250, así que se necesitan al menos ⌈835/250⌉ = 4 viajes.
- **Distancia:** Manhattan, d<sub>ij</sub> = \|xᵢ − xⱼ\| + \|yᵢ − yⱼ\|. La matriz de 24 × 24 es simétrica. Se interpreta como recorrido por cuadras, una aproximación razonable para la distribución urbana.
- **Objetivo:** minimizar la distancia total, incluidos los regresos al centro de distribución. Esta fase no modela tiempos.

## 5.2 ACO con regreso por capacidad

**Convención:** una hormiga construye una solución completa de **4 viajes**, uno por vehículo.

| Paso | Acción | Fórmula | Variables |
|---|---|---|---|
| 1 | Inicializar | τ<sub>ij</sub> = τ<sub>0</sub> = 1/(n·L<sub>vc</sub>) para todo arco. | n = 24, L<sub>vc</sub> = 876 (vecino más cercano con capacidad). |
| 2 | Salir | La hormiga k parte del nodo 0 con carga = 0. | k: hormiga; C = 250. |
| 3 | Filtrar por capacidad | N<sub>k</sub> = {j no visitado : q<sub>j</sub> ≤ C − carga}. | q<sub>j</sub>: demanda; N<sub>k</sub>: candidatos factibles. |
| 4 | Calcular probabilidades | p<sub>ij</sub> = τ<sub>ij</sub><sup>α</sup> η<sub>ij</sub><sup>β</sup> / Σ<sub>k∈N<sub>k</sub></sub> τ<sub>ik</sub><sup>α</sup> η<sub>ik</sub><sup>β</sup>. | η<sub>ij</sub> = 1/d<sub>ij</sub>; α = 1; β = 2. |
| 5 | Elegir y avanzar | Se sortea j con las probabilidades p<sub>ij</sub>; carga ← carga + q<sub>j</sub>. | Lo más probable no es obligatorio: así se explora. |
| 6 | Regresar al llenarse | Si N<sub>k</sub> está vacío: se suma d<sub>i0</sub>, carga ← 0 y empieza un nuevo viaje. | d<sub>i0</sub>: distancia de regreso. |
| 7 | Cerrar | Atendidos todos los clientes, se regresa al 0 y se calcula L<sub>k</sub>. | L<sub>k</sub> incluye todos los regresos. |
| 8 | Evaporar | τ<sub>ij</sub> ← (1 − ρ) τ<sub>ij</sub> en todos los arcos. | ρ = 0,1: se conserva el 90 %. |
| 9 | Depositar | τ<sub>ij</sub> ← τ<sub>ij</sub> + Q/L<sub>k</sub> en los arcos usados por cada hormiga, en ambos sentidos. | Q = 1; las soluciones cortas refuerzan más. |
| 10 | Repetir | Se repite con m = 24 hormigas durante 200 iteraciones y se guarda la mejor solución. | 4.800 soluciones evaluadas por corrida. |


**Parámetros:** m = 24, 200 iteraciones, α = 1, β = 2, ρ = 0,1, Q = 1. Son los mismos para todas las variantes y siguen los valores usuales de la literatura (Dorigo y Stützle, 2004).

**Ejemplo del primer paso.** En la iteración 1 la feromona es igual en todos los arcos, así que la probabilidad depende solo de η<sup>2</sup>. Desde el nodo 0, el cliente 17 (d = 19) tiene un 19,0 %, el 3 (d = 22) un 14,1 % y el 20 (d = 27) un 9,4 %. La hormiga **sortea**: el más probable no siempre gana, y eso permite explorar.

![Una hormiga construye su solución](../assets/gif1_hormiga_paso_a_paso.gif)

## 5.3 ACO mejorado: ACO + 2-OPT

En cada iteración, después de que las 24 hormigas construyen sus soluciones:

1. Se identifica la **mejor hormiga** de la iteración.
2. Se aplica **2-OPT a cada uno de sus viajes**, por separado; la carga no cambia.
3. Esa solución mejorada **reemplaza** a la original **antes** de evaporar y depositar feromona.

Así, la colonia aprende de soluciones ya corregidas. Esto es distinto de aplicar 2-OPT solo al final: en pruebas preliminares, aplicarlo al final alcanzó el óptimo en 2 de 5 semillas, y aplicarlo dentro del aprendizaje lo alcanzó en 5 de 5.

## 5.4 Métodos de referencia

- **Vecino más cercano con capacidad:** desde la posición actual se va al cliente más cercano que quepa; si ninguno cabe, se regresa al 0. Es determinístico y además define L<sub>vc</sub>.
- **GRASP sin 2-OPT:** en cada paso se sortea entre los ⌈α·\|N\|⌉ candidatos factibles más cercanos, con α = 0,1, 0,3 y 0,5 y 200 iteraciones.
- **Modelo exacto (MILP):** formulación por aristas con cortes de capacidad agregados de forma iterativa, resuelta con HiGHS (Huangfu y Hall, 2018) a través de SciPy (Virtanen et al., 2020).

## 5.5 Diseño experimental y medición

- **Semillas:** 0 a 4 para cada método estocástico. Se reportan el mejor valor, el promedio, la desviación estándar y la iteración del mejor.
- **Sensibilidad:** β ∈ {2, 5} y ρ ∈ {0,1; 0,3} para ACO y ACO mejorado, con 30 corridas en total.
- **Tiempo de cómputo:** tiempo de reloj de la corrida completa y tiempo aproximado hasta encontrar la mejor solución (tiempo × iteración del mejor / 200). Se midió en un equipo de 2 núcleos con Python sin paralelizar.
- **Verificación:** en cada solución publicada se comprueba que cada cliente se visita una sola vez, que ningún viaje supera C, que todos los viajes empiezan y terminan en 0, y se recalcula la distancia desde la matriz (ver [anexo](anexo_verificacion.ipynb)).

## 5.6 Modelo económico de referencia

$$c_{km}=\frac{\text{precio del diésel}/\text{rendimiento}}{\text{participación del combustible}}=\frac{11.200/25}{0{,}402}\approx 1.114\ \text{COP/km}$$

- Diésel a COP 11.200 por galón (Portafolio, 2026).
- Rendimiento supuesto de 25 km por galón para un vehículo de distribución mediano.
- Participación del combustible del 40,2 % en la canasta del ICTC (DANE, 2016; ponderaciones vigentes según DANE, 2025).
- 1 unidad de distancia = 1 km; 300 despachos al año.

Es un **orden de magnitud** para dimensionar el valor, no una cotización.
