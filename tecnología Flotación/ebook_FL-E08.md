# Capítulo 08 — Servicios transversales | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

## Objetivo y principio
Soporte transversal de disponibilidad, laboratorio, control y seguridad; no constituye una etapa metalúrgica en serie.

## Interfaces
Energía, agua, insumos y datos → servicios a las demás etapas.

## Selección y diseño experimental
Confiabilidad, mantenibilidad, capacidad de servicios y calidad metrológica. Comparar dominios con replicación; cuantificar incertidumbre y evitar extrapolar ensayos sin validación.

## Instrumentación y control
MCC, PLC/SCADA, alarmas, calibración y registro histórico. Definir rangos y alarmas en ingeniería de detalle.

## Mantenimiento y seguridad
LOTO, emergencias, ciberseguridad, competencias y mantenimiento. Revisión de riesgos y procedimientos autorizados.

## FL-E08 — Servicios transversales

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E08-01 | Subestación | T08-E08-01 | FT-FL-E08-01 |
| FL-E08-02 | MCC | T08-E08-02 | FT-FL-E08-02 |
| FL-E08-03 | PLC/SCADA | T08-E08-03 | FT-FL-E08-03 |
| FL-E08-04 | laboratorio | T08-E08-04 | FT-FL-E08-04 |
| FL-E08-05 | taller | T08-E08-05 | FT-FL-E08-05 |
| FL-E08-06 | sistemas de emergencia | T08-E08-06 | FT-FL-E08-06 |

## Fichas técnicas
Solicitar fabricante, modelo, capacidad, materiales, potencia, dimensiones, conexiones, manual IOM, repuestos, GA y FAT/SAT. Los TAG FL son posiciones documentales, no cantidades instaladas.

## FL-E08 — Servicios transversales

- `BAL-FL-E08-01` — Masa seca y húmeda; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E08-02` — Inventario y flujo de Au/Ag; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E08-03` — Agua y recirculaciones; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E08-04` — Consumo de servicios y distribución; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E08-05` — Disponibilidad y conciliación de inventarios auxiliares; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

## FL-E08 — Servicios transversales

- `LAB-FL-E08-01` — Agua de servicio: calidad según uso. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E08-02` — QA/QC: blancos, duplicados y materiales certificados. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E08-03` — Verificación de básculas, caudalímetros y laboratorio. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

## Registros vinculados
Consultar [infografías](FL_INF_R00.md) y [planos](FL_PL_R00.md) por código de etapa.

## Referencias y marco normativo
- [Metso, evaluación de flotación](https://www.metso.com/portfolio/flotation-process-assessment/) y [auditoría de flotación](https://www.metso.com/insights/blog/mining-and-metals/flotation-process-audit-and-bottleneck-identification/): relación molienda, muestreo y desempeño.
- [Diagnosis and Optimization of Gold Ore Flotation Circuit via Linear Circuit Analysis and Mass Balance Simulation](https://www.mdpi.com/2075-163X/11/10/1065): caso publicado de circuito aurífero, no parámetros transferibles.
- [Towards Representative Metallurgical Sampling and Gold Recovery Testwork Programmes](https://www.mdpi.com/2075-163x/8/5/193): representatividad y QA/QC.
- [GISTM](https://globaltailingsreview.org/global-industry-standard/): gestión de relaves.
- Referencias candidatas heredadas: ISO 9001, 14001, 45001, 55001, ISO/IEC 17025, IEC 61511 y 62443 cuando procedan. Verificar edición, jurisdicción y aplicabilidad. Proveedores candidatos heredados: Jinpeng, Xinhai, Metso; fichas y manuales OEM pendientes.

## Antecedente documental T08 (texto original)
# T08-E08 — Servicios transversales

Tecnología: Flotación. Estado: propuesta conceptual.

## Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

## Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

## Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T08-E08-01 | Subestación | FT-T08-E08-01 | Solicitar al OEM |
| T08-E08-02 | MCC | FT-T08-E08-02 | Solicitar al OEM |
| T08-E08-03 | PLC/SCADA | FT-T08-E08-03 | Solicitar al OEM |
| T08-E08-04 | laboratorio | FT-T08-E08-04 | Solicitar al OEM |
| T08-E08-05 | taller | FT-T08-E08-05 | Solicitar al OEM |
| T08-E08-06 | sistemas de emergencia | FT-T08-E08-06 | Solicitar al OEM |

## Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

## Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

## Listado de infografías (solo títulos)
- INF-T08-E08-01 — Diagrama funcional de servicios transversales
- INF-T08-E08-02 — Inventario y ubicación de activos
- INF-T08-E08-03 — Interfaces y controles críticos

## Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.
