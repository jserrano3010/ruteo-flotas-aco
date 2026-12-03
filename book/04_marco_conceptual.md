# 4. Marco conceptual

## 4.1 El problema de ruteo de vehículos con capacidad (CVRP)

Dado un grafo con un centro de distribución (nodo 0) y n − 1 clientes, cada uno con demanda qᵢ, y una flota de vehículos idénticos de capacidad C, el CVRP busca un conjunto de rutas que cumpla cuatro condiciones (Toth y Vigo, 2014):

- cada ruta empieza y termina en el nodo 0;
- cada cliente se visita exactamente una vez;
- la demanda atendida en cada ruta no supera C;
- la suma de las distancias de todas las rutas es mínima.

Una formulación compacta, con variables binarias x<sub>ij</sub> que indican si se usa el arco entre i y j, es:

$$\min \sum_{i<j} d_{ij}\,x_{ij}$$

$$\sum_{j} x_{ij} = 2\quad \forall i \neq 0, \qquad \sum_{e\in\delta(S)} x_e \ge 2\left\lceil \frac{\sum_{i\in S} q_i}{C}\right\rceil\quad \forall S\subseteq\{1,\ldots,n-1\}$$

La segunda familia, llamada **cortes de capacidad**, obliga a que cada grupo de clientes S reciba suficientes visitas para trasladar su demanda. Su número crece exponencialmente con los clientes. Por eso el modelo exacto se resuelve agregando cortes de forma iterativa, y por eso su tiempo crece tan rápido.

## 4.2 Métodos exactos y heurísticos

| Enfoque | Garantía | Tiempo | Uso típico |
|---|---|---|---|
| Exacto (MILP con cortes) | Óptimo certificado | Crece de forma explosiva | Validación, instancias pequeñas |
| Heurística constructiva (vecino más cercano, barrido) | Ninguna | Milisegundos | Solución inicial |
| Metaheurística (ACO, GRASP, búsqueda tabú, genéticos) | Ninguna formal, alta calidad empírica | Segundos a minutos | Operación diaria a escala |

El barrido angular (Gillett y Miller, 1974) y el algoritmo de ahorros (Clarke y Wright, 1964) son heurísticas clásicas. Las metaheurísticas combinan construcción, aprendizaje y búsqueda local para acercarse al óptimo en tiempos prácticos (Laporte, 2009).

## 4.3 Optimización por colonia de hormigas (ACO)

**Inspiración.** Las hormigas reales dejan **feromona** en los caminos que recorren. Las demás tienden a seguir los rastros más fuertes. Como los caminos cortos se recorren más veces en el mismo tiempo, acumulan más feromona, y la colonia termina prefiriéndolos sin que ninguna hormiga “conozca” el mapa completo. Dorigo, Maniezzo y Colorni (1996) trasladaron este mecanismo a la optimización con el **Ant System**. Dorigo y Gambardella (1997) lo refinaron con el **Ant Colony System**, y Dorigo y Stützle (2004) sistematizaron la familia ACO.

**En la optimización**, la feromona τ<sub>ij</sub> es un **número** asociado a cada arco. Funciona como la memoria compartida de la colonia y se combina con la **visibilidad** η<sub>ij</sub> = 1/d<sub>ij</sub>, que es el conocimiento “miope” de que lo cercano conviene:

$$p_{ij}=\frac{\tau_{ij}^{\alpha}\,\eta_{ij}^{\beta}}{\sum_{k\in N_k}\tau_{ik}^{\alpha}\,\eta_{ik}^{\beta}}$$

Después de cada iteración, la feromona se **evapora** (factor 1 − ρ) y se **refuerza** en los arcos de las buenas soluciones (Q/L<sub>k</sub>). Así, el sistema **actualiza probabilidades y feromonas** en cada ciclo para elegir mejores rutas.

**ACO en ruteo de vehículos.** Bullnheimer, Hartl y Strauss (1999) adaptaron el Ant System al VRP: la hormiga vuelve al depósito cuando la capacidad o la longitud máxima impiden seguir. Reimann, Doerner y Hartl (2004) mostraron que combinar ACO con heurísticas específicas del problema y con búsqueda local produce resultados competitivos. Nuestra propuesta sigue esa línea.

### Tres formas de actualizar la feromona

La evaporación y la regla de probabilidad son iguales en los tres esquemas. Lo que cambia es **quién deposita feromona y cuánto**:

| Esquema | Cómo funciona | Conviene usarlo cuando… |
|---|---|---|
| **Ant System** (Dorigo et al., 1996) | Todas las hormigas depositan Q/L<sub>k</sub> en la ruta que recorrieron | El problema es pequeño o mediano, se combina con búsqueda local, se necesita explicar cada paso o se quiere mantener la diversidad |
| **Elitista** (Dorigo et al., 1996) | Todas depositan y, además, la mejor ruta conocida recibe un refuerzo extra e·Q/L<sub>mejor</sub> en cada iteración | Hay poco tiempo de cómputo, ya se conoce una buena ruta que vale la pena explotar o se busca convergencia rápida |
| **MAX-MIN** (Stützle y Hoos, 2000) | Solo deposita la mejor hormiga y la feromona se mantiene entre un piso τ<sub>min</sub> y un techo τ<sub>max</sub>, para que ninguna ruta sea obligatoria ni imposible | El problema es grande, hay muchos óptimos locales, las corridas son largas o hay riesgo de estancamiento |

En esta propuesta se usa **Ant System**; los otros dos esquemas se presentan como referencia conceptual.

![Tres formas de actualizar la feromona](../assets/gif4_esquemas_feromona.gif)

## 4.4 Búsqueda local 2-OPT

Croes (1958) propuso el intercambio de dos arcos para el agente viajero, y Lin (1965) lo generalizó a los movimientos k-opt. En un viaje se eligen dos arcos (a, b) y (c, e) y se reemplazan por (a, c) y (b, e), invirtiendo el tramo b … c. El cambio se acepta si

$$d_{ab}+d_{ce}>d_{ac}+d_{be}$$

y se repite hasta que ningún intercambio mejore. **2-OPT no cambia qué clientes van en cada vehículo**, solo el orden dentro del viaje. Por eso complementa a ACO: ACO decide **la agrupación** y 2-OPT **pule el orden**, en particular **dónde termina el viaje**, que es lo que fija el costo del regreso.

## 4.5 GRASP

GRASP (Feo y Resende, 1995) construye cada solución eligiendo al azar entre los mejores candidatos de una **lista restringida (LRC)**, controlada por un parámetro α. Normalmente se acompaña de búsqueda local. En este estudio lo usamos **sin 2-OPT**, como referencia de construcción aleatoria **sin memoria**. La comparación con ACO aísla así el aporte del aprendizaje por feromonas.
