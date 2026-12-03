# 8. Limitaciones y hoja de ruta de I+D

## 8.1 Limitaciones de esta fase

- **Instancia piloto de 23 clientes.** Sirve para demostrar el concepto y validarlo contra el óptimo, pero no para afirmar el desempeño a gran escala.
- **Distancia Manhattan.** Aproxima recorridos urbanos; no incluye sentidos de vía, tráfico ni restricciones de acceso.
- **Solo distancia.** No modela tiempos de viaje o de servicio, ventanas horarias ni jornada del conductor.
- **Flota homogénea.** Un solo tipo de vehículo, sin costo fijo por vehículo usado.
- **Tiempos medidos en un equipo modesto** y con código sin optimizar. Los tiempos absolutos mejorarían con implementación compilada o paralela.
- **Valor económico ilustrativo**, construido con supuestos públicos y no con costos de una empresa concreta.

## 8.2 Hoja de ruta

| Fase | Objetivo | Entregable | Indicador de éxito |
|---|---|---|---|
| 1 · Prueba de concepto (completada) | ACO con capacidad y ACO mejorado en la instancia piloto | Tablero, documento técnico y código abierto | Óptimo en 5/5 corridas; ≈ 0,2 s |
| 2 · Validación a escala | Instancias de referencia de 100 a 1.000 clientes (Uchoa et al., 2017) | Informe de brechas frente a las mejores soluciones conocidas | Brecha promedio baja y estable con tiempo acotado |
| 3 · Realismo operativo | Distancias de red vial, ventanas de tiempo, flota heterogénea | Motor extendido (VRPTW y flota mixta) | Factibilidad del 100 % en datos reales |
| 4 · Piloto con empresa | Datos de despachos reales de un centro de distribución | Comparación antes y después | Reducción medida de km y costo |
| 5 · Integración | API o servicio para planeación diaria | Producto mínimo viable | Tiempo de respuesta compatible con el despacho |

## 8.3 Propuesta de valor

- **Para la operación:** menos kilómetros con la misma flota y mejor uso de la capacidad de los vehículos.
- **Para la planeación:** soluciones de alta calidad en segundos, que permiten replanificar cuando cambia la demanda.
- **Para la sostenibilidad:** menos combustible y menos emisiones por unidad entregada.
- **Para la investigación:** una base reproducible y abierta para extender a variantes más complejas del problema.
