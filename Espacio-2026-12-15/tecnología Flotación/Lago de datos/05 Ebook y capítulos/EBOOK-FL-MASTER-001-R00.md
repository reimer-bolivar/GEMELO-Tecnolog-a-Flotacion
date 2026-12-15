---
title: "Ebook técnico — Tecnología de Flotación para plantas de oro"
subtitle: "Ingeniería conceptual, activos y ecosistema tecnológico OroTech"
document_id: EBOOK-FL-MASTER-001-R00
source_edition: EBOOK-FL-001-R00
revision: R00
language: es
date: 2026-12-14
status: "Ingeniería conceptual; pendiente de aprobación; no apto para construcción"
---

# Ebook técnico — Tecnología de Flotación para plantas de oro

**Documento maestro:** EBOOK-FL-MASTER-001-R00  
**Edición base:** EBOOK-FL-001-R00  
**Tecnología:** FL / T08  
**Capacidad conceptual:** 500 t/d de sólidos secos  
**Fecha:** 14 de diciembre de 2026

> Documento consolidado para consulta y edición. No constituye ingeniería aprobada ni garantía de desempeño.

<a id="gobernanza"></a>
## 1. Gobernanza documental

- [Carpeta oficial Tecnología Flotación](https://chatgpt.com/library/d/6b1af98d41308191b4b5d4a87972fd37).
- [Lago de datos](https://chatgpt.com/library/d/6b205176d07c819184f66e5eada81aa6).
- Preservar los originales, conservar la codificación FL/T08, identificar fuente, revisión y estado de aprobación. Registrar discrepancias sin modificar los documentos originales. Las fuentes externas requieren validación antes de utilizarse como base de diseño.

## 2. Estructura del Lago de datos

| Subcarpeta | Función |
|---|---|
| [00 Gobernanza](https://chatgpt.com/library/d/6b2051775cc081919aec1cecd667061c) | Reglas y control documental |
| [01 Inventario e índice](https://chatgpt.com/library/d/6b205178cc108191aa1090fff270f771) | Inventario maestro e índice general |
| [02 Fuentes documentales](https://chatgpt.com/library/d/6b205179ea208191b7a94a81a6bdd8f8) | Documentación técnica de respaldo |
| [03 URL y referencias](https://chatgpt.com/library/d/6b20517a8d5081918e3228180dc31d61) | Bibliografía y enlaces |
| [04 Imágenes](https://chatgpt.com/library/d/6b20517c00c881919cf55b62c2fdcd0d) | Infografías y material gráfico |
| [05 Ebook y capítulos](https://chatgpt.com/library/d/6b20517d096481918c08b509c951a1c0) | Manuscrito y versiones |
| [06 Registro del chat](https://chatgpt.com/library/d/6b20517e09548191ae8ef2e6184ea3c4) | Instrucciones y decisiones |
| [07 Validación](https://chatgpt.com/library/d/6b20517edbb88191b2baeceab0873d0e) | Revisiones y control de calidad |

## 3. Dimensión documental

| Indicador | Cantidad |
|---|---:|
| Etapas tecnológicas | 8 |
| Activos TAG | 39 |
| Registros de infografías | 79 |
| Registros de planos | 150 |
| Registros de balances | 40 |
| Registros de laboratorio | 25 |
| Total de posiciones de los cinco registros | 333 |

Los 333 registros no equivalen a equipos instalados, archivos físicos ni entregables aprobados. El inventario de origen comprende 50 archivos, incluidas 34 imágenes. Cinco imágenes fueron seleccionadas para la edición ilustrada.

## 4. Índice navegable

| Sección | Denominación | Activos |
|---|---|---:|
| [Introducción](#intro) | Fundamentos y arquitectura | — |
| [FL-E01](#fl-e01) | Recepción y alimentación | 4 |
| [FL-E02](#fl-e02) | Trituración y cribado | 5 |
| [FL-E03](#fl-e03) | Molienda y clasificación | 5 |
| [FL-E04](#fl-e04) | Acondicionamiento de pulpa | 4 |
| [FL-E05](#fl-e05) | Flotación rougher–scavenger–cleaner | 5 |
| [FL-E06](#fl-e06) | Espesamiento, filtrado y despacho de concentrado | 5 |
| [FL-E07](#fl-e07) | Relaves y recuperación de agua | 5 |
| [FL-E08](#fl-e08) | Servicios transversales | 6 |
| [Complementario](#orotech) | Integración digital OroTech | — |
| [Nota técnica](#balance) | Verificación metalúrgica | — |
| Total | | 39 |

**Anexos:** [ACT (39)](#anexo-1) · [INF (79)](#anexo-2) · [PL (150)](#anexo-3) · [BAL (40)](#anexo-4) · [LAB (25)](#anexo-5) · [Referencias URL](#urls) · [Inventario de fuentes](#inventario) · [Validación y registro](#validacion).

## 5. Arquitectura funcional

```mermaid
flowchart TD
 A[FL-E01 Recepción] --> B[FL-E02 Trituración y cribado]
 B --> C[FL-E03 Molienda y clasificación]
 C --> D[FL-E04 Acondicionamiento]
 D --> E[FL-E05 Rougher]
 E -->|Concentrado| F[Cleaner]
 E -->|Colas| G[Scavenger]
 F --> H[FL-E06 Espesamiento y filtrado]
 H --> I[Concentrado Au/Ag]
 G --> J[FL-E07 Relaves y agua]
 F -. Retorno por validar .-> E
 G -. Retorno por validar .-> E
 K[FL-E08 Servicios transversales] -.-> E
```

Diagrama conceptual, no PFD aprobado. Los puntos de retorno deberán definirse mediante pruebas metalúrgicas. Para lectores sin Mermaid, la descripción textual se encuentra en la introducción.

## 6. Entregables de referencia

La edición EPUB, el manuscrito original y el paquete de fuentes editables se encuentran en [05 Ebook y capítulos](https://chatgpt.com/library/d/6b20517d096481918c08b509c951a1c0). Las cinco imágenes seleccionadas están en [04 Imágenes](https://chatgpt.com/library/d/6b20517c00c881919cf55b62c2fdcd0d). Las rutas relativas `images/` conservan compatibilidad con el paquete ZIP original cuando el Markdown se coloca junto a dicha carpeta. Este archivo Markdown no incorpora binarios de imágenes.

---

<a id="intro"></a>
# Introducción — Fundamentos y arquitectura

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

## Alcance y marco doctoral
Base: inventario T08 del proyecto y lámina solución 1 aportada. La pregunta es cómo la mineralogía, liberación y arquitectura rougher–scavenger–cleaner afectan la relación ley-recuperación, agua, energía y valor neto del concentrado. Hipótesis contrastable: la optimización por dominios supera un esquema uniforme. Diseño: campañas por dominio, ensayos de flotación batch y ciclo cerrado, replicación, balances reconciliados, análisis de sensibilidad y evaluación económica con términos comerciales reales. No hay resultados experimentales.

## Arquitectura
ROM → trituración/cribado → molienda/clasificación → acondicionamiento → rougher. Concentrado rougher → cleaner → espesamiento/filtrado/despacho. Cola rougher → scavenger → relave final; retornos de cleaner y scavenger a puntos que deben validarse. Relaves → acondicionamiento y recuperación de agua. Servicios a todas las áreas. Producto: concentrado Au/Ag, no doré.

## Auditoría de la lámina
La lámina solución 1 muestra 500 t/d a 2 g/t (1 kg Au/d, no 1.000 kg/d). Su concentrado de 12,5 t/d a 80 g/t contiene ya 1 kg/d, incompatible con colas de 487,5 t/d a 0,03 g/t sin corregir el balance. El caso de 5 g/t del catálogo se usa únicamente como escenario ilustrativo. La lámina distingue Cleaner I/II; el inventario T08 agrupa celdas cleaner en una sola posición documental, sin fijar cantidad.

## Gobernanza
FL-E## identifica etapa; FL-E##-## activo; FT- ficha; INF, PL, BAL y LAB registros. Conservar origen T08. No duplicar activos compartidos; revisión R00 propuesta, responsable y aprobación pendientes. Los registros son listas, no dibujos ni fichas OEM certificadas.

## Índice de capítulos
- FL-E01 — Recepción y alimentación — 4 activos
- FL-E02 — Trituración y cribado — 5 activos
- FL-E03 — Molienda y clasificación — 5 activos
- FL-E04 — Acondicionamiento de pulpa — 4 activos
- FL-E05 — Flotación rougher–scavenger–cleaner — 5 activos
- FL-E06 — Espesamiento, filtrado y despacho de concentrado — 5 activos
- FL-E07 — Relaves y agua — 5 activos
- FL-E08 — Servicios transversales — 6 activos

## Registros maestros
- INF: 79 registros
- PL: 150 registros
- ACT: 39 registros
- BAL: 40 registros
- LAB: 25 registros

## Referencias y marco normativo
- [Metso, evaluación de flotación](https://www.metso.com/portfolio/flotation-process-assessment/) y [auditoría de flotación](https://www.metso.com/insights/blog/mining-and-metals/flotation-process-audit-and-bottleneck-identification/): relación molienda, muestreo y desempeño.
- [Diagnosis and Optimization of Gold Ore Flotation Circuit via Linear Circuit Analysis and Mass Balance Simulation](https://www.mdpi.com/2075-163X/11/10/1065): caso publicado de circuito aurífero, no parámetros transferibles.
- [Towards Representative Metallurgical Sampling and Gold Recovery Testwork Programmes](https://www.mdpi.com/2075-163x/8/5/193): representatividad y QA/QC.
- [GISTM](https://globaltailingsreview.org/global-industry-standard/): gestión de relaves.
- Referencias candidatas heredadas: ISO 9001, 14001, 45001, 55001, ISO/IEC 17025, IEC 61511 y 62443 cuando procedan. Verificar edición, jurisdicción y aplicabilidad. Proveedores candidatos heredados: Jinpeng, Xinhai, Metso; fichas y manuales OEM pendientes.


![Visión tecnológica de la planta (fuente: INF-FL-TECNOLOGIA-R00.png).](images/INF-FL-TECNOLOGIA-R00.png)

<a id="fl-e01"></a>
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
Consultar infografías (véanse anexos) y planos (véanse anexos) por código de etapa.

## Referencias y marco normativo
- [Metso, evaluación de flotación](https://www.metso.com/portfolio/flotation-process-assessment/) y [auditoría de flotación](https://www.metso.com/insights/blog/mining-and-metals/flotation-process-audit-and-bottleneck-identification/): relación molienda, muestreo y desempeño.
- [Diagnosis and Optimization of Gold Ore Flotation Circuit via Linear Circuit Analysis and Mass Balance Simulation](https://www.mdpi.com/2075-163X/11/10/1065): caso publicado de circuito aurífero, no parámetros transferibles.
- [Towards Representative Metallurgical Sampling and Gold Recovery Testwork Programmes](https://www.mdpi.com/2075-163x/8/5/193): representatividad y QA/QC.
- [GISTM](https://globaltailingsreview.org/global-industry-standard/): gestión de relaves.
- Referencias candidatas heredadas: ISO 9001, 14001, 45001, 55001, ISO/IEC 17025, IEC 61511 y 62443 cuando procedan. Verificar edición, jurisdicción y aplicabilidad. Proveedores candidatos heredados: Jinpeng, Xinhai, Metso; fichas y manuales OEM pendientes.

## Antecedente documental T08 (texto original)
### T08-E01 — Recepción y alimentación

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


<a id="fl-e02"></a>
# Capítulo 02 — Trituración y cribado | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

## Objetivo y principio
Reducción de tamaño y clasificación; el sobretamaño retorna al circuito, no es pérdida final.

## Interfaces
Mineral dosificado → triturado y retorno de sobretamaño.

## Selección y diseño experimental
Competencia, abrasividad, tamaño máximo, distribución del producto. Comparar dominios con replicación; cuantificar incertidumbre y evitar extrapolar ensayos sin validación.

## Instrumentación y control
Potencia, estado de criba, detector de metales. Definir rangos y alarmas en ingeniería de detalle.

## Mantenimiento y seguridad
Bloqueo de energías, desgaste de mandíbulas y mallas, polvo. Revisión de riesgos y procedimientos autorizados.

## FL-E02 — Trituración y cribado

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E02-01 | Trituradora primaria | T08-E02-01 | FT-FL-E02-01 |
| FL-E02-02 | trituradora secundaria | T08-E02-02 | FT-FL-E02-02 |
| FL-E02-03 | criba | T08-E02-03 | FT-FL-E02-03 |
| FL-E02-04 | transportador | T08-E02-04 | FT-FL-E02-04 |
| FL-E02-05 | detector de metales | T08-E02-05 | FT-FL-E02-05 |

## Fichas técnicas
Solicitar fabricante, modelo, capacidad, materiales, potencia, dimensiones, conexiones, manual IOM, repuestos, GA y FAT/SAT. Los TAG FL son posiciones documentales, no cantidades instaladas.

## FL-E02 — Trituración y cribado

- `BAL-FL-E02-01` — Masa seca y húmeda; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E02-02` — Inventario y flujo de Au/Ag; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E02-03` — Agua y recirculaciones; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E02-04` — Carga circulante de trituración; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E02-05` — Distribución granulométrica y rendimiento; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

## FL-E02 — Trituración y cribado

- `LAB-FL-E02-01` — Alimentación y producto: granulometría, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E02-02` — Retorno de criba: granulometría y masa. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

## Registros vinculados
Consultar infografías (véanse anexos) y planos (véanse anexos) por código de etapa.

## Referencias y marco normativo
- [Metso, evaluación de flotación](https://www.metso.com/portfolio/flotation-process-assessment/) y [auditoría de flotación](https://www.metso.com/insights/blog/mining-and-metals/flotation-process-audit-and-bottleneck-identification/): relación molienda, muestreo y desempeño.
- [Diagnosis and Optimization of Gold Ore Flotation Circuit via Linear Circuit Analysis and Mass Balance Simulation](https://www.mdpi.com/2075-163X/11/10/1065): caso publicado de circuito aurífero, no parámetros transferibles.
- [Towards Representative Metallurgical Sampling and Gold Recovery Testwork Programmes](https://www.mdpi.com/2075-163x/8/5/193): representatividad y QA/QC.
- [GISTM](https://globaltailingsreview.org/global-industry-standard/): gestión de relaves.
- Referencias candidatas heredadas: ISO 9001, 14001, 45001, 55001, ISO/IEC 17025, IEC 61511 y 62443 cuando procedan. Verificar edición, jurisdicción y aplicabilidad. Proveedores candidatos heredados: Jinpeng, Xinhai, Metso; fichas y manuales OEM pendientes.

## Antecedente documental T08 (texto original)
### T08-E02 — Trituración y cribado

Tecnología: Flotación. Estado: propuesta conceptual.

## Función y criterio de selección
Distribución granulométrica, abrasividad y disponibilidad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

## Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Molienda y clasificación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

## Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T08-E02-01 | Trituradora primaria | FT-T08-E02-01 | Solicitar al OEM |
| T08-E02-02 | trituradora secundaria | FT-T08-E02-02 | Solicitar al OEM |
| T08-E02-03 | criba | FT-T08-E02-03 | Solicitar al OEM |
| T08-E02-04 | transportador | FT-T08-E02-04 | Solicitar al OEM |
| T08-E02-05 | detector de metales | FT-T08-E02-05 | Solicitar al OEM |

## Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

## Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

## Listado de infografías (solo títulos)
- INF-T08-E02-01 — Diagrama funcional de trituración y cribado
- INF-T08-E02-02 — Inventario y ubicación de activos
- INF-T08-E02-03 — Interfaces y controles críticos

## Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.


<a id="fl-e03"></a>
# Capítulo 03 — Molienda y clasificación | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

## Objetivo y principio
Liberación mineralógica mediante molienda y clasificación; evaluar recuperación frente a energía y generación de finos.

## Interfaces
Triturado y agua → rebose de clasificación; retorno interno de gruesos.

## Selección y diseño experimental
P80, liberación de oro y sulfuros, dureza, viscosidad. Comparar dominios con replicación; cuantificar incertidumbre y evitar extrapolar ensayos sin validación.

## Instrumentación y control
Densidad, caudal, potencia, presión de clasificación. Definir rangos y alarmas en ingeniería de detalle.

## Mantenimiento y seguridad
Revestimientos, bombas, aislamiento y derrames. Revisión de riesgos y procedimientos autorizados.

## FL-E03 — Molienda y clasificación

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E03-01 | Molino | T08-E03-01 | FT-FL-E03-01 |
| FL-E03-02 | hidrociclones | T08-E03-02 | FT-FL-E03-02 |
| FL-E03-03 | bomba de pulpa | T08-E03-03 | FT-FL-E03-03 |
| FL-E03-04 | sumidero | T08-E03-04 | FT-FL-E03-04 |
| FL-E03-05 | instrumentación de densidad | T08-E03-05 | FT-FL-E03-05 |

## Fichas técnicas
Solicitar fabricante, modelo, capacidad, materiales, potencia, dimensiones, conexiones, manual IOM, repuestos, GA y FAT/SAT. Los TAG FL son posiciones documentales, no cantidades instaladas.

## FL-E03 — Molienda y clasificación

- `BAL-FL-E03-01` — Masa seca y húmeda; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E03-02` — Inventario y flujo de Au/Ag; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E03-03` — Agua y recirculaciones; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E03-04` — Carga circulante y partición granulométrica; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E03-05` — Energía específica y liberación; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

## FL-E03 — Molienda y clasificación

- `LAB-FL-E03-01` — Alimentación de molino: granulometría y Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E03-02` — Rebose y descarga de ciclón: granulometría, sólidos y Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E03-03` — Muestra mineralógica por fracciones. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

## Registros vinculados
Consultar infografías (véanse anexos) y planos (véanse anexos) por código de etapa.

## Referencias y marco normativo
- [Metso, evaluación de flotación](https://www.metso.com/portfolio/flotation-process-assessment/) y [auditoría de flotación](https://www.metso.com/insights/blog/mining-and-metals/flotation-process-audit-and-bottleneck-identification/): relación molienda, muestreo y desempeño.
- [Diagnosis and Optimization of Gold Ore Flotation Circuit via Linear Circuit Analysis and Mass Balance Simulation](https://www.mdpi.com/2075-163X/11/10/1065): caso publicado de circuito aurífero, no parámetros transferibles.
- [Towards Representative Metallurgical Sampling and Gold Recovery Testwork Programmes](https://www.mdpi.com/2075-163x/8/5/193): representatividad y QA/QC.
- [GISTM](https://globaltailingsreview.org/global-industry-standard/): gestión de relaves.
- Referencias candidatas heredadas: ISO 9001, 14001, 45001, 55001, ISO/IEC 17025, IEC 61511 y 62443 cuando procedan. Verificar edición, jurisdicción y aplicabilidad. Proveedores candidatos heredados: Jinpeng, Xinhai, Metso; fichas y manuales OEM pendientes.

## Antecedente documental T08 (texto original)
### T08-E03 — Molienda y clasificación

Tecnología: Flotación. Estado: propuesta conceptual.

## Función y criterio de selección
Liberación, índice Bond, carga circulante y energía específica. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

## Interfaces
Entrada: Trituración y cribado. Salida principal conceptual: Acondicionamiento de pulpa. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

## Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T08-E03-01 | Molino | FT-T08-E03-01 | Solicitar al OEM |
| T08-E03-02 | hidrociclones | FT-T08-E03-02 | Solicitar al OEM |
| T08-E03-03 | bomba de pulpa | FT-T08-E03-03 | Solicitar al OEM |
| T08-E03-04 | sumidero | FT-T08-E03-04 | Solicitar al OEM |
| T08-E03-05 | instrumentación de densidad | FT-T08-E03-05 | Solicitar al OEM |

## Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

## Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

## Listado de infografías (solo títulos)
- INF-T08-E03-01 — Diagrama funcional de molienda y clasificación
- INF-T08-E03-02 — Inventario y ubicación de activos
- INF-T08-E03-03 — Interfaces y controles críticos

## Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.


<a id="fl-e04"></a>
# Capítulo 04 — Acondicionamiento de pulpa | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

## Objetivo y principio
Preparar propiedades de superficie y dispersión de pulpa para separación selectiva; selección de reactivos mediante ensayos autorizados.

## Interfaces
Pulpa clasificada, agua e insumos → pulpa acondicionada.

## Selección y diseño experimental
Mineralogía, química del agua, consumo específico, compatibilidad de insumos. Comparar dominios con replicación; cuantificar incertidumbre y evitar extrapolar ensayos sin validación.

## Instrumentación y control
Nivel, densidad, pH, caudal y registro de dosificación. Definir rangos y alarmas en ingeniería de detalle.

## Mantenimiento y seguridad
Contención, ventilación, SDS y segregación de insumos. Revisión de riesgos y procedimientos autorizados.

## FL-E04 — Acondicionamiento de pulpa

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E04-01 | Tanque agitado | T08-E04-01 | FT-FL-E04-01 |
| FL-E04-02 | bombas dosificadoras | T08-E04-02 | FT-FL-E04-02 |
| FL-E04-03 | instrumentos | T08-E04-03 | FT-FL-E04-03 |
| FL-E04-04 | contención | T08-E04-04 | FT-FL-E04-04 |

## Fichas técnicas
Solicitar fabricante, modelo, capacidad, materiales, potencia, dimensiones, conexiones, manual IOM, repuestos, GA y FAT/SAT. Los TAG FL son posiciones documentales, no cantidades instaladas.

## FL-E04 — Acondicionamiento de pulpa

- `BAL-FL-E04-01` — Masa seca y húmeda; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E04-02` — Inventario y flujo de Au/Ag; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E04-03` — Agua y recirculaciones; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E04-04` — Inventario y consumo de insumos; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E04-05` — Balance de agua de acondicionamiento; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

## FL-E04 — Acondicionamiento de pulpa

- `LAB-FL-E04-01` — Pulpa entrada/salida: sólidos, pH, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E04-02` — Agua de proceso: química y especies relevantes. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

## Registros vinculados
Consultar infografías (véanse anexos) y planos (véanse anexos) por código de etapa.

## Referencias y marco normativo
- [Metso, evaluación de flotación](https://www.metso.com/portfolio/flotation-process-assessment/) y [auditoría de flotación](https://www.metso.com/insights/blog/mining-and-metals/flotation-process-audit-and-bottleneck-identification/): relación molienda, muestreo y desempeño.
- [Diagnosis and Optimization of Gold Ore Flotation Circuit via Linear Circuit Analysis and Mass Balance Simulation](https://www.mdpi.com/2075-163X/11/10/1065): caso publicado de circuito aurífero, no parámetros transferibles.
- [Towards Representative Metallurgical Sampling and Gold Recovery Testwork Programmes](https://www.mdpi.com/2075-163x/8/5/193): representatividad y QA/QC.
- [GISTM](https://globaltailingsreview.org/global-industry-standard/): gestión de relaves.
- Referencias candidatas heredadas: ISO 9001, 14001, 45001, 55001, ISO/IEC 17025, IEC 61511 y 62443 cuando procedan. Verificar edición, jurisdicción y aplicabilidad. Proveedores candidatos heredados: Jinpeng, Xinhai, Metso; fichas y manuales OEM pendientes.

## Antecedente documental T08 (texto original)
### T08-E04 — Acondicionamiento de pulpa

Tecnología: Flotación. Estado: propuesta conceptual.

## Función y criterio de selección
Compatibilidad mineralógica y química validada por laboratorio. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

## Interfaces
Entrada: Molienda y clasificación. Salida principal conceptual: Flotación rougher–scavenger–cleaner. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

## Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T08-E04-01 | Tanque agitado | FT-T08-E04-01 | Solicitar al OEM |
| T08-E04-02 | bombas dosificadoras | FT-T08-E04-02 | Solicitar al OEM |
| T08-E04-03 | instrumentos | FT-T08-E04-03 | Solicitar al OEM |
| T08-E04-04 | contención | FT-T08-E04-04 | Solicitar al OEM |

## Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

## Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

## Listado de infografías (solo títulos)
- INF-T08-E04-01 — Diagrama funcional de acondicionamiento de pulpa
- INF-T08-E04-02 — Inventario y ubicación de activos
- INF-T08-E04-03 — Interfaces y controles críticos

## Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.


<a id="fl-e05"></a>
# Capítulo 05 — Flotación rougher–scavenger–cleaner | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

## Objetivo y principio
Separación por adhesión selectiva a burbujas. Rougher prioriza captura, scavenger recupera remanentes, cleaner mejora ley. Retornos se definen mediante ensayos de ciclo cerrado.

## Interfaces
Pulpa acondicionada y aire → concentrado final y colas; retornos internos.

## Selección y diseño experimental
Cinética, recuperación, ley, rendimiento másico, selectividad y mineralogía. Comparar dominios con replicación; cuantificar incertidumbre y evitar extrapolar ensayos sin validación.

## Instrumentación y control
Caudal de aire, nivel de pulpa, espuma, densidad y estado de bombas. Definir rangos y alarmas en ingeniería de detalle.

## Mantenimiento y seguridad
Inspección de mecanismos, sopladores y canaletas; guardas y plataformas. Revisión de riesgos y procedimientos autorizados.

## FL-E05 — Flotación rougher–scavenger–cleaner

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E05-01 | Celdas rougher | T08-E05-01 | FT-FL-E05-01 |
| FL-E05-02 | celdas scavenger | T08-E05-02 | FT-FL-E05-02 |
| FL-E05-03 | celdas cleaner | T08-E05-03 | FT-FL-E05-03 |
| FL-E05-04 | soplador | T08-E05-04 | FT-FL-E05-04 |
| FL-E05-05 | bombas | T08-E05-05 | FT-FL-E05-05 |

## Fichas técnicas
Solicitar fabricante, modelo, capacidad, materiales, potencia, dimensiones, conexiones, manual IOM, repuestos, GA y FAT/SAT. Los TAG FL son posiciones documentales, no cantidades instaladas.

## FL-E05 — Flotación rougher–scavenger–cleaner

- `BAL-FL-E05-01` — Masa seca y húmeda; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E05-02` — Inventario y flujo de Au/Ag; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E05-03` — Agua y recirculaciones; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E05-04` — Recuperación y rendimiento rougher/scavenger/cleaner; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E05-05` — Carga de retornos y recuperación global reconciliada; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

## FL-E05 — Flotación rougher–scavenger–cleaner

- `LAB-FL-E05-01` — Alimentación rougher: sólidos, Au/Ag, mineralogía. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-02` — Concentrado y cola rougher: masa, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-03` — Concentrado y cola scavenger: masa, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-04` — Concentrado y cola cleaner: masa, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-05` — Concentrado final y relave final: ley y humedad/sólidos. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-06` — Ensayos cinéticos y de ciclo cerrado: curva ley-recuperación. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

## Registros vinculados
Consultar infografías (véanse anexos) y planos (véanse anexos) por código de etapa.

## Referencias y marco normativo
- [Metso, evaluación de flotación](https://www.metso.com/portfolio/flotation-process-assessment/) y [auditoría de flotación](https://www.metso.com/insights/blog/mining-and-metals/flotation-process-audit-and-bottleneck-identification/): relación molienda, muestreo y desempeño.
- [Diagnosis and Optimization of Gold Ore Flotation Circuit via Linear Circuit Analysis and Mass Balance Simulation](https://www.mdpi.com/2075-163X/11/10/1065): caso publicado de circuito aurífero, no parámetros transferibles.
- [Towards Representative Metallurgical Sampling and Gold Recovery Testwork Programmes](https://www.mdpi.com/2075-163x/8/5/193): representatividad y QA/QC.
- [GISTM](https://globaltailingsreview.org/global-industry-standard/): gestión de relaves.
- Referencias candidatas heredadas: ISO 9001, 14001, 45001, 55001, ISO/IEC 17025, IEC 61511 y 62443 cuando procedan. Verificar edición, jurisdicción y aplicabilidad. Proveedores candidatos heredados: Jinpeng, Xinhai, Metso; fichas y manuales OEM pendientes.

## Antecedente documental T08 (texto original)
### T08-E05 — Flotación rougher–scavenger–cleaner

Tecnología: Flotación. Estado: propuesta conceptual.

## Función y criterio de selección
Cinética, selectividad, recuperación y ley de concentrado. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

## Interfaces
Entrada: Acondicionamiento de pulpa. Salida principal conceptual: Espesamiento, filtrado y despacho de concentrado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

## Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T08-E05-01 | Celdas rougher | FT-T08-E05-01 | Solicitar al OEM |
| T08-E05-02 | celdas scavenger | FT-T08-E05-02 | Solicitar al OEM |
| T08-E05-03 | celdas cleaner | FT-T08-E05-03 | Solicitar al OEM |
| T08-E05-04 | soplador | FT-T08-E05-04 | Solicitar al OEM |
| T08-E05-05 | bombas | FT-T08-E05-05 | Solicitar al OEM |

## Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

## Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

## Listado de infografías (solo títulos)
- INF-T08-E05-01 — Diagrama funcional de flotación rougher–scavenger–cleaner
- INF-T08-E05-02 — Inventario y ubicación de activos
- INF-T08-E05-03 — Interfaces y controles críticos

## Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.


<a id="fl-e06"></a>
# Capítulo 06 — Espesamiento, filtrado y despacho de concentrado | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

## Objetivo y principio
Separación sólido-líquido y control de humedad comercial; el concentrado no equivale a doré.

## Interfaces
Concentrado húmedo → torta, filtrado y despacho.

## Selección y diseño experimental
Sedimentación, filtrabilidad, humedad, impurezas y condiciones de venta. Comparar dominios con replicación; cuantificar incertidumbre y evitar extrapolar ensayos sin validación.

## Instrumentación y control
Nivel, turbidez, presión diferencial, pesaje. Definir rangos y alarmas en ingeniería de detalle.

## Mantenimiento y seguridad
Aislamiento de equipos, partes móviles, polvo y custodia. Revisión de riesgos y procedimientos autorizados.

## FL-E06 — Espesamiento, filtrado y despacho de concentrado

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E06-01 | Espesador | T08-E06-01 | FT-FL-E06-01 |
| FL-E06-02 | filtro prensa | T08-E06-02 | FT-FL-E06-02 |
| FL-E06-03 | tanque | T08-E06-03 | FT-FL-E06-03 |
| FL-E06-04 | báscula | T08-E06-04 | FT-FL-E06-04 |
| FL-E06-05 | almacén | T08-E06-05 | FT-FL-E06-05 |

## Fichas técnicas
Solicitar fabricante, modelo, capacidad, materiales, potencia, dimensiones, conexiones, manual IOM, repuestos, GA y FAT/SAT. Los TAG FL son posiciones documentales, no cantidades instaladas.

## FL-E06 — Espesamiento, filtrado y despacho de concentrado

- `BAL-FL-E06-01` — Masa seca y húmeda; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E06-02` — Inventario y flujo de Au/Ag; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E06-03` — Agua y recirculaciones; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E06-04` — Pérdidas metálicas en rebose y filtrado; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E06-05` — Masa seca comercial y conciliación de despacho; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

## FL-E06 — Espesamiento, filtrado y despacho de concentrado

- `LAB-FL-E06-01` — Concentrado antes de espesamiento: Au/Ag y sólidos. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E06-02` — Torta por lote: humedad, Au/Ag e impurezas. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E06-03` — Rebose y filtrado: sólidos y Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

## Registros vinculados
Consultar infografías (véanse anexos) y planos (véanse anexos) por código de etapa.

## Referencias y marco normativo
- [Metso, evaluación de flotación](https://www.metso.com/portfolio/flotation-process-assessment/) y [auditoría de flotación](https://www.metso.com/insights/blog/mining-and-metals/flotation-process-audit-and-bottleneck-identification/): relación molienda, muestreo y desempeño.
- [Diagnosis and Optimization of Gold Ore Flotation Circuit via Linear Circuit Analysis and Mass Balance Simulation](https://www.mdpi.com/2075-163X/11/10/1065): caso publicado de circuito aurífero, no parámetros transferibles.
- [Towards Representative Metallurgical Sampling and Gold Recovery Testwork Programmes](https://www.mdpi.com/2075-163x/8/5/193): representatividad y QA/QC.
- [GISTM](https://globaltailingsreview.org/global-industry-standard/): gestión de relaves.
- Referencias candidatas heredadas: ISO 9001, 14001, 45001, 55001, ISO/IEC 17025, IEC 61511 y 62443 cuando procedan. Verificar edición, jurisdicción y aplicabilidad. Proveedores candidatos heredados: Jinpeng, Xinhai, Metso; fichas y manuales OEM pendientes.

## Antecedente documental T08 (texto original)
### T08-E06 — Espesamiento, filtrado y despacho de concentrado

Tecnología: Flotación. Estado: propuesta conceptual.

## Función y criterio de selección
Humedad de producto, pérdidas y términos comerciales. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

## Interfaces
Entrada: Flotación rougher–scavenger–cleaner. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

## Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T08-E06-01 | Espesador | FT-T08-E06-01 | Solicitar al OEM |
| T08-E06-02 | filtro prensa | FT-T08-E06-02 | Solicitar al OEM |
| T08-E06-03 | tanque | FT-T08-E06-03 | Solicitar al OEM |
| T08-E06-04 | báscula | FT-T08-E06-04 | Solicitar al OEM |
| T08-E06-05 | almacén | FT-T08-E06-05 | Solicitar al OEM |

## Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

## Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

## Listado de infografías (solo títulos)
- INF-T08-E06-01 — Diagrama funcional de espesamiento, filtrado y despacho de concentrado
- INF-T08-E06-02 — Inventario y ubicación de activos
- INF-T08-E06-03 — Interfaces y controles críticos

## Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.


<a id="fl-e07"></a>
# Capítulo 07 — Relaves y agua | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

## Objetivo y principio
Gestión de relaves y recuperación de agua; selección de disposición a partir de geotecnia, geoquímica y permisos.

## Interfaces
Colas y retornos compatibles → relave acondicionado y agua recuperada.

## Selección y diseño experimental
Sedimentación, filtrabilidad, potencial de drenaje ácido, calidad del agua. Comparar dominios con replicación; cuantificar incertidumbre y evitar extrapolar ensayos sin validación.

## Instrumentación y control
Caudal, densidad, turbidez, nivel y monitoreo de instalación. Definir rangos y alarmas en ingeniería de detalle.

## Mantenimiento y seguridad
Estabilidad, inspecciones, contingencias y control de exposición. Revisión de riesgos y procedimientos autorizados.

## FL-E07 — Relaves y agua

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E07-01 | Espesador | T08-E07-01 | FT-FL-E07-01 |
| FL-E07-02 | filtro | T08-E07-02 | FT-FL-E07-02 |
| FL-E07-03 | bombas | T08-E07-03 | FT-FL-E07-03 |
| FL-E07-04 | tanque de agua recuperada | T08-E07-04 | FT-FL-E07-04 |
| FL-E07-05 | instalación de relaves | T08-E07-05 | FT-FL-E07-05 |

## Fichas técnicas
Solicitar fabricante, modelo, capacidad, materiales, potencia, dimensiones, conexiones, manual IOM, repuestos, GA y FAT/SAT. Los TAG FL son posiciones documentales, no cantidades instaladas.

## FL-E07 — Relaves y agua

- `BAL-FL-E07-01` — Masa seca y húmeda; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E07-02` — Inventario y flujo de Au/Ag; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E07-03` — Agua y recirculaciones; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E07-04` — Balance de agua y recuperación de agua; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E07-05` — Inventario de relaves y pérdidas de Au/Ag; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

## FL-E07 — Relaves y agua

- `LAB-FL-E07-01` — Relave final: Au/Ag, sólidos, mineralogía. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E07-02` — Agua recuperada: calidad y sólidos. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E07-03` — Relave para caracterización geoquímica y geotécnica. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E07-04` — Descargas autorizadas: parámetros según permiso. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

## Registros vinculados
Consultar infografías (véanse anexos) y planos (véanse anexos) por código de etapa.

## Referencias y marco normativo
- [Metso, evaluación de flotación](https://www.metso.com/portfolio/flotation-process-assessment/) y [auditoría de flotación](https://www.metso.com/insights/blog/mining-and-metals/flotation-process-audit-and-bottleneck-identification/): relación molienda, muestreo y desempeño.
- [Diagnosis and Optimization of Gold Ore Flotation Circuit via Linear Circuit Analysis and Mass Balance Simulation](https://www.mdpi.com/2075-163X/11/10/1065): caso publicado de circuito aurífero, no parámetros transferibles.
- [Towards Representative Metallurgical Sampling and Gold Recovery Testwork Programmes](https://www.mdpi.com/2075-163x/8/5/193): representatividad y QA/QC.
- [GISTM](https://globaltailingsreview.org/global-industry-standard/): gestión de relaves.
- Referencias candidatas heredadas: ISO 9001, 14001, 45001, 55001, ISO/IEC 17025, IEC 61511 y 62443 cuando procedan. Verificar edición, jurisdicción y aplicabilidad. Proveedores candidatos heredados: Jinpeng, Xinhai, Metso; fichas y manuales OEM pendientes.

## Antecedente documental T08 (texto original)
### T08-E07 — Relaves y agua

Tecnología: Flotación. Estado: propuesta conceptual.

## Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

## Interfaces
Entrada: Espesamiento, filtrado y despacho de concentrado. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

## Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T08-E07-01 | Espesador | FT-T08-E07-01 | Solicitar al OEM |
| T08-E07-02 | filtro | FT-T08-E07-02 | Solicitar al OEM |
| T08-E07-03 | bombas | FT-T08-E07-03 | Solicitar al OEM |
| T08-E07-04 | tanque de agua recuperada | FT-T08-E07-04 | Solicitar al OEM |
| T08-E07-05 | instalación de relaves | FT-T08-E07-05 | Solicitar al OEM |

## Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

## Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

## Listado de infografías (solo títulos)
- INF-T08-E07-01 — Diagrama funcional de relaves y agua
- INF-T08-E07-02 — Inventario y ubicación de activos
- INF-T08-E07-03 — Interfaces y controles críticos

## Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.


<a id="fl-e08"></a>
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
Consultar infografías (véanse anexos) y planos (véanse anexos) por código de etapa.

## Referencias y marco normativo
- [Metso, evaluación de flotación](https://www.metso.com/portfolio/flotation-process-assessment/) y [auditoría de flotación](https://www.metso.com/insights/blog/mining-and-metals/flotation-process-audit-and-bottleneck-identification/): relación molienda, muestreo y desempeño.
- [Diagnosis and Optimization of Gold Ore Flotation Circuit via Linear Circuit Analysis and Mass Balance Simulation](https://www.mdpi.com/2075-163X/11/10/1065): caso publicado de circuito aurífero, no parámetros transferibles.
- [Towards Representative Metallurgical Sampling and Gold Recovery Testwork Programmes](https://www.mdpi.com/2075-163x/8/5/193): representatividad y QA/QC.
- [GISTM](https://globaltailingsreview.org/global-industry-standard/): gestión de relaves.
- Referencias candidatas heredadas: ISO 9001, 14001, 45001, 55001, ISO/IEC 17025, IEC 61511 y 62443 cuando procedan. Verificar edición, jurisdicción y aplicabilidad. Proveedores candidatos heredados: Jinpeng, Xinhai, Metso; fichas y manuales OEM pendientes.

## Antecedente documental T08 (texto original)
### T08-E08 — Servicios transversales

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


<a id="orotech"></a>
# Capítulo complementario — Integración digital OroTech

La infografía maestra de la carpeta software ecosistema Marketplace presenta una propuesta de gestión tecnológica B2B: catálogo por etapa FL-E01 a FL-E08, perfiles de visitante, comprador, proveedor e ingeniero, gestión de solicitudes de cotización, WMS y arquitectura de software. Se trata de un diseño conceptual, no de un sistema desplegado. El TAG de activo vincula la información técnica con las fichas, los requisitos de compra, el mantenimiento y los registros de calidad. El WMS debe diferenciar existencias físicas, lotes, reservas y consumos; una ficha comercial no sustituye una especificación aprobada. Para validar la integración, se requiere comprobar los permisos por perfil, trazabilidad del dato, interfaces y pruebas de aceptación.

![Mapa del ecosistema (fuente: INF-ECO-FL-MASTER-001_R00.png).](images/INF-ECO-FL-MASTER-001_R00.png)

<a id="balance"></a>
# Nota de verificación metalúrgica

Para alimentación F, concentrado C y relave T (t/d secas), se exige F = C + T y F·f = C·c + T·t, con leyes en g/t. En la lámina heredada, 500 t/d a 2 g/t equivalen a 1.000 g/d de Au; 12,5 t/d a 80 g/t ya contienen 1.000 g/d. Si el relave de 487,5 t/d tiene 0,03 g/t, contiene 14,625 g/d adicionales. Manteniendo F, f, C y t, el concentrado reconciliado sería 78,83 g/t y la recuperación 98,5375 %. Es una reconciliación aritmética ilustrativa, no un rendimiento experimental ni una garantía de planta.

El proyecto debe validar mineralogía, liberación, reactivos, tiempos de residencia, agua, muestreo, ensayos de ciclo cerrado, seguridad, CAPEX/OPEX y condiciones de comercialización antes de emitir ingeniería de detalle. No apto para construcción.


<a id="anexo-1"></a>
# Anexo 1 — Listado maestro de activos físicos | FL | R00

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



![Material gráfico de referencia: INF-FL-ACT-MASTER-R00.png.](images/INF-FL-ACT-MASTER-R00.png)

<a id="anexo-2"></a>
# Anexo 2 — Listado maestro de infografías (solo títulos) | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

## FL-E01 — Recepción y alimentación

- `INF-FL-E01-01` — Layout funcional: Recepción y alimentación
- `INF-FL-E01-02` — Diagrama de interfaces: Recepción y alimentación
- `INF-FL-E01-03` — Inventario y ubicación de activos: Recepción y alimentación
- `INF-FL-E01-04` — Control y seguridad: Recepción y alimentación
- `INF-FL-E01-05` — Balance y puntos de muestreo: Recepción y alimentación
- `INF-A-FL-E01-01` — Infografía técnica de Patio ROM
- `INF-A-FL-E01-02` — Infografía técnica de tolva
- `INF-A-FL-E01-03` — Infografía técnica de alimentador
- `INF-A-FL-E01-04` — Infografía técnica de báscula

## FL-E02 — Trituración y cribado

- `INF-FL-E02-01` — Layout funcional: Trituración y cribado
- `INF-FL-E02-02` — Diagrama de interfaces: Trituración y cribado
- `INF-FL-E02-03` — Inventario y ubicación de activos: Trituración y cribado
- `INF-FL-E02-04` — Control y seguridad: Trituración y cribado
- `INF-FL-E02-05` — Balance y puntos de muestreo: Trituración y cribado
- `INF-A-FL-E02-01` — Infografía técnica de Trituradora primaria
- `INF-A-FL-E02-02` — Infografía técnica de trituradora secundaria
- `INF-A-FL-E02-03` — Infografía técnica de criba
- `INF-A-FL-E02-04` — Infografía técnica de transportador
- `INF-A-FL-E02-05` — Infografía técnica de detector de metales

## FL-E03 — Molienda y clasificación

- `INF-FL-E03-01` — Layout funcional: Molienda y clasificación
- `INF-FL-E03-02` — Diagrama de interfaces: Molienda y clasificación
- `INF-FL-E03-03` — Inventario y ubicación de activos: Molienda y clasificación
- `INF-FL-E03-04` — Control y seguridad: Molienda y clasificación
- `INF-FL-E03-05` — Balance y puntos de muestreo: Molienda y clasificación
- `INF-A-FL-E03-01` — Infografía técnica de Molino
- `INF-A-FL-E03-02` — Infografía técnica de hidrociclones
- `INF-A-FL-E03-03` — Infografía técnica de bomba de pulpa
- `INF-A-FL-E03-04` — Infografía técnica de sumidero
- `INF-A-FL-E03-05` — Infografía técnica de instrumentación de densidad

## FL-E04 — Acondicionamiento de pulpa

- `INF-FL-E04-01` — Layout funcional: Acondicionamiento de pulpa
- `INF-FL-E04-02` — Diagrama de interfaces: Acondicionamiento de pulpa
- `INF-FL-E04-03` — Inventario y ubicación de activos: Acondicionamiento de pulpa
- `INF-FL-E04-04` — Control y seguridad: Acondicionamiento de pulpa
- `INF-FL-E04-05` — Balance y puntos de muestreo: Acondicionamiento de pulpa
- `INF-A-FL-E04-01` — Infografía técnica de Tanque agitado
- `INF-A-FL-E04-02` — Infografía técnica de bombas dosificadoras
- `INF-A-FL-E04-03` — Infografía técnica de instrumentos
- `INF-A-FL-E04-04` — Infografía técnica de contención

## FL-E05 — Flotación rougher–scavenger–cleaner

- `INF-FL-E05-01` — Layout funcional: Flotación rougher–scavenger–cleaner
- `INF-FL-E05-02` — Diagrama de interfaces: Flotación rougher–scavenger–cleaner
- `INF-FL-E05-03` — Inventario y ubicación de activos: Flotación rougher–scavenger–cleaner
- `INF-FL-E05-04` — Control y seguridad: Flotación rougher–scavenger–cleaner
- `INF-FL-E05-05` — Balance y puntos de muestreo: Flotación rougher–scavenger–cleaner
- `INF-A-FL-E05-01` — Infografía técnica de Celdas rougher
- `INF-A-FL-E05-02` — Infografía técnica de celdas scavenger
- `INF-A-FL-E05-03` — Infografía técnica de celdas cleaner
- `INF-A-FL-E05-04` — Infografía técnica de soplador
- `INF-A-FL-E05-05` — Infografía técnica de bombas

## FL-E06 — Espesamiento, filtrado y despacho de concentrado

- `INF-FL-E06-01` — Layout funcional: Espesamiento, filtrado y despacho de concentrado
- `INF-FL-E06-02` — Diagrama de interfaces: Espesamiento, filtrado y despacho de concentrado
- `INF-FL-E06-03` — Inventario y ubicación de activos: Espesamiento, filtrado y despacho de concentrado
- `INF-FL-E06-04` — Control y seguridad: Espesamiento, filtrado y despacho de concentrado
- `INF-FL-E06-05` — Balance y puntos de muestreo: Espesamiento, filtrado y despacho de concentrado
- `INF-A-FL-E06-01` — Infografía técnica de Espesador
- `INF-A-FL-E06-02` — Infografía técnica de filtro prensa
- `INF-A-FL-E06-03` — Infografía técnica de tanque
- `INF-A-FL-E06-04` — Infografía técnica de báscula
- `INF-A-FL-E06-05` — Infografía técnica de almacén

## FL-E07 — Relaves y agua

- `INF-FL-E07-01` — Layout funcional: Relaves y agua
- `INF-FL-E07-02` — Diagrama de interfaces: Relaves y agua
- `INF-FL-E07-03` — Inventario y ubicación de activos: Relaves y agua
- `INF-FL-E07-04` — Control y seguridad: Relaves y agua
- `INF-FL-E07-05` — Balance y puntos de muestreo: Relaves y agua
- `INF-A-FL-E07-01` — Infografía técnica de Espesador
- `INF-A-FL-E07-02` — Infografía técnica de filtro
- `INF-A-FL-E07-03` — Infografía técnica de bombas
- `INF-A-FL-E07-04` — Infografía técnica de tanque de agua recuperada
- `INF-A-FL-E07-05` — Infografía técnica de instalación de relaves

## FL-E08 — Servicios transversales

- `INF-FL-E08-01` — Layout funcional: Servicios transversales
- `INF-FL-E08-02` — Diagrama de interfaces: Servicios transversales
- `INF-FL-E08-03` — Inventario y ubicación de activos: Servicios transversales
- `INF-FL-E08-04` — Control y seguridad: Servicios transversales
- `INF-FL-E08-05` — Balance y puntos de muestreo: Servicios transversales
- `INF-A-FL-E08-01` — Infografía técnica de Subestación
- `INF-A-FL-E08-02` — Infografía técnica de MCC
- `INF-A-FL-E08-03` — Infografía técnica de PLC/SCADA
- `INF-A-FL-E08-04` — Infografía técnica de laboratorio
- `INF-A-FL-E08-05` — Infografía técnica de taller
- `INF-A-FL-E08-06` — Infografía técnica de sistemas de emergencia



![Material gráfico de referencia: INF-FL-MASTER-R00.png.](images/INF-FL-MASTER-R00.png)

<a id="anexo-3"></a>
# Anexo 3 — Listado maestro de planos de ingeniería | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

## FL-E01 — Recepción y alimentación

- `PL-FL-E01-BFD` — Diagrama de bloques: Recepción y alimentación
- `PL-FL-E01-PFD` — Flujo y corrientes: Recepción y alimentación
- `PL-FL-E01-LAY` — Arreglo general: Recepción y alimentación
- `PL-FL-E01-PID` — Tuberías e instrumentación, si aplica: Recepción y alimentación
- `PL-FL-E01-MEC` — Montaje mecánico: Recepción y alimentación
- `PL-FL-E01-CIV` — Implantación civil: Recepción y alimentación
- `PL-FL-E01-ELE` — Distribución eléctrica: Recepción y alimentación
- `PL-FL-E01-ICA` — Arquitectura de control: Recepción y alimentación
- `PL-FL-E01-HSE` — Seguridad y evacuación: Recepción y alimentación
- `PL-FL-E01-01-GA` — Patio ROM: Arreglo general
- `PL-FL-E01-01-INT` — Patio ROM: Interfaces y envolvente
- `PL-FL-E01-02-GA` — tolva: Arreglo general
- `PL-FL-E01-02-INT` — tolva: Interfaces y envolvente
- `PL-FL-E01-03-GA` — alimentador: Arreglo general
- `PL-FL-E01-03-INT` — alimentador: Interfaces y envolvente
- `PL-FL-E01-04-GA` — báscula: Arreglo general
- `PL-FL-E01-04-INT` — báscula: Interfaces y envolvente

## FL-E02 — Trituración y cribado

- `PL-FL-E02-BFD` — Diagrama de bloques: Trituración y cribado
- `PL-FL-E02-PFD` — Flujo y corrientes: Trituración y cribado
- `PL-FL-E02-LAY` — Arreglo general: Trituración y cribado
- `PL-FL-E02-PID` — Tuberías e instrumentación, si aplica: Trituración y cribado
- `PL-FL-E02-MEC` — Montaje mecánico: Trituración y cribado
- `PL-FL-E02-CIV` — Implantación civil: Trituración y cribado
- `PL-FL-E02-ELE` — Distribución eléctrica: Trituración y cribado
- `PL-FL-E02-ICA` — Arquitectura de control: Trituración y cribado
- `PL-FL-E02-HSE` — Seguridad y evacuación: Trituración y cribado
- `PL-FL-E02-01-GA` — Trituradora primaria: Arreglo general
- `PL-FL-E02-01-INT` — Trituradora primaria: Interfaces y envolvente
- `PL-FL-E02-02-GA` — trituradora secundaria: Arreglo general
- `PL-FL-E02-02-INT` — trituradora secundaria: Interfaces y envolvente
- `PL-FL-E02-03-GA` — criba: Arreglo general
- `PL-FL-E02-03-INT` — criba: Interfaces y envolvente
- `PL-FL-E02-04-GA` — transportador: Arreglo general
- `PL-FL-E02-04-INT` — transportador: Interfaces y envolvente
- `PL-FL-E02-05-GA` — detector de metales: Arreglo general
- `PL-FL-E02-05-INT` — detector de metales: Interfaces y envolvente

## FL-E03 — Molienda y clasificación

- `PL-FL-E03-BFD` — Diagrama de bloques: Molienda y clasificación
- `PL-FL-E03-PFD` — Flujo y corrientes: Molienda y clasificación
- `PL-FL-E03-LAY` — Arreglo general: Molienda y clasificación
- `PL-FL-E03-PID` — Tuberías e instrumentación, si aplica: Molienda y clasificación
- `PL-FL-E03-MEC` — Montaje mecánico: Molienda y clasificación
- `PL-FL-E03-CIV` — Implantación civil: Molienda y clasificación
- `PL-FL-E03-ELE` — Distribución eléctrica: Molienda y clasificación
- `PL-FL-E03-ICA` — Arquitectura de control: Molienda y clasificación
- `PL-FL-E03-HSE` — Seguridad y evacuación: Molienda y clasificación
- `PL-FL-E03-01-GA` — Molino: Arreglo general
- `PL-FL-E03-01-INT` — Molino: Interfaces y envolvente
- `PL-FL-E03-02-GA` — hidrociclones: Arreglo general
- `PL-FL-E03-02-INT` — hidrociclones: Interfaces y envolvente
- `PL-FL-E03-03-GA` — bomba de pulpa: Arreglo general
- `PL-FL-E03-03-INT` — bomba de pulpa: Interfaces y envolvente
- `PL-FL-E03-04-GA` — sumidero: Arreglo general
- `PL-FL-E03-04-INT` — sumidero: Interfaces y envolvente
- `PL-FL-E03-05-GA` — instrumentación de densidad: Arreglo general
- `PL-FL-E03-05-INT` — instrumentación de densidad: Interfaces y envolvente

## FL-E04 — Acondicionamiento de pulpa

- `PL-FL-E04-BFD` — Diagrama de bloques: Acondicionamiento de pulpa
- `PL-FL-E04-PFD` — Flujo y corrientes: Acondicionamiento de pulpa
- `PL-FL-E04-LAY` — Arreglo general: Acondicionamiento de pulpa
- `PL-FL-E04-PID` — Tuberías e instrumentación, si aplica: Acondicionamiento de pulpa
- `PL-FL-E04-MEC` — Montaje mecánico: Acondicionamiento de pulpa
- `PL-FL-E04-CIV` — Implantación civil: Acondicionamiento de pulpa
- `PL-FL-E04-ELE` — Distribución eléctrica: Acondicionamiento de pulpa
- `PL-FL-E04-ICA` — Arquitectura de control: Acondicionamiento de pulpa
- `PL-FL-E04-HSE` — Seguridad y evacuación: Acondicionamiento de pulpa
- `PL-FL-E04-01-GA` — Tanque agitado: Arreglo general
- `PL-FL-E04-01-INT` — Tanque agitado: Interfaces y envolvente
- `PL-FL-E04-02-GA` — bombas dosificadoras: Arreglo general
- `PL-FL-E04-02-INT` — bombas dosificadoras: Interfaces y envolvente
- `PL-FL-E04-03-GA` — instrumentos: Arreglo general
- `PL-FL-E04-03-INT` — instrumentos: Interfaces y envolvente
- `PL-FL-E04-04-GA` — contención: Arreglo general
- `PL-FL-E04-04-INT` — contención: Interfaces y envolvente

## FL-E05 — Flotación rougher–scavenger–cleaner

- `PL-FL-E05-BFD` — Diagrama de bloques: Flotación rougher–scavenger–cleaner
- `PL-FL-E05-PFD` — Flujo y corrientes: Flotación rougher–scavenger–cleaner
- `PL-FL-E05-LAY` — Arreglo general: Flotación rougher–scavenger–cleaner
- `PL-FL-E05-PID` — Tuberías e instrumentación, si aplica: Flotación rougher–scavenger–cleaner
- `PL-FL-E05-MEC` — Montaje mecánico: Flotación rougher–scavenger–cleaner
- `PL-FL-E05-CIV` — Implantación civil: Flotación rougher–scavenger–cleaner
- `PL-FL-E05-ELE` — Distribución eléctrica: Flotación rougher–scavenger–cleaner
- `PL-FL-E05-ICA` — Arquitectura de control: Flotación rougher–scavenger–cleaner
- `PL-FL-E05-HSE` — Seguridad y evacuación: Flotación rougher–scavenger–cleaner
- `PL-FL-E05-01-GA` — Celdas rougher: Arreglo general
- `PL-FL-E05-01-INT` — Celdas rougher: Interfaces y envolvente
- `PL-FL-E05-02-GA` — celdas scavenger: Arreglo general
- `PL-FL-E05-02-INT` — celdas scavenger: Interfaces y envolvente
- `PL-FL-E05-03-GA` — celdas cleaner: Arreglo general
- `PL-FL-E05-03-INT` — celdas cleaner: Interfaces y envolvente
- `PL-FL-E05-04-GA` — soplador: Arreglo general
- `PL-FL-E05-04-INT` — soplador: Interfaces y envolvente
- `PL-FL-E05-05-GA` — bombas: Arreglo general
- `PL-FL-E05-05-INT` — bombas: Interfaces y envolvente

## FL-E06 — Espesamiento, filtrado y despacho de concentrado

- `PL-FL-E06-BFD` — Diagrama de bloques: Espesamiento, filtrado y despacho de concentrado
- `PL-FL-E06-PFD` — Flujo y corrientes: Espesamiento, filtrado y despacho de concentrado
- `PL-FL-E06-LAY` — Arreglo general: Espesamiento, filtrado y despacho de concentrado
- `PL-FL-E06-PID` — Tuberías e instrumentación, si aplica: Espesamiento, filtrado y despacho de concentrado
- `PL-FL-E06-MEC` — Montaje mecánico: Espesamiento, filtrado y despacho de concentrado
- `PL-FL-E06-CIV` — Implantación civil: Espesamiento, filtrado y despacho de concentrado
- `PL-FL-E06-ELE` — Distribución eléctrica: Espesamiento, filtrado y despacho de concentrado
- `PL-FL-E06-ICA` — Arquitectura de control: Espesamiento, filtrado y despacho de concentrado
- `PL-FL-E06-HSE` — Seguridad y evacuación: Espesamiento, filtrado y despacho de concentrado
- `PL-FL-E06-01-GA` — Espesador: Arreglo general
- `PL-FL-E06-01-INT` — Espesador: Interfaces y envolvente
- `PL-FL-E06-02-GA` — filtro prensa: Arreglo general
- `PL-FL-E06-02-INT` — filtro prensa: Interfaces y envolvente
- `PL-FL-E06-03-GA` — tanque: Arreglo general
- `PL-FL-E06-03-INT` — tanque: Interfaces y envolvente
- `PL-FL-E06-04-GA` — báscula: Arreglo general
- `PL-FL-E06-04-INT` — báscula: Interfaces y envolvente
- `PL-FL-E06-05-GA` — almacén: Arreglo general
- `PL-FL-E06-05-INT` — almacén: Interfaces y envolvente

## FL-E07 — Relaves y agua

- `PL-FL-E07-BFD` — Diagrama de bloques: Relaves y agua
- `PL-FL-E07-PFD` — Flujo y corrientes: Relaves y agua
- `PL-FL-E07-LAY` — Arreglo general: Relaves y agua
- `PL-FL-E07-PID` — Tuberías e instrumentación, si aplica: Relaves y agua
- `PL-FL-E07-MEC` — Montaje mecánico: Relaves y agua
- `PL-FL-E07-CIV` — Implantación civil: Relaves y agua
- `PL-FL-E07-ELE` — Distribución eléctrica: Relaves y agua
- `PL-FL-E07-ICA` — Arquitectura de control: Relaves y agua
- `PL-FL-E07-HSE` — Seguridad y evacuación: Relaves y agua
- `PL-FL-E07-01-GA` — Espesador: Arreglo general
- `PL-FL-E07-01-INT` — Espesador: Interfaces y envolvente
- `PL-FL-E07-02-GA` — filtro: Arreglo general
- `PL-FL-E07-02-INT` — filtro: Interfaces y envolvente
- `PL-FL-E07-03-GA` — bombas: Arreglo general
- `PL-FL-E07-03-INT` — bombas: Interfaces y envolvente
- `PL-FL-E07-04-GA` — tanque de agua recuperada: Arreglo general
- `PL-FL-E07-04-INT` — tanque de agua recuperada: Interfaces y envolvente
- `PL-FL-E07-05-GA` — instalación de relaves: Arreglo general
- `PL-FL-E07-05-INT` — instalación de relaves: Interfaces y envolvente

## FL-E08 — Servicios transversales

- `PL-FL-E08-BFD` — Diagrama de bloques: Servicios transversales
- `PL-FL-E08-PFD` — Flujo y corrientes: Servicios transversales
- `PL-FL-E08-LAY` — Arreglo general: Servicios transversales
- `PL-FL-E08-PID` — Tuberías e instrumentación, si aplica: Servicios transversales
- `PL-FL-E08-MEC` — Montaje mecánico: Servicios transversales
- `PL-FL-E08-CIV` — Implantación civil: Servicios transversales
- `PL-FL-E08-ELE` — Distribución eléctrica: Servicios transversales
- `PL-FL-E08-ICA` — Arquitectura de control: Servicios transversales
- `PL-FL-E08-HSE` — Seguridad y evacuación: Servicios transversales
- `PL-FL-E08-01-GA` — Subestación: Arreglo general
- `PL-FL-E08-01-INT` — Subestación: Interfaces y envolvente
- `PL-FL-E08-02-GA` — MCC: Arreglo general
- `PL-FL-E08-02-INT` — MCC: Interfaces y envolvente
- `PL-FL-E08-03-GA` — PLC/SCADA: Arreglo general
- `PL-FL-E08-03-INT` — PLC/SCADA: Interfaces y envolvente
- `PL-FL-E08-04-GA` — laboratorio: Arreglo general
- `PL-FL-E08-04-INT` — laboratorio: Interfaces y envolvente
- `PL-FL-E08-05-GA` — taller: Arreglo general
- `PL-FL-E08-05-INT` — taller: Interfaces y envolvente
- `PL-FL-E08-06-GA` — sistemas de emergencia: Arreglo general
- `PL-FL-E08-06-INT` — sistemas de emergencia: Interfaces y envolvente



<a id="anexo-4"></a>
# Anexo 4 — Listado maestro de balances metalúrgicos | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

## FL-E01 — Recepción y alimentación

- `BAL-FL-E01-01` — Masa seca y húmeda; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E01-02` — Inventario y flujo de Au/Ag; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E01-03` — Agua y recirculaciones; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E01-04` — Inventario de acopio y variación de humedad; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E01-05` — Homogeneidad de alimentación; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

## FL-E02 — Trituración y cribado

- `BAL-FL-E02-01` — Masa seca y húmeda; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E02-02` — Inventario y flujo de Au/Ag; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E02-03` — Agua y recirculaciones; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E02-04` — Carga circulante de trituración; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E02-05` — Distribución granulométrica y rendimiento; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

## FL-E03 — Molienda y clasificación

- `BAL-FL-E03-01` — Masa seca y húmeda; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E03-02` — Inventario y flujo de Au/Ag; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E03-03` — Agua y recirculaciones; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E03-04` — Carga circulante y partición granulométrica; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E03-05` — Energía específica y liberación; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

## FL-E04 — Acondicionamiento de pulpa

- `BAL-FL-E04-01` — Masa seca y húmeda; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E04-02` — Inventario y flujo de Au/Ag; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E04-03` — Agua y recirculaciones; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E04-04` — Inventario y consumo de insumos; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E04-05` — Balance de agua de acondicionamiento; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

## FL-E05 — Flotación rougher–scavenger–cleaner

- `BAL-FL-E05-01` — Masa seca y húmeda; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E05-02` — Inventario y flujo de Au/Ag; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E05-03` — Agua y recirculaciones; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E05-04` — Recuperación y rendimiento rougher/scavenger/cleaner; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E05-05` — Carga de retornos y recuperación global reconciliada; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

## FL-E06 — Espesamiento, filtrado y despacho de concentrado

- `BAL-FL-E06-01` — Masa seca y húmeda; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E06-02` — Inventario y flujo de Au/Ag; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E06-03` — Agua y recirculaciones; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E06-04` — Pérdidas metálicas en rebose y filtrado; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E06-05` — Masa seca comercial y conciliación de despacho; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

## FL-E07 — Relaves y agua

- `BAL-FL-E07-01` — Masa seca y húmeda; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E07-02` — Inventario y flujo de Au/Ag; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E07-03` — Agua y recirculaciones; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E07-04` — Balance de agua y recuperación de agua; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E07-05` — Inventario de relaves y pérdidas de Au/Ag; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

## FL-E08 — Servicios transversales

- `BAL-FL-E08-01` — Masa seca y húmeda; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E08-02` — Inventario y flujo de Au/Ag; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E08-03` — Agua y recirculaciones; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E08-04` — Consumo de servicios y distribución; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E08-05` — Disponibilidad y conciliación de inventarios auxiliares; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

## Cierre global y ejemplo académico
F=C+T; Ff=Cc+Tt (base seca, sin acumulación). Recuperación Au=100 Cc/(Ff); rendimiento másico=100 C/F. Ejemplo hipotético: 500 t/d a 5 g/t, 25 t/d de concentrado a 90 g/t y 475 t/d de colas a 0,5263158 g/t: 2,5 kg/d alimentados, 2,25 kg/d en concentrado, 0,25 kg/d en colas; recuperación 90%, rendimiento 5%. No es producción de doré ni garantía. Reconciliar incertidumbre y acumulaciones; agua por separado, retornos internos no son salidas globales.


![Material gráfico de referencia: INF-FL-BAL-LAB-MASTER-R00.png.](images/INF-FL-BAL-LAB-MASTER-R00.png)

<a id="anexo-5"></a>
# Anexo 5 — Listado maestro de muestreo y laboratorio | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

## FL-E01 — Recepción y alimentación

- `LAB-FL-E01-01` — ROM por lote: Au/Ag, humedad y granulometría. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E01-02` — Mineral dosificado: Au/Ag y masa de referencia. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

## FL-E02 — Trituración y cribado

- `LAB-FL-E02-01` — Alimentación y producto: granulometría, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E02-02` — Retorno de criba: granulometría y masa. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

## FL-E03 — Molienda y clasificación

- `LAB-FL-E03-01` — Alimentación de molino: granulometría y Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E03-02` — Rebose y descarga de ciclón: granulometría, sólidos y Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E03-03` — Muestra mineralógica por fracciones. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

## FL-E04 — Acondicionamiento de pulpa

- `LAB-FL-E04-01` — Pulpa entrada/salida: sólidos, pH, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E04-02` — Agua de proceso: química y especies relevantes. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

## FL-E05 — Flotación rougher–scavenger–cleaner

- `LAB-FL-E05-01` — Alimentación rougher: sólidos, Au/Ag, mineralogía. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-02` — Concentrado y cola rougher: masa, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-03` — Concentrado y cola scavenger: masa, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-04` — Concentrado y cola cleaner: masa, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-05` — Concentrado final y relave final: ley y humedad/sólidos. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-06` — Ensayos cinéticos y de ciclo cerrado: curva ley-recuperación. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

## FL-E06 — Espesamiento, filtrado y despacho de concentrado

- `LAB-FL-E06-01` — Concentrado antes de espesamiento: Au/Ag y sólidos. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E06-02` — Torta por lote: humedad, Au/Ag e impurezas. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E06-03` — Rebose y filtrado: sólidos y Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

## FL-E07 — Relaves y agua

- `LAB-FL-E07-01` — Relave final: Au/Ag, sólidos, mineralogía. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E07-02` — Agua recuperada: calidad y sólidos. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E07-03` — Relave para caracterización geoquímica y geotécnica. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E07-04` — Descargas autorizadas: parámetros según permiso. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

## FL-E08 — Servicios transversales

- `LAB-FL-E08-01` — Agua de servicio: calidad según uso. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E08-02` — QA/QC: blancos, duplicados y materiales certificados. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E08-03` — Verificación de básculas, caudalímetros y laboratorio. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

## QA/QC transversal
Definir blancos, duplicados, materiales certificados, límites de detección y cuantificación, criterios de aceptación, cadena de custodia y tratamiento de resultados fuera de control. Métodos candidatos: ensayo al fuego para Au/Ag con acabado apropiado; análisis granulométrico, mineralogía y humedad según matriz; validar con laboratorio competente ISO/IEC 17025.


<a id="control-editorial"></a>
# Fuentes y control editorial

Fuente exclusiva de gobernanza: tecnología de planta de oro / tecnología Flotación. Textos base: FL_MASTER_001_R00.md, FL_TECNOLOGIA_R00.md, ebook_FL-E01.md a ebook_FL-E08.md y registros FL_ACT, FL_INF, FL_PL, FL_BAL y FL_LAB. Imágenes: cinco originales seleccionados de la carpeta; prevalecen los registros textuales en caso de discrepancia. Referencias URL heredadas, no verificadas en línea en esta edición.

Revisión editorial R00, pendiente de aprobación del responsable técnico.

---

<a id="urls"></a>
# Anexo 6 — Registro de URL de referencia

Referencias heredadas de la carpeta de gobernanza, sin nueva comprobación en línea.

| URL | Fuentes | Estado |
| --- | --- | --- |
| https://globaltailingsreview.org/global-industry-standard/ | FL_MASTER_001_R00.md; FL_TECNOLOGIA_R00.md; ebook_FL-E01.md; ebook_FL-E02.md; ebook_FL-E03.md; ebook_FL-E04.md; ebook_FL-E05.md; ebook_FL-E06.md; ebook_FL-E07.md; ebook_FL-E08.md | Heredada; no verificada en línea |
| https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining | FL_MASTER_001_R00.md; ebook_FL-E07.md; ebook_FL-E08.md | Heredada; no verificada en línea |
| https://www.iso.org/management-system-standards-list.html | FL_MASTER_001_R00.md; ebook_FL-E08.md | Heredada; no verificada en línea |
| https://www.jinpengmining.com/gold.html | FL_MASTER_001_R00.md; ebook_FL-E01.md; ebook_FL-E02.md; ebook_FL-E03.md; ebook_FL-E04.md; ebook_FL-E05.md; ebook_FL-E06.md | Heredada; no verificada en línea |
| https://www.mdpi.com/2075-163X/11/10/1065 | FL_MASTER_001_R00.md; FL_TECNOLOGIA_R00.md; ebook_FL-E01.md; ebook_FL-E02.md; ebook_FL-E03.md; ebook_FL-E04.md; ebook_FL-E05.md; ebook_FL-E06.md; ebook_FL-E07.md; ebook_FL-E08.md | Heredada; no verificada en línea |
| https://www.mdpi.com/2075-163x/8/5/193 | FL_MASTER_001_R00.md; FL_TECNOLOGIA_R00.md; ebook_FL-E01.md; ebook_FL-E02.md; ebook_FL-E03.md; ebook_FL-E04.md; ebook_FL-E05.md; ebook_FL-E06.md; ebook_FL-E07.md; ebook_FL-E08.md | Heredada; no verificada en línea |
| https://www.metso.com/commodities/gold/ | FL_MASTER_001_R00.md; ebook_FL-E01.md; ebook_FL-E02.md; ebook_FL-E03.md; ebook_FL-E04.md; ebook_FL-E05.md; ebook_FL-E06.md | Heredada; no verificada en línea |
| https://www.metso.com/insights/blog/mining-and-metals/flotation-process-audit-and-bottleneck-identification/ | FL_MASTER_001_R00.md; FL_TECNOLOGIA_R00.md; ebook_FL-E01.md; ebook_FL-E02.md; ebook_FL-E03.md; ebook_FL-E04.md; ebook_FL-E05.md; ebook_FL-E06.md; ebook_FL-E07.md; ebook_FL-E08.md | Heredada; no verificada en línea |
| https://www.metso.com/portfolio/flotation-process-assessment/ | FL_MASTER_001_R00.md; FL_TECNOLOGIA_R00.md; ebook_FL-E01.md; ebook_FL-E02.md; ebook_FL-E03.md; ebook_FL-E04.md; ebook_FL-E05.md; ebook_FL-E06.md; ebook_FL-E07.md; ebook_FL-E08.md | Heredada; no verificada en línea |
| https://www.xinhaimining.com/dynamic/gold | FL_MASTER_001_R00.md; ebook_FL-E01.md; ebook_FL-E02.md; ebook_FL-E03.md; ebook_FL-E04.md; ebook_FL-E05.md; ebook_FL-E06.md | Heredada; no verificada en línea |

<a id="inventario"></a>
# Anexo 7 — Inventario de fuentes originales

| Ruta original | Tipo | Estado en Lago de datos |
| --- | --- | --- |
| tecnología de planta de oro/tecnología Flotación/FLOTACION_R00.zip | zip | Copia en Fuentes documentales |
| tecnología de planta de oro/tecnología Flotación/FL_ACT_R00.md | md | Original incluido en ZIP de fuentes |
| tecnología de planta de oro/tecnología Flotación/FL_BAL_R00.md | md | Original incluido en ZIP de fuentes |
| tecnología de planta de oro/tecnología Flotación/FL_INF_R00.md | md | Original incluido en ZIP de fuentes |
| tecnología de planta de oro/tecnología Flotación/FL_LAB_R00.md | md | Original incluido en ZIP de fuentes |
| tecnología de planta de oro/tecnología Flotación/FL_MASTER_001_R00.md | md | Original incluido en ZIP de fuentes |
| tecnología de planta de oro/tecnología Flotación/FL_PL_R00.md | md | Original incluido en ZIP de fuentes |
| tecnología de planta de oro/tecnología Flotación/FL_TECNOLOGIA_R00.md | md | Original incluido en ZIP de fuentes |
| tecnología de planta de oro/tecnología Flotación/INF-FL-ACT-MASTER-R00.png | png | Incluida en EPUB y copiada a Imágenes |
| tecnología de planta de oro/tecnología Flotación/INF-FL-BAL-LAB-MASTER-R00-V01-BORRADOR.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/INF-FL-BAL-LAB-MASTER-R00-V02-BORRADOR.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/INF-FL-BAL-LAB-MASTER-R00.png | png | Incluida en EPUB y copiada a Imágenes |
| tecnología de planta de oro/tecnología Flotación/INF-FL-MASTER-R00.png | png | Incluida en EPUB y copiada a Imágenes |
| tecnología de planta de oro/tecnología Flotación/INF-FL-PL-MASTER-R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/INF-FL-TECNOLOGIA-R00.png | png | Incluida en EPUB y copiada a Imágenes |
| tecnología de planta de oro/tecnología Flotación/ebook_FL-E01.md | md | Original incluido en ZIP de fuentes |
| tecnología de planta de oro/tecnología Flotación/ebook_FL-E02.md | md | Original incluido en ZIP de fuentes |
| tecnología de planta de oro/tecnología Flotación/ebook_FL-E03.md | md | Original incluido en ZIP de fuentes |
| tecnología de planta de oro/tecnología Flotación/ebook_FL-E04.md | md | Original incluido en ZIP de fuentes |
| tecnología de planta de oro/tecnología Flotación/ebook_FL-E05.md | md | Original incluido en ZIP de fuentes |
| tecnología de planta de oro/tecnología Flotación/ebook_FL-E06.md | md | Original incluido en ZIP de fuentes |
| tecnología de planta de oro/tecnología Flotación/ebook_FL-E07.md | md | Original incluido en ZIP de fuentes |
| tecnología de planta de oro/tecnología Flotación/ebook_FL-E08.md | md | Original incluido en ZIP de fuentes |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-ACT-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-BAL-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-CAT-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-CAT-E01-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-CAT-E02-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-CAT-E03-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-CAT-E04-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-CAT-E05-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-CAT-E06-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-CAT-E07-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-CAT-E08-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-CIF-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-EPI-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-HOME-PLANTA-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-HOME-PROD-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-HOME-PROV-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-HOME-TEC-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-HOME-WMS-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-INF-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-LAB-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-MASTER-001_R00.png | png | Incluida en EPUB y copiada a Imágenes |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-PL-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-USR-COM-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-USR-ING-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-USR-PROV-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-USR-VIS-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |
| tecnología de planta de oro/tecnología Flotación/software ecosistema Marketplace/INF-ECO-FL-WMS-001_R00.png | png | Inventariada; original conservado en gobernanza, no incorporado al EPUB |

<a id="validacion"></a>
# Anexo 8 — Control de calidad, decisiones y registro

## Validación editorial

Edición conceptual de referencia 500 t/d secas. No apta para construcción. Revisión técnica y aprobación pendientes. Corregida de forma ilustrativa la inconsistencia del balance de la lámina según FL_TECNOLOGIA_R00.md. No existen resultados experimentales certificados en el material base. Las URL se extraen de las fuentes sin comprobar disponibilidad. Los registros INF y PL son listados, no entregables gráficos aprobados.

## Registro de este chat — 2026-12-14

Solicitud: elaborar ebook por capítulos de tecnología Flotación usando la carpeta homónima dentro de tecnología de planta de oro como gobernanza; crear Lago de datos para ordenar información, URL, imágenes e índice.

Decisiones editoriales: EPUB y Markdown, ocho capítulos técnicos originales, complemento digital, cinco imágenes seleccionadas y anexos maestros. Los originales no se modifican.

## Historial de revisiones

| Revisión | Fecha | Descripción | Estado |
|---|---|---|---|
| R00 | 2026-12-14 | Consolidación del ebook original, gobernanza, índice, anexos y registros | Pendiente de aprobación técnica |

No se modificaron fuentes originales ni se efectuó nueva validación experimental o verificación de enlaces externos.
