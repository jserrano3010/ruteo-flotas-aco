# 2. Objetivos y alcance

## 2.1 Objetivo general

Diseñar, implementar y validar un método de ruteo basado en **optimización por colonia de hormigas (ACO)** que asigne clientes a vehículos con capacidad limitada y defina el orden de visita. El método debe minimizar la distancia total recorrida, **incluido el regreso al centro de distribución**, con tiempos de cómputo compatibles con la planeación diaria de una operación de distribución.

## 2.2 Objetivos específicos

1. **Formular** el problema de distribución como un CVRP con un centro de distribución, demanda conocida, flota homogénea de capacidad C y distancia Manhattan.
2. **Desarrollar** un algoritmo ACO en el que cada hormiga construya una solución completa, **regrese al centro de distribución al agotar su capacidad** y aprenda mediante la actualización de **probabilidades y feromonas**.
3. **Integrar** una búsqueda local 2-OPT al proceso de aprendizaje (ACO mejorado) y medir su aporte frente al ACO.
4. **Validar** la calidad de las soluciones contra el **óptimo certificado** por un modelo exacto de programación entera.
5. **Comparar** el método con referencias usuales (vecino más cercano y GRASP sin búsqueda local) en **distancia, estabilidad y tiempo de cómputo**.
6. **Analizar la sensibilidad** del método a sus parámetros principales (β y ρ).
7. **Traducir** la reducción de kilómetros a un **orden de magnitud económico**, con supuestos explícitos.
8. **Garantizar la reproducibilidad** mediante código abierto, datos estructurados y verificaciones automáticas.

## 2.3 Alcance de esta fase

| Incluido | Fuera de alcance (fases siguientes) |
|---|---|
| Un centro de distribución, 23 clientes, demanda conocida | Varios centros de distribución |
| Flota homogénea de capacidad 250 | Flota heterogénea, costos fijos por vehículo |
| Objetivo: distancia total (km) | Tiempo de viaje, ventanas de tiempo, jornada laboral |
| Distancia Manhattan como aproximación urbana | Distancias reales de red vial y tráfico |
| Validación contra el óptimo exacto | Validación en instancias de 100 a 1.000 clientes |

**Convención de modelado.** Una hormiga construye **una** solución completa haciendo **4 viajes**. Cada viaje corresponde a uno de los **4 vehículos** de la flota.
