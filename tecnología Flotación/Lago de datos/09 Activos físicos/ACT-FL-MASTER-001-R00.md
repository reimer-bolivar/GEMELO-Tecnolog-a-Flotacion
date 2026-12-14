---
code: ACT-FL-MASTER-001-R00
revision: R00
technology: Flotación aurífera
technology_code: FL
origin_code: T08
reference_capacity_tpd_dry: 500
status: Ingeniería conceptual — pendiente de aprobación
language: es
---

# Listado maestro de activos físicos por etapas y tecnología

## 1. Gobernanza y alcance

Tecnología FL / T08: flotación aurífera, 500 t/d de sólidos secos como referencia heredada. Este registro consolida las posiciones de la fuente `FL_ACT_R00.md`, contrastadas con `FL_MASTER_001_R00.md`. No incluye otras tecnologías de la planta de oro porque la gobernanza de este trabajo está limitada a Flotación.

- [Carpeta de gobernanza](https://chatgpt.com/library/d/6b1af98d41308191b4b5d4a87972fd37)
- [Lago de datos](https://chatgpt.com/library/d/6b205176d07c819184f66e5eada81aa6)

Los TAG, denominaciones y códigos de ficha se conservan literalmente. Las clases y funciones son propuestas de clasificación funcional, no especificaciones OEM. Una posición puede representar un conjunto de equipos o una instalación; no equivale a una unidad instalada. Cantidad física, fabricante, modelo, potencia, dimensiones, ubicación definitiva, criticidad y estado operativo: pendientes de levantamiento o ingeniería. No apto para construcción.

## 2. Resumen por tecnología y etapa

| Tecnología | Origen | Etapa | Denominación | Posiciones TAG | Fichas requeridas |
|---|---|---|---|---:|---:|
| FL | T08 | FL-E01 | Recepción y alimentación | 4 | 4 |
| FL | T08 | FL-E02 | Trituración y cribado | 5 | 5 |
| FL | T08 | FL-E03 | Molienda y clasificación | 5 | 5 |
| FL | T08 | FL-E04 | Acondicionamiento de pulpa | 4 | 4 |
| FL | T08 | FL-E05 | Flotación rougher–scavenger–cleaner | 5 | 5 |
| FL | T08 | FL-E06 | Espesamiento, filtrado y despacho de concentrado | 5 | 5 |
| FL | T08 | FL-E07 | Relaves y agua | 5 | 5 |
| FL | T08 | FL-E08 | Servicios transversales | 6 | 6 |
| **Total FL** | **T08** | **8 etapas** | | **39** | **39** |

## 3. Listado detallado por etapa

### FL-E01 — Recepción y alimentación

| TAG FL | Activo (fuente) | TAG origen T08 | Ficha requerida | Clase propuesta | Función conceptual |
|---|---|---|---|---|---|
| FL-E01-01 | Patio ROM | T08-E01-01 | FT-FL-E01-01 | Infraestructura | Recepción y acopio de mineral ROM |
| FL-E01-02 | tolva | T08-E01-02 | FT-FL-E01-02 | Equipo | Pulmón de alimentación |
| FL-E01-03 | alimentador | T08-E01-03 | FT-FL-E01-03 | Equipo | Dosificación de mineral |
| FL-E01-04 | báscula | T08-E01-04 | FT-FL-E01-04 | Instrumentación | Medición de masa alimentada |

### FL-E02 — Trituración y cribado

| TAG FL | Activo (fuente) | TAG origen T08 | Ficha requerida | Clase propuesta | Función conceptual |
|---|---|---|---|---|---|
| FL-E02-01 | Trituradora primaria | T08-E02-01 | FT-FL-E02-01 | Equipo | Reducción primaria de tamaño |
| FL-E02-02 | trituradora secundaria | T08-E02-02 | FT-FL-E02-02 | Equipo | Reducción secundaria de tamaño |
| FL-E02-03 | criba | T08-E02-03 | FT-FL-E02-03 | Equipo | Separación granulométrica |
| FL-E02-04 | transportador | T08-E02-04 | FT-FL-E02-04 | Equipo | Transporte de mineral |
| FL-E02-05 | detector de metales | T08-E02-05 | FT-FL-E02-05 | Instrumentación | Detección de elementos metálicos |

### FL-E03 — Molienda y clasificación

| TAG FL | Activo (fuente) | TAG origen T08 | Ficha requerida | Clase propuesta | Función conceptual |
|---|---|---|---|---|---|
| FL-E03-01 | Molino | T08-E03-01 | FT-FL-E03-01 | Equipo | Liberación mineral mediante molienda |
| FL-E03-02 | hidrociclones | T08-E03-02 | FT-FL-E03-02 | Equipo agrupado | Clasificación hidráulica |
| FL-E03-03 | bomba de pulpa | T08-E03-03 | FT-FL-E03-03 | Equipo | Impulsión de pulpa |
| FL-E03-04 | sumidero | T08-E03-04 | FT-FL-E03-04 | Infraestructura | Recepción y regulación de pulpa |
| FL-E03-05 | instrumentación de densidad | T08-E03-05 | FT-FL-E03-05 | Instrumentación | Medición de densidad de pulpa |

### FL-E04 — Acondicionamiento de pulpa

| TAG FL | Activo (fuente) | TAG origen T08 | Ficha requerida | Clase propuesta | Función conceptual |
|---|---|---|---|---|---|
| FL-E04-01 | Tanque agitado | T08-E04-01 | FT-FL-E04-01 | Equipo | Mezcla y acondicionamiento |
| FL-E04-02 | bombas dosificadoras | T08-E04-02 | FT-FL-E04-02 | Equipo agrupado | Dosificación de reactivos |
| FL-E04-03 | instrumentos | T08-E04-03 | FT-FL-E04-03 | Instrumentación agrupada | Medición de variables de acondicionamiento |
| FL-E04-04 | contención | T08-E04-04 | FT-FL-E04-04 | Infraestructura | Contención de derrames |

### FL-E05 — Flotación rougher–scavenger–cleaner

| TAG FL | Activo (fuente) | TAG origen T08 | Ficha requerida | Clase propuesta | Función conceptual |
|---|---|---|---|---|---|
| FL-E05-01 | Celdas rougher | T08-E05-01 | FT-FL-E05-01 | Equipo agrupado | Recuperación primaria por flotación |
| FL-E05-02 | celdas scavenger | T08-E05-02 | FT-FL-E05-02 | Equipo agrupado | Recuperación de valores remanentes |
| FL-E05-03 | celdas cleaner | T08-E05-03 | FT-FL-E05-03 | Equipo agrupado | Mejora de ley del concentrado |
| FL-E05-04 | soplador | T08-E05-04 | FT-FL-E05-04 | Equipo | Suministro de aire |
| FL-E05-05 | bombas | T08-E05-05 | FT-FL-E05-05 | Equipo agrupado | Transferencia de pulpas de flotación |

### FL-E06 — Espesamiento, filtrado y despacho de concentrado

| TAG FL | Activo (fuente) | TAG origen T08 | Ficha requerida | Clase propuesta | Función conceptual |
|---|---|---|---|---|---|
| FL-E06-01 | Espesador | T08-E06-01 | FT-FL-E06-01 | Equipo | Concentración de sólidos del concentrado |
| FL-E06-02 | filtro prensa | T08-E06-02 | FT-FL-E06-02 | Equipo | Desaguado del concentrado |
| FL-E06-03 | tanque | T08-E06-03 | FT-FL-E06-03 | Equipo | Acopio o regulación de corriente; servicio por definir |
| FL-E06-04 | báscula | T08-E06-04 | FT-FL-E06-04 | Instrumentación | Pesaje para control y despacho |
| FL-E06-05 | almacén | T08-E06-05 | FT-FL-E06-05 | Infraestructura | Almacenamiento de concentrado |

### FL-E07 — Relaves y agua

| TAG FL | Activo (fuente) | TAG origen T08 | Ficha requerida | Clase propuesta | Función conceptual |
|---|---|---|---|---|---|
| FL-E07-01 | Espesador | T08-E07-01 | FT-FL-E07-01 | Equipo | Espesamiento de relaves |
| FL-E07-02 | filtro | T08-E07-02 | FT-FL-E07-02 | Equipo | Desaguado de relaves |
| FL-E07-03 | bombas | T08-E07-03 | FT-FL-E07-03 | Equipo agrupado | Transferencia de relaves o agua; servicio por definir |
| FL-E07-04 | tanque de agua recuperada | T08-E07-04 | FT-FL-E07-04 | Equipo | Acopio de agua recuperada |
| FL-E07-05 | instalación de relaves | T08-E07-05 | FT-FL-E07-05 | Infraestructura | Gestión y disposición de relaves |

### FL-E08 — Servicios transversales

| TAG FL | Activo (fuente) | TAG origen T08 | Ficha requerida | Clase propuesta | Función conceptual |
|---|---|---|---|---|---|
| FL-E08-01 | Subestación | T08-E08-01 | FT-FL-E08-01 | Sistema eléctrico | Transformación y distribución eléctrica |
| FL-E08-02 | MCC | T08-E08-02 | FT-FL-E08-02 | Sistema eléctrico | Control y protección de motores |
| FL-E08-03 | PLC/SCADA | T08-E08-03 | FT-FL-E08-03 | Sistema de control | Automatización y supervisión |
| FL-E08-04 | laboratorio | T08-E08-04 | FT-FL-E08-04 | Instalación | Muestreo y análisis metalúrgico |
| FL-E08-05 | taller | T08-E08-05 | FT-FL-E08-05 | Instalación | Soporte de mantenimiento |
| FL-E08-06 | sistemas de emergencia | T08-E08-06 | FT-FL-E08-06 | Sistema agrupado | Respuesta a emergencias |

## 4. Diccionario y reglas de codificación

| Campo | Regla |
|---|---|
| Tecnología | FL, equivalente a T08 en el inventario de origen |
| Etapa | FL-E01 a FL-E08 |
| TAG | FL-E##-##, identificador único de posición |
| Origen | T08-E##-##, trazabilidad histórica |
| Ficha | FT- seguido del TAG; identifica una ficha requerida, no una ficha aprobada |
| Clase y función | Clasificación propuesta para consulta y gestión de activos |

No renumerar TAG existentes. Si se desagrega un conjunto en unidades físicas, mantener el TAG padre y aprobar una convención de subidentificadores. Evitar duplicar servicios comunes. Registrar cambios, motivo, autor y aprobación en cada revisión.

## 5. Campos pendientes para el registro de activos de planta

Por cada TAG deberán completarse cantidad y unidad, fabricante, modelo, serie, capacidad nominal y operativa, potencia, materiales, dimensiones, ubicación, interfaces, criticidad, repuestos, plan de mantenimiento, condición, responsable, fecha de inspección, ficha OEM, plano asociado y evidencia. No asignar valores sin respaldo documental.

## 6. Validación documental

- 39 TAG FL únicos; 39 correspondencias T08 y 39 códigos de ficha requeridos.
- Distribución: 4 + 5 + 5 + 4 + 5 + 5 + 5 + 6 = 39.
- Los códigos de origen y ficha coinciden con la secuencia de cada TAG.
- La clasificación funcional es editorial y requiere aprobación técnica.
- No se certifica existencia física, cantidad de unidades, dimensionamiento ni estado de instalación.

## 7. Fuentes y control de revisión

| Fuente | Uso |
|---|---|
| `FL_ACT_R00.md` | Fuente primaria de los 39 TAG, nombres, origen y fichas |
| `FL_MASTER_001_R00.md` | Contexto tecnológico, arquitectura, reglas de gobernanza |

| Revisión | Cambio | Estado |
|---|---|---|
| R00 | Consolidación del inventario por tecnología y etapa, con clasificación funcional propuesta | Pendiente de aprobación |

## Anexo A. Transcripción íntegra del registro de origen

# Listado maestro de activos físicos | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

## FL-E01 — Recepción y alimentación

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E01-01 | Patio ROM | T08-E01-01 | FT-FL-E01-01 |
| FL-E01-02 | tolva | T08-E01-02 | FT-FL-E01-02 |
| FL-E01-03 | alimentador | T08-E01-03 | FT-FL-E01-03 |
| FL-E01-04 | báscula | T08-E01-04 | FT-FL-E01-04 |

## FL-E02 — Trituración y cribado

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E02-01 | Trituradora primaria | T08-E02-01 | FT-FL-E02-01 |
| FL-E02-02 | trituradora secundaria | T08-E02-02 | FT-FL-E02-02 |
| FL-E02-03 | criba | T08-E02-03 | FT-FL-E02-03 |
| FL-E02-04 | transportador | T08-E02-04 | FT-FL-E02-04 |
| FL-E02-05 | detector de metales | T08-E02-05 | FT-FL-E02-05 |

## FL-E03 — Molienda y clasificación

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E03-01 | Molino | T08-E03-01 | FT-FL-E03-01 |
| FL-E03-02 | hidrociclones | T08-E03-02 | FT-FL-E03-02 |
| FL-E03-03 | bomba de pulpa | T08-E03-03 | FT-FL-E03-03 |
| FL-E03-04 | sumidero | T08-E03-04 | FT-FL-E03-04 |
| FL-E03-05 | instrumentación de densidad | T08-E03-05 | FT-FL-E03-05 |

## FL-E04 — Acondicionamiento de pulpa

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E04-01 | Tanque agitado | T08-E04-01 | FT-FL-E04-01 |
| FL-E04-02 | bombas dosificadoras | T08-E04-02 | FT-FL-E04-02 |
| FL-E04-03 | instrumentos | T08-E04-03 | FT-FL-E04-03 |
| FL-E04-04 | contención | T08-E04-04 | FT-FL-E04-04 |

## FL-E05 — Flotación rougher–scavenger–cleaner

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E05-01 | Celdas rougher | T08-E05-01 | FT-FL-E05-01 |
| FL-E05-02 | celdas scavenger | T08-E05-02 | FT-FL-E05-02 |
| FL-E05-03 | celdas cleaner | T08-E05-03 | FT-FL-E05-03 |
| FL-E05-04 | soplador | T08-E05-04 | FT-FL-E05-04 |
| FL-E05-05 | bombas | T08-E05-05 | FT-FL-E05-05 |

## FL-E06 — Espesamiento, filtrado y despacho de concentrado

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E06-01 | Espesador | T08-E06-01 | FT-FL-E06-01 |
| FL-E06-02 | filtro prensa | T08-E06-02 | FT-FL-E06-02 |
| FL-E06-03 | tanque | T08-E06-03 | FT-FL-E06-03 |
| FL-E06-04 | báscula | T08-E06-04 | FT-FL-E06-04 |
| FL-E06-05 | almacén | T08-E06-05 | FT-FL-E06-05 |

## FL-E07 — Relaves y agua

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E07-01 | Espesador | T08-E07-01 | FT-FL-E07-01 |
| FL-E07-02 | filtro | T08-E07-02 | FT-FL-E07-02 |
| FL-E07-03 | bombas | T08-E07-03 | FT-FL-E07-03 |
| FL-E07-04 | tanque de agua recuperada | T08-E07-04 | FT-FL-E07-04 |
| FL-E07-05 | instalación de relaves | T08-E07-05 | FT-FL-E07-05 |

## FL-E08 — Servicios transversales

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E08-01 | Subestación | T08-E08-01 | FT-FL-E08-01 |
| FL-E08-02 | MCC | T08-E08-02 | FT-FL-E08-02 |
| FL-E08-03 | PLC/SCADA | T08-E08-03 | FT-FL-E08-03 |
| FL-E08-04 | laboratorio | T08-E08-04 | FT-FL-E08-04 |
| FL-E08-05 | taller | T08-E08-05 | FT-FL-E08-05 |
| FL-E08-06 | sistemas de emergencia | T08-E08-06 | FT-FL-E08-06 |

