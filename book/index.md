# Ruteo inteligente de flotas con capacidad limitada

## Colonia de hormigas (ACO) y su versión mejorada con 2-OPT

**Investigadores:** Jairo Andrés Serrano Meléndez · Edwin Yunis  
**Tutor:** Alcides Santander  
**Programa:** Maestría en Ingeniería Industrial · Universidad del Norte · 2026

---

## Resumen ejecutivo

**El problema.** Toda empresa que distribuye desde un centro de distribución toma a diario la misma decisión: qué clientes asignar a cada vehículo y en qué orden visitarlos, sin superar la capacidad de carga. En la literatura se llama **problema de ruteo de vehículos con capacidad (CVRP)** (Dantzig y Ramser, 1959; Toth y Vigo, 2014). Es un problema **NP-difícil** (Lenstra y Rinnooy Kan, 1981): el número de soluciones posibles crece de forma explosiva con cada cliente. Por eso los métodos exactos, que garantizan la mejor solución, dejan de ser prácticos a escala real.

**Por qué importa.** En Colombia el transporte es el componente más grande del costo logístico de las empresas, y el costo de operar vehículos de carga ha subido de forma sostenida (DANE, 2025; Semana, 2026). Cada kilómetro que se evita reduce combustible, desgaste, horas de conductor y emisiones.

**La propuesta.** Desarrollamos un algoritmo de **optimización por colonia de hormigas (ACO)** (Dorigo y Stützle, 2004; Bullnheimer et al., 1999). Cada hormiga artificial construye una solución completa y **regresa al centro de distribución cada vez que el vehículo se llena**. La colonia aprende de forma colectiva **actualizando probabilidades y feromonas**. A ese algoritmo le integramos una mejora local **2-OPT** (Croes, 1958; Lin, 1965) en cada iteración: el **ACO mejorado**.

**Resultados en la instancia piloto** (1 centro, 23 clientes, 835 unidades, vehículos de 250 unidades):

| Indicador | Resultado |
|---|---|
| ACO mejorado (ACO + 2-OPT) | **682 km**, el óptimo, en **5 de 5** corridas |
| ACO | Mejor 694 km · promedio 704,8 km (brecha 3,3 %) |
| Modelo exacto (MILP, HiGHS) | 682 km certificados en ≈ 11,9 s |
| Tiempo del ACO mejorado hasta el óptimo | ≈ 0,2 s (≈ 59 veces menos que el exacto) |
| Reducción frente a la regla básica (vecino más cercano) | 876 → 682 km: **22,1 %** |
| Valor ilustrativo | ≈ **COP 216.116 por despacho** · ≈ COP 64,8 millones al año con 300 despachos |

**Hacia dónde vamos.** El siguiente paso es validar el método en instancias de referencia de 100 a 1.000 clientes (Uchoa et al., 2017) y con datos reales de operación. Después se incorporarán ventanas de tiempo y flota heterogénea, y se integrará con sistemas de despacho.

---

## Contenido del documento

1. [El problema y su relevancia](01_problema.md)
2. [Objetivos y alcance](02_objetivos.md)
3. [Glosario de símbolos y siglas](03_glosario.md): conviene leerlo **antes** de las fórmulas.
4. [Marco conceptual](04_marco_conceptual.md)
5. [Metodología](05_metodologia.md)
6. [Resultados](06_resultados.md)
7. [Comparación, valor económico y escalabilidad](07_comparacion.md)
8. [Limitaciones y hoja de ruta de I+D](08_hoja_de_ruta.md)
9. [Bibliografía](09_bibliografia.md)
10. Anexo: [cuaderno de verificación reproducible](anexo_verificacion.ipynb)

**Tablero interactivo:** [abrir el tablero](../index.html).
