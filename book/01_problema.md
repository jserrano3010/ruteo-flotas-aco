# 1. El problema y su relevancia

## 1.1 Una decisión que se repite todos los días

Una distribuidora de alimentos, un operador de última milla, una empresa de materiales o una cooperativa que abastece a sus asociados comparten la misma estructura operativa:

- Un **centro de distribución** desde donde salen los vehículos.
- Un conjunto de **clientes** con una **demanda** conocida para el día.
- Una **flota** cuyos vehículos tienen **capacidad limitada**.

Cada día hay que responder dos preguntas: **¿qué clientes van en cada vehículo?** y **¿en qué orden se visitan?** Cada viaje debe empezar y terminar en el centro de distribución, y ningún vehículo puede llevar más de su capacidad. El objetivo es atender a todos los clientes recorriendo la **menor distancia total**.

Este es el **problema de ruteo de vehículos con capacidad (CVRP)**. Lo formularon por primera vez Dantzig y Ramser (1959) como el problema de despachar camiones de combustible. Desde entonces es uno de los problemas más estudiados de la investigación de operaciones (Laporte, 2009; Toth y Vigo, 2014).

## 1.2 Por qué es difícil

El CVRP es **NP-difícil** (Lenstra y Rinnooy Kan, 1981). Hasta hoy no se conoce ningún algoritmo que lo resuelva de forma óptima en un tiempo que crezca de manera razonable con el tamaño del problema. Solo el orden de visita de **7 clientes** ya tiene 7! = 5.040 posibilidades. Con **23 clientes**, a los órdenes se suma la forma de repartirlos entre los vehículos, y el número de soluciones se vuelve astronómico.

Los métodos exactos, como la programación entera con planos de corte, garantizan el óptimo, pero su tiempo de cómputo crece muy rápido. En instancias de referencia de 100 a 1.000 clientes, incluso los mejores algoritmos exactos y heurísticos del estado del arte siguen compitiendo por mejoras pequeñas (Uchoa et al., 2017). En la práctica, las empresas necesitan buenas soluciones **en segundos o minutos**, no en horas.

## 1.3 Por qué importa económicamente

- En Colombia, las empresas destinan una parte importante de sus ingresos a la logística, y el **transporte es el componente más grande** de ese costo, según la Encuesta Nacional Logística del DNP (citada en Semana, 2026).
- El **Índice de Costos del Transporte de Carga por Carretera** del DANE registra aumentos sostenidos, impulsados por el combustible, la mano de obra y los peajes (DANE, 2025).
- El combustible pesa alrededor del **40 %** de la canasta de costos de un vehículo de carga en el ICTC (DANE, 2016).

Por eso, cada kilómetro que el ruteo elimina se traduce directamente en menor costo variable y menos emisiones. Con un costo de referencia de **COP 1.114 por km**, la diferencia entre una regla básica de despacho (876 km) y la solución óptima (682 km) en nuestra instancia piloto es de unos **COP 216.116 por despacho** (cálculo ilustrativo; ver capítulo 7).

## 1.4 El error de ignorar el regreso

Muchos análisis simplificados tratan el ruteo como un **agente viajero (TSP)**: un solo vehículo, una sola ruta y sin límite de carga. En la instancia piloto esa ruta mide 500 km, pero **no es factible**: un vehículo de 250 unidades no puede llevar 835. La solución real necesita al menos ⌈835/250⌉ = 4 viajes. Además, **los regresos al centro de distribución suman 151 km**, el 22,1 % de la distancia óptima. Un método útil tiene que decidir **dónde termina cada viaje**, porque eso define el costo del regreso.
