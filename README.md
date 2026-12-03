# Ruteo inteligente de flotas con capacidad limitada · Colonia de hormigas (ACO)

**Maestría en Ingeniería Industrial · Universidad del Norte · 2026**
**Investigadores:** Jairo Andrés Serrano Meléndez · Edwin Yunis
**Tutor:** Alcides Santander

Propuesta de I+D para el problema de ruteo de vehículos con capacidad (CVRP). Proponemos un algoritmo de **colonia de hormigas (ACO)** en el que cada hormiga regresa al centro de distribución cuando su vehículo se llena, y una versión **mejorada con 2-OPT** integrada al aprendizaje por feromonas.

## Accesos

- **Tablero interactivo:** https://jserrano3010.github.io/ruteo-flotas-aco/
- **Documento técnico (Jupyter Book):** https://jserrano3010.github.io/ruteo-flotas-aco/book/

## Resultados en la instancia piloto (23 clientes, capacidad 250, distancia Manhattan)

| Método | Mejor | Promedio (5 semillas) | Tiempo hasta su mejor |
|---|---:|---:|---:|
| Vecino más cercano | 876 | — | < 0,001 s |
| GRASP sin 2-OPT (α = 0,1) | 738 | 758,4 | ≈ 0,004 s |
| ACO | 694 | 704,8 | ≈ 0,2 s |
| **ACO + 2-OPT** | **682** | **682,0** | ≈ 0,2 s |
| Modelo exacto (MILP, HiGHS) | 682 | — | ≈ 11,9 s |

Costo de referencia ilustrativo: ≈ COP 1.114 por km (diésel, rendimiento supuesto y participación del combustible según el ICTC del DANE).

## Estructura

| Carpeta | Contenido |
|---|---|
| `index.html`, `assets/` | Tablero, estilos, lógica de las gráficas y animaciones (GIF) |
| `data/instancia.json` | Coordenadas, demandas, matriz de distancias y óptimo exacto de referencia |
| `data/resultados_aco.json` | Resultados de todas las corridas, tiempos, sensibilidad y análisis económico |
| `material/motor.py` | ACO con regreso por capacidad, ACO + 2-OPT, GRASP y vecino más cercano (solo biblioteca estándar) |
| `material/generar_datos.py`, `material/sens.py` | Corridas con 5 semillas, tiempos y sensibilidad |
| `material/verificar.py` | Verificación de factibilidad de las soluciones publicadas |
| `material/modelo_exacto_CVRP.py` | Modelo exacto con cortes de capacidad (HiGHS) |
| `material/gif1.py`, `gif2.py`, `gif3.py` | Generación de las animaciones |
| `book/` | Documento técnico: capítulos en Markdown, `_config.yml`, `_toc.yml` y cuaderno de verificación |

## Reproducir

```bash
cd material
python sens.py            # sensibilidad (genera sens.json)
python generar_datos.py   # corridas, tiempos y economía → ../data/resultados_aco.json
python verificar.py       # comprobaciones de factibilidad
python modelo_exacto_CVRP.py 250   # requiere scipy, networkx y openpyxl
```

Para compilar el documento con Jupyter Book: `jupyter-book build book/`.
