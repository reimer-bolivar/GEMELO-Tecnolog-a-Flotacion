# Capítulo 01 — Recepción y alimentación | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

## Objetivo y principio
Recepción, segregación por dominio y alimentación estable; controlar segregación de gruesos y efecto pepita.

## Interfaces
ROM y mineral dosificado.

## Selección y diseño experimental
Humedad, ley por dominio, distribución granulométrica, variabilidad de tonelaje. Comparar dominios con replicación; cuantificar incertidumbre y evitar extrapolar ensayos sin validación.

## Instrumentación y control
Pesaje, nivel de tolva, disponibilidad de alimentador. Definir rangos y alarmas en ingeniería de detalle.

## Mantenimiento y seguridad
Desgaste, atrapamientos, tránsito y polvo. Revisión de riesgos y procedimientos autorizados.

## FL-E01 — Recepción y alimentación

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E01-01 | Patio ROM | T08-E01-01 | FT-FL-E01-01 |
| FL-E01-02 | tolva | T08-E01-02 | FT-FL-E01-02 |
| FL-E01-03 | alimentador | T08-E01-03 | FT-FL-E01-03 |
| FL-E01-04 | báscula | T08-E01-04 | FT-FL-E01-04 |

## Fichas técnicas
Solicitar fabricante, modelo, capacidad, materiales, potencia, dimensiones, conexiones, manual IOM, repuestos, GA y FAT/SAT. Los TAG FL son posiciones documentales, no cantidades instaladas.

## FL-E01 — Recepción y alimentación

- `BAL-FL-E01-01` — Masa seca y húmeda; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E01-02` — Inventario y flujo de Au/Ag; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E01-03` — Agua y recirculaciones; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E01-04` — Inventario de acopio y variación de humedad; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E01-05` — Homogeneidad de alimentación; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

## FL-E01 — Recepción y alimentación

- `LAB-FL-E01-01` — ROM por lote: Au/Ag, humedad y granulometría. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E01-02` — Mineral dosificado: Au/Ag y masa de referencia. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

## Registros vinculados
Consultar [infografías](FL_INF_R00.md) y [planos](FL_PL_R00.md) por código de etapa.

## Referencias y marco normativo
- [Metso, evaluación de flotación](https://www.metso.com/portfolio/flotation-process-assessment/) y [auditoría de flotación](https://www.metso.com/insights/blog/mining-and-metals/flotation-process-audit-and-bottleneck-identification/): relación molienda, muestreo y desempeño.
- [Diagnosis and Optimization of Gold Ore Flotation Circuit via Linear Circuit Analysis and Mass Balance Simulation](https://www.mdpi.com/2075-163X/11/10/1065): caso publicado de circuito aurífero, no parámetros transferibles.
- [Towards Representative Metallurgical Sampling and Gold Recovery Testwork Programmes](https://www.mdpi.com/2075-163x/8/5/193): representatividad y QA/QC.
- [GISTM](https://globaltailingsreview.org/global-industry-standard/): gestión de relaves.
- Referencias candidatas heredadas: ISO 9001, 14001, 45001, 55001, ISO/IEC 17025, IEC 61511 y 62443 cuando procedan. Verificar edición, jurisdicción y aplicabilidad. Proveedores candidatos heredados: Jinpeng, Xinhai, Metso; fichas y manuales OEM pendientes.

## Antecedente documental T08 (texto original)
# T08-E01 — Recepción y alimentación

Tecnología: Flotación. Estado: propuesta conceptual.

## Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

## Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Trituración y cribado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

## Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T08-E01-01 | Patio ROM | FT-T08-E01-01 | Solicitar al OEM |
| T08-E01-02 | tolva | FT-T08-E01-02 | Solicitar al OEM |
| T08-E01-03 | alimentador | FT-T08-E01-03 | Solicitar al OEM |
| T08-E01-04 | báscula | FT-T08-E01-04 | Solicitar al OEM |

## Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

## Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

## Listado de infografías (solo títulos)
- INF-T08-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T08-E01-02 — Inventario y ubicación de activos
- INF-T08-E01-03 — Interfaces y controles críticos

## Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.
