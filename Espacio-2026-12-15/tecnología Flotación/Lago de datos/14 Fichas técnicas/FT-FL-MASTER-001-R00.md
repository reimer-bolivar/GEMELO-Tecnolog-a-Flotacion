---
codigo: FT-FL-MASTER-001-R00
tecnologia: FL
origen: T08
revision: R00
fecha: 2026-12-14
estado: conceptual
---

# Listado maestro de fichas técnicas de activos físicos por etapas

**Flotación aurífera | 500 t/d de sólidos secos (referencia global heredada) | No apto para construcción**

## 1. Gobernanza y alcance

Fuente principal: [Tecnología Flotación](https://chatgpt.com/library/d/6b1af98d41308191b4b5d4a87972fd37). Repositorio: [Lago de datos](https://chatgpt.com/library/d/6b205176d07c819184f66e5eada81aa6).

El registro FL_ACT_R00.md define 39 posiciones y sus fichas requeridas. Este documento consolida el listado y desarrolla requisitos particulares propuestos para cada ficha; no contiene fichas certificadas de fabricante ni verifica equipos instalados. La capacidad global no se transfiere automáticamente a cada equipo. Para instalaciones y sistemas, la ficha corresponde a ingeniería responsable o integrador, no necesariamente a un OEM.

## 2. Resumen por etapas

| Etapa | Denominación | Fichas requeridas | Fichas aprobadas verificadas |
|---|---|---:|---:|
| FL-E01 | Recepción y alimentación | 4 | 0 |
| FL-E02 | Trituración y cribado | 5 | 0 |
| FL-E03 | Molienda y clasificación | 5 | 0 |
| FL-E04 | Acondicionamiento de pulpa | 4 | 0 |
| FL-E05 | Flotación rougher–scavenger–cleaner | 5 | 0 |
| FL-E06 | Espesamiento, filtrado y despacho de concentrado | 5 | 0 |
| FL-E07 | Relaves y agua | 5 | 0 |
| FL-E08 | Servicios transversales | 6 | 0 |
| **Total** | | **39** | **0** |

## 3. Listado maestro y requisitos particulares

Todos los requisitos particulares siguientes son propuestas de especificación, no valores de diseño ni criterios contractuales aprobados. Para cada registro el estado es **requerida; pendiente de completar, validar y aprobar**.

### FL-E01 — Recepción y alimentación

| Ficha requerida | TAG | Activo (denominación original) | Origen |
|---|---|---|---|
| FT-FL-E01-01 | FL-E01-01 | Patio ROM | T08-E01-01 |
| FT-FL-E01-02 | FL-E01-02 | tolva | T08-E01-02 |
| FT-FL-E01-03 | FL-E01-03 | alimentador | T08-E01-03 |
| FT-FL-E01-04 | FL-E01-04 | báscula | T08-E01-04 |

#### FT-FL-E01-01 — Patio ROM

- Servicio propuesto: Acopio y homogeneización ROM.
- Datos particulares requeridos: Capacidad útil (t); humedad (%); granulometría (mm); drenaje; geometría y estabilidad.
- Información de entrada: Topografía, geotecnia y plan de acopio.
- Verificación propuesta: Verificación de capacidad, drenaje y estabilidad.
- Trazabilidad: `T08-E01-01` · `INF-A-FL-E01-01` · `PL-FL-E01-01-GA` · `PL-FL-E01-01-INT` · `GDD-FL-E01-01` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E01-02 — tolva

- Servicio propuesto: Recepción y regulación de mineral.
- Datos particulares requeridos: Volumen útil (m³); abertura (mm); densidad aparente (t/m³); revestimiento; ángulo de descarga.
- Información de entrada: Caracterización de flujo de mineral.
- Verificación propuesta: Inspección dimensional y prueba de descarga.
- Trazabilidad: `T08-E01-02` · `INF-A-FL-E01-02` · `PL-FL-E01-02-GA` · `PL-FL-E01-02-INT` · `GDD-FL-E01-02` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E01-03 — alimentador

- Servicio propuesto: Dosificación de sólidos.
- Datos particulares requeridos: Caudal (t/h); rango de regulación; tamaño máximo (mm); potencia (kW); desgaste.
- Información de entrada: Curva de alimentación y mineral representativo.
- Verificación propuesta: Prueba de capacidad y regulación.
- Trazabilidad: `T08-E01-03` · `INF-A-FL-E01-03` · `PL-FL-E01-03-GA` · `PL-FL-E01-03-INT` · `GDD-FL-E01-03` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E01-04 — báscula

- Servicio propuesto: Medición de masa de alimentación.
- Datos particulares requeridos: Rango (t o t/h); resolución; incertidumbre; calibración; interfaz de datos.
- Información de entrada: Tipo de pesaje y exactitud requerida.
- Verificación propuesta: Calibración trazable y prueba de repetibilidad.
- Trazabilidad: `T08-E01-04` · `INF-A-FL-E01-04` · `PL-FL-E01-04-GA` · `PL-FL-E01-04-INT` · `GDD-FL-E01-04` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

### FL-E02 — Trituración y cribado

| Ficha requerida | TAG | Activo (denominación original) | Origen |
|---|---|---|---|
| FT-FL-E02-01 | FL-E02-01 | Trituradora primaria | T08-E02-01 |
| FT-FL-E02-02 | FL-E02-02 | trituradora secundaria | T08-E02-02 |
| FT-FL-E02-03 | FL-E02-03 | criba | T08-E02-03 |
| FT-FL-E02-04 | FL-E02-04 | transportador | T08-E02-04 |
| FT-FL-E02-05 | FL-E02-05 | detector de metales | T08-E02-05 |

#### FT-FL-E02-01 — Trituradora primaria

- Servicio propuesto: Reducción primaria de tamaño.
- Datos particulares requeridos: F80/P80 (mm); capacidad (t/h); abertura; potencia; revestimientos.
- Información de entrada: Ensayos de competencia y granulometría ROM.
- Verificación propuesta: Prueba de capacidad y granulometría.
- Trazabilidad: `T08-E02-01` · `INF-A-FL-E02-01` · `PL-FL-E02-01-GA` · `PL-FL-E02-01-INT` · `GDD-FL-E02-01` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E02-02 — trituradora secundaria

- Servicio propuesto: Reducción secundaria de tamaño.
- Datos particulares requeridos: F80/P80; capacidad; ajuste de descarga; potencia; desgaste.
- Información de entrada: Balance de trituración y curva granulométrica.
- Verificación propuesta: Prueba de producto y capacidad.
- Trazabilidad: `T08-E02-02` · `INF-A-FL-E02-02` · `PL-FL-E02-02-GA` · `PL-FL-E02-02-INT` · `GDD-FL-E02-02` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E02-03 — criba

- Servicio propuesto: Clasificación por tamaño.
- Datos particulares requeridos: Área (m²); abertura (mm); eficiencia; humedad; capacidad.
- Información de entrada: Distribución granulométrica y carga circulante.
- Verificación propuesta: Verificación de eficiencia y capacidad.
- Trazabilidad: `T08-E02-03` · `INF-A-FL-E02-03` · `PL-FL-E02-03-GA` · `PL-FL-E02-03-INT` · `GDD-FL-E02-03` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E02-04 — transportador

- Servicio propuesto: Transporte de mineral.
- Datos particulares requeridos: Caudal; ancho y velocidad de banda; longitud; elevación; potencia.
- Información de entrada: Perfil de ruta y carga.
- Verificación propuesta: Prueba de transporte y protecciones.
- Trazabilidad: `T08-E02-04` · `INF-A-FL-E02-04` · `PL-FL-E02-04-GA` · `PL-FL-E02-04-INT` · `GDD-FL-E02-04` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E02-05 — detector de metales

- Servicio propuesto: Detección de metales extraños.
- Datos particulares requeridos: Sensibilidad; abertura; velocidad de banda; alarmas; rechazo.
- Información de entrada: Caracterización del mineral y tamaño de contaminante.
- Verificación propuesta: Prueba con patrones representativos.
- Trazabilidad: `T08-E02-05` · `INF-A-FL-E02-05` · `PL-FL-E02-05-GA` · `PL-FL-E02-05-INT` · `GDD-FL-E02-05` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

### FL-E03 — Molienda y clasificación

| Ficha requerida | TAG | Activo (denominación original) | Origen |
|---|---|---|---|
| FT-FL-E03-01 | FL-E03-01 | Molino | T08-E03-01 |
| FT-FL-E03-02 | FL-E03-02 | hidrociclones | T08-E03-02 |
| FT-FL-E03-03 | FL-E03-03 | bomba de pulpa | T08-E03-03 |
| FT-FL-E03-04 | FL-E03-04 | sumidero | T08-E03-04 |
| FT-FL-E03-05 | FL-E03-05 | instrumentación de densidad | T08-E03-05 |

#### FT-FL-E03-01 — Molino

- Servicio propuesto: Liberación mineral.
- Datos particulares requeridos: F80/P80 (µm); capacidad; potencia; volumen; medios y revestimientos.
- Información de entrada: Ensayos de molienda y mineralogía.
- Verificación propuesta: Prueba de tamaño de producto y consumo.
- Trazabilidad: `T08-E03-01` · `INF-A-FL-E03-01` · `PL-FL-E03-01-GA` · `PL-FL-E03-01-INT` · `GDD-FL-E03-01` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E03-02 — hidrociclones

- Servicio propuesto: Clasificación de pulpa.
- Datos particulares requeridos: Diámetro; presión; caudal; d50c; porcentaje de sólidos; revestimiento.
- Información de entrada: Curvas de clasificación y balance de pulpa.
- Verificación propuesta: Prueba de partición granulométrica.
- Trazabilidad: `T08-E03-02` · `INF-A-FL-E03-02` · `PL-FL-E03-02-GA` · `PL-FL-E03-02-INT` · `GDD-FL-E03-02` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E03-03 — bomba de pulpa

- Servicio propuesto: Impulsión de pulpa.
- Datos particulares requeridos: Caudal (m³/h); altura (m); densidad; sólidos; NPSH; materiales.
- Información de entrada: Curva del sistema y reología.
- Verificación propuesta: Prueba hidráulica y estanqueidad.
- Trazabilidad: `T08-E03-03` · `INF-A-FL-E03-03` · `PL-FL-E03-03-GA` · `PL-FL-E03-03-INT` · `GDD-FL-E03-03` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E03-04 — sumidero

- Servicio propuesto: Recepción y regulación de pulpa.
- Datos particulares requeridos: Volumen; nivel útil; material; drenaje; agitación si aplica.
- Información de entrada: Balance de pulpa y transitorios.
- Verificación propuesta: Prueba de nivel y estanqueidad.
- Trazabilidad: `T08-E03-04` · `INF-A-FL-E03-04` · `PL-FL-E03-04-GA` · `PL-FL-E03-04-INT` · `GDD-FL-E03-04` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E03-05 — instrumentación de densidad

- Servicio propuesto: Medición de densidad de pulpa.
- Datos particulares requeridos: Rango; exactitud; principio; compensación; señal.
- Información de entrada: Caracterización de pulpa y selección instrumental.
- Verificación propuesta: Calibración y contraste de laboratorio.
- Trazabilidad: `T08-E03-05` · `INF-A-FL-E03-05` · `PL-FL-E03-05-GA` · `PL-FL-E03-05-INT` · `GDD-FL-E03-05` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

### FL-E04 — Acondicionamiento de pulpa

| Ficha requerida | TAG | Activo (denominación original) | Origen |
|---|---|---|---|
| FT-FL-E04-01 | FL-E04-01 | Tanque agitado | T08-E04-01 |
| FT-FL-E04-02 | FL-E04-02 | bombas dosificadoras | T08-E04-02 |
| FT-FL-E04-03 | FL-E04-03 | instrumentos | T08-E04-03 |
| FT-FL-E04-04 | FL-E04-04 | contención | T08-E04-04 |

#### FT-FL-E04-01 — Tanque agitado

- Servicio propuesto: Mezcla y acondicionamiento.
- Datos particulares requeridos: Volumen; tiempo de residencia; potencia; materiales; geometría.
- Información de entrada: Ensayos de acondicionamiento y reología.
- Verificación propuesta: Prueba de mezcla y capacidad.
- Trazabilidad: `T08-E04-01` · `INF-A-FL-E04-01` · `PL-FL-E04-01-GA` · `PL-FL-E04-01-INT` · `GDD-FL-E04-01` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E04-02 — bombas dosificadoras

- Servicio propuesto: Dosificación de reactivos.
- Datos particulares requeridos: Caudal; rango; exactitud; presión; compatibilidad química.
- Información de entrada: Consumo experimental y fichas de seguridad.
- Verificación propuesta: Prueba de dosificación y compatibilidad.
- Trazabilidad: `T08-E04-02` · `INF-A-FL-E04-02` · `PL-FL-E04-02-GA` · `PL-FL-E04-02-INT` · `GDD-FL-E04-02` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E04-03 — instrumentos

- Servicio propuesto: Medición y control de acondicionamiento.
- Datos particulares requeridos: Variables aplicables; rango; exactitud; materiales; señales.
- Información de entrada: P&ID y filosofía de control.
- Verificación propuesta: Calibración y prueba de lazo.
- Trazabilidad: `T08-E04-03` · `INF-A-FL-E04-03` · `PL-FL-E04-03-GA` · `PL-FL-E04-03-INT` · `GDD-FL-E04-03` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E04-04 — contención

- Servicio propuesto: Contención de derrames.
- Datos particulares requeridos: Volumen de retención; revestimiento; impermeabilidad; drenaje.
- Información de entrada: Inventario de sustancias y evaluación de riesgos.
- Verificación propuesta: Prueba de integridad y revisión de capacidad.
- Trazabilidad: `T08-E04-04` · `INF-A-FL-E04-04` · `PL-FL-E04-04-GA` · `PL-FL-E04-04-INT` · `GDD-FL-E04-04` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

### FL-E05 — Flotación rougher–scavenger–cleaner

| Ficha requerida | TAG | Activo (denominación original) | Origen |
|---|---|---|---|
| FT-FL-E05-01 | FL-E05-01 | Celdas rougher | T08-E05-01 |
| FT-FL-E05-02 | FL-E05-02 | celdas scavenger | T08-E05-02 |
| FT-FL-E05-03 | FL-E05-03 | celdas cleaner | T08-E05-03 |
| FT-FL-E05-04 | FL-E05-04 | soplador | T08-E05-04 |
| FT-FL-E05-05 | FL-E05-05 | bombas | T08-E05-05 |

#### FT-FL-E05-01 — Celdas rougher

- Servicio propuesto: Recuperación primaria por flotación.
- Datos particulares requeridos: Volumen; residencia; aire; potencia; control de nivel; recuperación y ley.
- Información de entrada: Cinética rougher y mineralogía.
- Verificación propuesta: Ensayo metalúrgico y prueba de funcionamiento.
- Trazabilidad: `T08-E05-01` · `INF-A-FL-E05-01` · `PL-FL-E05-01-GA` · `PL-FL-E05-01-INT` · `GDD-FL-E05-01` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E05-02 — celdas scavenger

- Servicio propuesto: Recuperación residual.
- Datos particulares requeridos: Volumen; residencia; aire; potencia; recuperación incremental.
- Información de entrada: Ensayos scavenger y balance de retornos.
- Verificación propuesta: Ensayo de recuperación incremental.
- Trazabilidad: `T08-E05-02` · `INF-A-FL-E05-02` · `PL-FL-E05-02-GA` · `PL-FL-E05-02-INT` · `GDD-FL-E05-02` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E05-03 — celdas cleaner

- Servicio propuesto: Limpieza de concentrado.
- Datos particulares requeridos: Volumen; residencia; aire; potencia; ley y recuperación.
- Información de entrada: Ensayos cleaner y ciclo cerrado.
- Verificación propuesta: Verificación de selectividad y calidad.
- Trazabilidad: `T08-E05-03` · `INF-A-FL-E05-03` · `PL-FL-E05-03-GA` · `PL-FL-E05-03-INT` · `GDD-FL-E05-03` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E05-04 — soplador

- Servicio propuesto: Suministro de aire.
- Datos particulares requeridos: Caudal; presión; potencia; regulación; ruido.
- Información de entrada: Demanda de aire y pérdidas del sistema.
- Verificación propuesta: Prueba de caudal y presión.
- Trazabilidad: `T08-E05-04` · `INF-A-FL-E05-04` · `PL-FL-E05-04-GA` · `PL-FL-E05-04-INT` · `GDD-FL-E05-04` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E05-05 — bombas

- Servicio propuesto: Transferencia de corrientes de flotación.
- Datos particulares requeridos: Caudal; altura; densidad; sólidos; NPSH; materiales.
- Información de entrada: Balance de corrientes y curvas hidráulicas.
- Verificación propuesta: Prueba hidráulica y de operación.
- Trazabilidad: `T08-E05-05` · `INF-A-FL-E05-05` · `PL-FL-E05-05-GA` · `PL-FL-E05-05-INT` · `GDD-FL-E05-05` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

### FL-E06 — Espesamiento, filtrado y despacho de concentrado

| Ficha requerida | TAG | Activo (denominación original) | Origen |
|---|---|---|---|
| FT-FL-E06-01 | FL-E06-01 | Espesador | T08-E06-01 |
| FT-FL-E06-02 | FL-E06-02 | filtro prensa | T08-E06-02 |
| FT-FL-E06-03 | FL-E06-03 | tanque | T08-E06-03 |
| FT-FL-E06-04 | FL-E06-04 | báscula | T08-E06-04 |
| FT-FL-E06-05 | FL-E06-05 | almacén | T08-E06-05 |

#### FT-FL-E06-01 — Espesador

- Servicio propuesto: Concentración de sólidos de concentrado.
- Datos particulares requeridos: Área; flujo de sólidos; densidad de descarga; torque; claridad.
- Información de entrada: Ensayos de sedimentación y floculación.
- Verificación propuesta: Prueba de sedimentación y calidad de rebose.
- Trazabilidad: `T08-E06-01` · `INF-A-FL-E06-01` · `PL-FL-E06-01-GA` · `PL-FL-E06-01-INT` · `GDD-FL-E06-01` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E06-02 — filtro prensa

- Servicio propuesto: Desaguado de concentrado.
- Datos particulares requeridos: Área filtrante; presión de diseño; ciclo; humedad de torta; capacidad.
- Información de entrada: Ensayos de filtrabilidad.
- Verificación propuesta: Prueba de capacidad y humedad.
- Trazabilidad: `T08-E06-02` · `INF-A-FL-E06-02` · `PL-FL-E06-02-GA` · `PL-FL-E06-02-INT` · `GDD-FL-E06-02` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E06-03 — tanque

- Servicio propuesto: Acopio o regulación de corriente de concentrado.
- Datos particulares requeridos: Servicio exacto; volumen; material; nivel; conexiones.
- Información de entrada: Definición de corriente y balance.
- Verificación propuesta: Prueba de estanqueidad y nivel.
- Trazabilidad: `T08-E06-03` · `INF-A-FL-E06-03` · `PL-FL-E06-03-GA` · `PL-FL-E06-03-INT` · `GDD-FL-E06-03` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E06-04 — báscula

- Servicio propuesto: Pesaje de concentrado.
- Datos particulares requeridos: Capacidad; resolución; exactitud; tara; datos de lote.
- Información de entrada: Modalidad de despacho y requisitos metrológicos.
- Verificación propuesta: Calibración y prueba de registro.
- Trazabilidad: `T08-E06-04` · `INF-A-FL-E06-04` · `PL-FL-E06-04-GA` · `PL-FL-E06-04-INT` · `GDD-FL-E06-04` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E06-05 — almacén

- Servicio propuesto: Almacenamiento de concentrado.
- Datos particulares requeridos: Capacidad; segregación de lotes; protección ambiental; acceso.
- Información de entrada: Plan de despacho y caracterización de concentrado.
- Verificación propuesta: Inspección de almacenamiento y trazabilidad.
- Trazabilidad: `T08-E06-05` · `INF-A-FL-E06-05` · `PL-FL-E06-05-GA` · `PL-FL-E06-05-INT` · `GDD-FL-E06-05` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

### FL-E07 — Relaves y agua

| Ficha requerida | TAG | Activo (denominación original) | Origen |
|---|---|---|---|
| FT-FL-E07-01 | FL-E07-01 | Espesador | T08-E07-01 |
| FT-FL-E07-02 | FL-E07-02 | filtro | T08-E07-02 |
| FT-FL-E07-03 | FL-E07-03 | bombas | T08-E07-03 |
| FT-FL-E07-04 | FL-E07-04 | tanque de agua recuperada | T08-E07-04 |
| FT-FL-E07-05 | FL-E07-05 | instalación de relaves | T08-E07-05 |

#### FT-FL-E07-01 — Espesador

- Servicio propuesto: Espesamiento de relaves.
- Datos particulares requeridos: Área; flujo de sólidos; densidad; torque; claridad.
- Información de entrada: Ensayos de sedimentación y balance de agua.
- Verificación propuesta: Prueba de desempeño y rebose.
- Trazabilidad: `T08-E07-01` · `INF-A-FL-E07-01` · `PL-FL-E07-01-GA` · `PL-FL-E07-01-INT` · `GDD-FL-E07-01` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E07-02 — filtro

- Servicio propuesto: Desaguado de relaves.
- Datos particulares requeridos: Área; capacidad; ciclo; humedad; materiales.
- Información de entrada: Ensayos de filtración y disposición prevista.
- Verificación propuesta: Prueba de humedad y capacidad.
- Trazabilidad: `T08-E07-02` · `INF-A-FL-E07-02` · `PL-FL-E07-02-GA` · `PL-FL-E07-02-INT` · `GDD-FL-E07-02` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E07-03 — bombas

- Servicio propuesto: Bombeo de relaves o agua según servicio.
- Datos particulares requeridos: Caudal; altura; presión; sólidos; desgaste.
- Información de entrada: Definición de servicio y perfil hidráulico.
- Verificación propuesta: Prueba hidráulica e integridad.
- Trazabilidad: `T08-E07-03` · `INF-A-FL-E07-03` · `PL-FL-E07-03-GA` · `PL-FL-E07-03-INT` · `GDD-FL-E07-03` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E07-04 — tanque de agua recuperada

- Servicio propuesto: Reserva de agua recuperada.
- Datos particulares requeridos: Volumen útil; calidad; nivel; rebose; material.
- Información de entrada: Balance hídrico y demanda.
- Verificación propuesta: Prueba de estanqueidad y controles.
- Trazabilidad: `T08-E07-04` · `INF-A-FL-E07-04` · `PL-FL-E07-04-GA` · `PL-FL-E07-04-INT` · `GDD-FL-E07-04` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E07-05 — instalación de relaves

- Servicio propuesto: Gestión y disposición de relaves.
- Datos particulares requeridos: Capacidad; tipología; geotecnia; drenaje; monitoreo.
- Información de entrada: Estudios de alternativas, sitio y riesgos.
- Verificación propuesta: Revisión independiente y autorizaciones aplicables.
- Trazabilidad: `T08-E07-05` · `INF-A-FL-E07-05` · `PL-FL-E07-05-GA` · `PL-FL-E07-05-INT` · `GDD-FL-E07-05` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

### FL-E08 — Servicios transversales

| Ficha requerida | TAG | Activo (denominación original) | Origen |
|---|---|---|---|
| FT-FL-E08-01 | FL-E08-01 | Subestación | T08-E08-01 |
| FT-FL-E08-02 | FL-E08-02 | MCC | T08-E08-02 |
| FT-FL-E08-03 | FL-E08-03 | PLC/SCADA | T08-E08-03 |
| FT-FL-E08-04 | FL-E08-04 | laboratorio | T08-E08-04 |
| FT-FL-E08-05 | FL-E08-05 | taller | T08-E08-05 |
| FT-FL-E08-06 | FL-E08-06 | sistemas de emergencia | T08-E08-06 |

#### FT-FL-E08-01 — Subestación

- Servicio propuesto: Transformación y distribución eléctrica.
- Datos particulares requeridos: Potencia (kVA); tensiones; cortocircuito; protecciones; puesta a tierra.
- Información de entrada: Estudio de cargas y coordinación.
- Verificación propuesta: Ensayos eléctricos y protecciones.
- Trazabilidad: `T08-E08-01` · `INF-A-FL-E08-01` · `PL-FL-E08-01-GA` · `PL-FL-E08-01-INT` · `GDD-FL-E08-01` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E08-02 — MCC

- Servicio propuesto: Control y protección de motores.
- Datos particulares requeridos: Tensión; corriente; capacidad de cortocircuito; alimentadores; protecciones.
- Información de entrada: Lista de motores y estudio eléctrico.
- Verificación propuesta: Pruebas funcionales y eléctricas.
- Trazabilidad: `T08-E08-02` · `INF-A-FL-E08-02` · `PL-FL-E08-02-GA` · `PL-FL-E08-02-INT` · `GDD-FL-E08-02` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E08-03 — PLC/SCADA

- Servicio propuesto: Automatización y supervisión.
- Datos particulares requeridos: I/O; arquitectura; comunicaciones; alarmas; redundancia; seguridad.
- Información de entrada: Filosofía de control y lista de señales.
- Verificación propuesta: FAT/SAT de lógica y comunicaciones.
- Trazabilidad: `T08-E08-03` · `INF-A-FL-E08-03` · `PL-FL-E08-03-GA` · `PL-FL-E08-03-INT` · `GDD-FL-E08-03` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E08-04 — laboratorio

- Servicio propuesto: Muestreo y análisis.
- Datos particulares requeridos: Métodos; capacidad; límites de detección; incertidumbre; QA/QC.
- Información de entrada: Programa analítico y matrices.
- Verificación propuesta: Validación de métodos y control de calidad.
- Trazabilidad: `T08-E08-04` · `INF-A-FL-E08-04` · `PL-FL-E08-04-GA` · `PL-FL-E08-04-INT` · `GDD-FL-E08-04` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E08-05 — taller

- Servicio propuesto: Soporte de mantenimiento.
- Datos particulares requeridos: Capacidad de izaje; herramientas; áreas; servicios; seguridad.
- Información de entrada: Plan de mantenimiento y envolventes.
- Verificación propuesta: Inspección de instalaciones y equipos.
- Trazabilidad: `T08-E08-05` · `INF-A-FL-E08-05` · `PL-FL-E08-05-GA` · `PL-FL-E08-05-INT` · `GDD-FL-E08-05` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

#### FT-FL-E08-06 — sistemas de emergencia

- Servicio propuesto: Respuesta a emergencias.
- Datos particulares requeridos: Escenarios; cobertura; capacidad; autonomía; alarmas; accesos.
- Información de entrada: Evaluación de riesgos y plan de emergencias.
- Verificación propuesta: Pruebas funcionales y simulacros autorizados.
- Trazabilidad: `T08-E08-06` · `INF-A-FL-E08-06` · `PL-FL-E08-06-GA` · `PL-FL-E08-06-INT` · `GDD-FL-E08-06` (identificador documental propuesto).
- Responsable, fabricante/integrador, modelo, cantidad, valores nominales, revisión de oferta y aprobación: pendientes.

## 4. Plantilla común de ficha técnica

| Campo | Requisito |
|---|---|
| Identidad | Código FT, TAG, etapa, tecnología, origen, revisión, fecha y responsables |
| Servicio | Función, límites de suministro, entradas y salidas |
| Diseño | Capacidad nominal y máxima, rangos, condiciones ambientales, datos de alimentación y unidades |
| Configuración | Cantidad, fabricante/integrador, modelo, materiales, dimensiones, masa, envolvente y accesorios |
| Servicios | Potencia, tensión, aire, agua y otros consumos aplicables |
| Interfaces | Conexiones, cimentación, cargas, señales, comunicaciones y P&ID aplicable |
| Seguridad | Protecciones, evaluación de riesgos, aislamiento y requisitos legales aplicables |
| Mantenimiento | Accesibilidad, IOM, repuestos, consumibles y periodicidad aprobada |
| Suministro | Garantías, alcance, exclusiones, plazos y evidencia de oferta |
| Aceptación | Criterios cuantificados acordados, FAT/SAT o inspecciones aplicables, informes y desviaciones |
| Gobernanza | Fuente, versión, responsable, revisión y aprobación; justificar N/A |

## 5. Flujo de revisión propuesto

1. Emitir requerimiento conceptual y completar datos de proceso.
2. Solicitar documentación técnica al OEM, integrador o ingeniería responsable.
3. Comparar ofertas, aclarar interfaces y verificar diseño y riesgos.
4. Aprobar ficha y criterios de aceptación por disciplinas responsables.
5. Registrar FAT/SAT o inspecciones aplicables y actualizar expediente conforme a obra.

No declarar una ficha aprobada sin evidencia firmada. Mantener revisiones previas y vincular el TAG al gemelo documental. Los códigos INF y PL son requerimientos registrados, no pruebas de dibujos emitidos.

## 6. Fuentes y control de integridad

| Fuente | SHA-256 |
|---|---|
| FL_ACT_R00.md | `ead9769ececeeb161619b03b47ab2c34052635ef81da57e1707f01c76165bd3c` |
| FL_MASTER_001_R00.md | `430fbcf0a7a1d01ffca6e6351c4fb4be87b27a34f7e65180734550c9d03b9312` |
| FL_INF_R00.md | `dc2eb2874c1da7fdcadeb79b3a5307c0071025680e9f1db65456c9d94ff82424` |
| FL_PL_R00.md | `f242ab1fe5e83759764a44ae2c1311ed96586fdb1c18c97ae152b3965a4adef0` |

## 7. Validación documental

- 39 TAG y 39 códigos FT únicos; ocho etapas; correspondencia T08 conservada.
- 39 referencias de infografías y 78 referencias de planos comprobadas contra sus listados originales.
- No se verificaron fichas OEM emitidas, modelos, cantidades, garantías ni resultados FAT/SAT. Los datos particulares son propuestas para completar con ingeniería y ensayos.
- No se revisaron normas externas en esta revisión; su edición y aplicabilidad se deben confirmar.

## Anexo A. Registro original de activos (transcripción íntegra)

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

