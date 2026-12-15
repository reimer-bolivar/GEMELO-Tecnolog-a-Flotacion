---
title: Gemelos digitales documentales de la tecnología Flotación
codigo: GDD-FL-MASTER-001-R00
revision: R00
fecha: 2026-12-14
tecnologia: FL
origen: T08
capacidad_referencial_t_d_secas: 500
estado: conceptual_no_apto_para_construccion
idioma: es
---

# Gemelos digitales documentales — Flotación aurífera

## 1. Gobernanza y alcance

Repositorio oficial: [Tecnología Flotación](https://chatgpt.com/library/d/6b1af98d41308191b4b5d4a87972fd37). Repositorio derivado: [Lago de datos](https://chatgpt.com/library/d/6b205176d07c819184f66e5eada81aa6). Prevalecen los registros originales R00; las discrepancias se gestionan mediante revisión aprobada, sin alterar fuentes. Este documento crea expedientes digitales documentales, no simulaciones calibradas ni conexiones en vivo. Los 39 TAG representan posiciones documentales, no cantidades instaladas. El producto es concentrado Au/Ag, no doré.

## 2. Índice

- [Arquitectura](#3-arquitectura-y-modelo-de-información)
- [Inventario](#4-inventario-maestro)
- [Gemelo integral](#5-gemelo-integral-gdd-fl)
- [Expedientes por etapa y activo](#6-expedientes-por-etapa-y-activo)
- [Integración y ciclo de vida](#7-integración-y-ciclo-de-vida)
- [Validación](#8-validación-y-brechas)
- [Anexos originales](#9-anexos-originales)

## 3. Arquitectura y modelo de información

```mermaid
flowchart TD
  T[GDD-FL: Tecnología] --> E[8 gemelos de etapa]
  E --> A[39 gemelos de activos]
  A --> FT[39 fichas requeridas]
  A --> I[Infografías y planos de activo]
  E --> D[Infografías y planos de etapa]
  E --> B[Balances y laboratorio]
  T --> G[Gobernanza y revisiones]
  G --> E
```

Identidad estable: GDD-FL, GDD-FL-E##, GDD-FL-E##-##. La revisión pertenece al expediente, no a su identidad. Relaciones: `contiene`, `pertenece_a`, `requiere_documento`, `referencia_contextual`, `deriva_de`, `sustituye`. Un registro documental puede ser referenciado por varias entidades sin duplicar su identidad. Las relaciones directas se derivan del código exacto; las relaciones de balance y laboratorio se mantienen a nivel de etapa hasta validar asignaciones por equipo.

| Campo | Tipo / regla |
|---|---|
| id | texto único, estable |
| parent_id | referencia a entidad existente; nulo en raíz |
| tag | código oficial FL, cuando aplica |
| origen | T08 y TAG de origen cuando aplica |
| revision | R00, con historial inmutable |
| estado | conceptual / en revisión / aprobado / retirado |
| documento_id | código original de registro, sin renombrar |
| evidencia | fuente, versión, fecha, hash, responsable |
| cantidad, OEM, modelo, serie | nulo hasta evidencia aprobada |
| variable | unidad, ubicación, frecuencia, calidad y origen; nulo si no definido |
| aprobacion | responsable, fecha y evidencia; pendiente |

## 4. Inventario maestro

| Entidad | Cantidad |
|---|---:|
| Tecnología | 1 |
| Etapas | 8 |
| Activos | 39 |
| **Total gemelos documentales** | **48** |
| Fichas técnicas requeridas (no aprobadas) | 39 |
| Registros INF | 79 |
| Registros PL | 150 |
| Registros BAL | 40 |
| Registros LAB | 25 |

Los 333 registros de origen incluyen 39 ACT y 294 registros INF/PL/BAL/LAB; las 39 fichas requeridas son referencias asociadas, no documentos certificados adicionales.

| Etapa | Nombre | Activos | INF | PL | BAL | LAB |
|---|---|---:|---:|---:|---:|---:|
| FL-E01 | Recepción y alimentación | 4 | 9 | 17 | 5 | 2 |
| FL-E02 | Trituración y cribado | 5 | 10 | 19 | 5 | 2 |
| FL-E03 | Molienda y clasificación | 5 | 10 | 19 | 5 | 3 |
| FL-E04 | Acondicionamiento de pulpa | 4 | 9 | 17 | 5 | 2 |
| FL-E05 | Flotación rougher–scavenger–cleaner | 5 | 10 | 19 | 5 | 6 |
| FL-E06 | Espesamiento, filtrado y despacho de concentrado | 5 | 10 | 19 | 5 | 3 |
| FL-E07 | Relaves y agua | 5 | 10 | 19 | 5 | 4 |
| FL-E08 | Servicios transversales | 6 | 11 | 21 | 5 | 3 |

## 5. Gemelo integral GDD-FL

**Padre:** ninguno. **Origen:** T08. **Estado:** conceptual.

### Alcance y marco doctoral
Base: inventario T08 del proyecto y lámina solución 1 aportada. La pregunta es cómo la mineralogía, liberación y arquitectura rougher–scavenger–cleaner afectan la relación ley-recuperación, agua, energía y valor neto del concentrado. Hipótesis contrastable: la optimización por dominios supera un esquema uniforme. Diseño: campañas por dominio, ensayos de flotación batch y ciclo cerrado, replicación, balances reconciliados, análisis de sensibilidad y evaluación económica con términos comerciales reales. No hay resultados experimentales.

### Arquitectura
ROM → trituración/cribado → molienda/clasificación → acondicionamiento → rougher. Concentrado rougher → cleaner → espesamiento/filtrado/despacho. Cola rougher → scavenger → relave final; retornos de cleaner y scavenger a puntos que deben validarse. Relaves → acondicionamiento y recuperación de agua. Servicios a todas las áreas. Producto: concentrado Au/Ag, no doré.

### Auditoría de la lámina
La lámina solución 1 muestra 500 t/d a 2 g/t (1 kg Au/d, no 1.000 kg/d). Su concentrado de 12,5 t/d a 80 g/t contiene ya 1 kg/d, incompatible con colas de 487,5 t/d a 0,03 g/t sin corregir el balance. El caso de 5 g/t del catálogo se usa únicamente como escenario ilustrativo. La lámina distingue Cleaner I/II; el inventario T08 agrupa celdas cleaner en una sola posición documental, sin fijar cantidad.

### Gobernanza
FL-E## identifica etapa; FL-E##-## activo; FT- ficha; INF, PL, BAL y LAB registros. Conservar origen T08. No duplicar activos compartidos; revisión R00 propuesta, responsable y aprobación pendientes. Los registros son listas, no dibujos ni fichas OEM certificadas.


### Reconciliación ilustrativa

A 500 t/d secas y 2 g/t Au, la alimentación contiene 1.000 g Au/d. Para 12,5 t/d de concentrado y 487,5 t/d de relave a 0,03 g/t, el relave contiene 14,625 g/d y el concentrado 985,375 g/d; ley reconciliada 78,83 g/t, recuperación 98,5375 %. Es un cierre aritmético hipotético, no un resultado de pruebas. No utilizar para diseño ni garantías.

### Interfaz documental integral

- Ebook: [05 Ebook y capítulos](https://chatgpt.com/library/d/6b20517d096481918c08b509c951a1c0).
- Tesis: [08 Tesis doctoral](https://chatgpt.com/library/d/6b20532a6da081918cebe78d17bf2d47).
- Activos: [09 Activos físicos](https://chatgpt.com/library/d/6b2053d2dba0819186babe50c0ac0b2e).
- Infografías: [10 Infografías](https://chatgpt.com/library/d/6b20545b76dc81918c053bd904652569).

## 6. Expedientes por etapa y activo

Cada expediente de etapa contiene las secciones funcionales del capítulo original y referencias de documentos. Las fichas de activos son expedientes mínimos individualizados; no reemplazan datos OEM.

### GDD-FL-E01 — Recepción y alimentación

**Padre:** GDD-FL. **Origen:** T08-E01. **Revisión:** R00.

#### Objetivo y principio
Recepción, segregación por dominio y alimentación estable; controlar segregación de gruesos y efecto pepita.

#### Interfaces
ROM y mineral dosificado.

#### Selección y diseño experimental
Humedad, ley por dominio, distribución granulométrica, variabilidad de tonelaje. Comparar dominios con replicación; cuantificar incertidumbre y evitar extrapolar ensayos sin validación.

#### Instrumentación y control
Pesaje, nivel de tolva, disponibilidad de alimentador. Definir rangos y alarmas en ingeniería de detalle.

#### Mantenimiento y seguridad
Desgaste, atrapamientos, tránsito y polvo. Revisión de riesgos y procedimientos autorizados.

#### Documentos de etapa (referencias de registro, no entregables aprobados)

**INF**
- `INF-FL-E01-01` — Layout funcional: Recepción y alimentación
- `INF-FL-E01-02` — Diagrama de interfaces: Recepción y alimentación
- `INF-FL-E01-03` — Inventario y ubicación de activos: Recepción y alimentación
- `INF-FL-E01-04` — Control y seguridad: Recepción y alimentación
- `INF-FL-E01-05` — Balance y puntos de muestreo: Recepción y alimentación

**PL**
- `PL-FL-E01-BFD` — Diagrama de bloques: Recepción y alimentación
- `PL-FL-E01-PFD` — Flujo y corrientes: Recepción y alimentación
- `PL-FL-E01-LAY` — Arreglo general: Recepción y alimentación
- `PL-FL-E01-PID` — Tuberías e instrumentación, si aplica: Recepción y alimentación
- `PL-FL-E01-MEC` — Montaje mecánico: Recepción y alimentación
- `PL-FL-E01-CIV` — Implantación civil: Recepción y alimentación
- `PL-FL-E01-ELE` — Distribución eléctrica: Recepción y alimentación
- `PL-FL-E01-ICA` — Arquitectura de control: Recepción y alimentación
- `PL-FL-E01-HSE` — Seguridad y evacuación: Recepción y alimentación

**BAL**
- `BAL-FL-E01-01` — Masa seca y húmeda; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E01-02` — Inventario y flujo de Au/Ag; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E01-03` — Agua y recirculaciones; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E01-04` — Inventario de acopio y variación de humedad; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E01-05` — Homogeneidad de alimentación; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

**LAB**
- `LAB-FL-E01-01` — ROM por lote: Au/Ag, humedad y granulometría. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E01-02` — Mineral dosificado: Au/Ag y masa de referencia. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

#### Gemelos individuales de activos

##### GDD-FL-E01-01 — Patio ROM

| Campo | Valor |
|---|---|
| TAG | FL-E01-01 |
| Padre | GDD-FL-E01 |
| Origen | T08-E01-01 |
| Ficha requerida | FT-FL-E01-01 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E01-01 (registro) |
| Planos de activo | PL-FL-E01-01-GA, PL-FL-E01-01-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E01-02 — tolva

| Campo | Valor |
|---|---|
| TAG | FL-E01-02 |
| Padre | GDD-FL-E01 |
| Origen | T08-E01-02 |
| Ficha requerida | FT-FL-E01-02 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E01-02 (registro) |
| Planos de activo | PL-FL-E01-02-GA, PL-FL-E01-02-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E01-03 — alimentador

| Campo | Valor |
|---|---|
| TAG | FL-E01-03 |
| Padre | GDD-FL-E01 |
| Origen | T08-E01-03 |
| Ficha requerida | FT-FL-E01-03 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E01-03 (registro) |
| Planos de activo | PL-FL-E01-03-GA, PL-FL-E01-03-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E01-04 — báscula

| Campo | Valor |
|---|---|
| TAG | FL-E01-04 |
| Padre | GDD-FL-E01 |
| Origen | T08-E01-04 |
| Ficha requerida | FT-FL-E01-04 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E01-04 (registro) |
| Planos de activo | PL-FL-E01-04-GA, PL-FL-E01-04-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

### GDD-FL-E02 — Trituración y cribado

**Padre:** GDD-FL. **Origen:** T08-E02. **Revisión:** R00.

#### Objetivo y principio
Reducción de tamaño y clasificación; el sobretamaño retorna al circuito, no es pérdida final.

#### Interfaces
Mineral dosificado → triturado y retorno de sobretamaño.

#### Selección y diseño experimental
Competencia, abrasividad, tamaño máximo, distribución del producto. Comparar dominios con replicación; cuantificar incertidumbre y evitar extrapolar ensayos sin validación.

#### Instrumentación y control
Potencia, estado de criba, detector de metales. Definir rangos y alarmas en ingeniería de detalle.

#### Mantenimiento y seguridad
Bloqueo de energías, desgaste de mandíbulas y mallas, polvo. Revisión de riesgos y procedimientos autorizados.

#### Documentos de etapa (referencias de registro, no entregables aprobados)

**INF**
- `INF-FL-E02-01` — Layout funcional: Trituración y cribado
- `INF-FL-E02-02` — Diagrama de interfaces: Trituración y cribado
- `INF-FL-E02-03` — Inventario y ubicación de activos: Trituración y cribado
- `INF-FL-E02-04` — Control y seguridad: Trituración y cribado
- `INF-FL-E02-05` — Balance y puntos de muestreo: Trituración y cribado

**PL**
- `PL-FL-E02-BFD` — Diagrama de bloques: Trituración y cribado
- `PL-FL-E02-PFD` — Flujo y corrientes: Trituración y cribado
- `PL-FL-E02-LAY` — Arreglo general: Trituración y cribado
- `PL-FL-E02-PID` — Tuberías e instrumentación, si aplica: Trituración y cribado
- `PL-FL-E02-MEC` — Montaje mecánico: Trituración y cribado
- `PL-FL-E02-CIV` — Implantación civil: Trituración y cribado
- `PL-FL-E02-ELE` — Distribución eléctrica: Trituración y cribado
- `PL-FL-E02-ICA` — Arquitectura de control: Trituración y cribado
- `PL-FL-E02-HSE` — Seguridad y evacuación: Trituración y cribado

**BAL**
- `BAL-FL-E02-01` — Masa seca y húmeda; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E02-02` — Inventario y flujo de Au/Ag; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E02-03` — Agua y recirculaciones; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E02-04` — Carga circulante de trituración; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E02-05` — Distribución granulométrica y rendimiento; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

**LAB**
- `LAB-FL-E02-01` — Alimentación y producto: granulometría, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E02-02` — Retorno de criba: granulometría y masa. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

#### Gemelos individuales de activos

##### GDD-FL-E02-01 — Trituradora primaria

| Campo | Valor |
|---|---|
| TAG | FL-E02-01 |
| Padre | GDD-FL-E02 |
| Origen | T08-E02-01 |
| Ficha requerida | FT-FL-E02-01 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E02-01 (registro) |
| Planos de activo | PL-FL-E02-01-GA, PL-FL-E02-01-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E02-02 — trituradora secundaria

| Campo | Valor |
|---|---|
| TAG | FL-E02-02 |
| Padre | GDD-FL-E02 |
| Origen | T08-E02-02 |
| Ficha requerida | FT-FL-E02-02 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E02-02 (registro) |
| Planos de activo | PL-FL-E02-02-GA, PL-FL-E02-02-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E02-03 — criba

| Campo | Valor |
|---|---|
| TAG | FL-E02-03 |
| Padre | GDD-FL-E02 |
| Origen | T08-E02-03 |
| Ficha requerida | FT-FL-E02-03 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E02-03 (registro) |
| Planos de activo | PL-FL-E02-03-GA, PL-FL-E02-03-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E02-04 — transportador

| Campo | Valor |
|---|---|
| TAG | FL-E02-04 |
| Padre | GDD-FL-E02 |
| Origen | T08-E02-04 |
| Ficha requerida | FT-FL-E02-04 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E02-04 (registro) |
| Planos de activo | PL-FL-E02-04-GA, PL-FL-E02-04-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E02-05 — detector de metales

| Campo | Valor |
|---|---|
| TAG | FL-E02-05 |
| Padre | GDD-FL-E02 |
| Origen | T08-E02-05 |
| Ficha requerida | FT-FL-E02-05 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E02-05 (registro) |
| Planos de activo | PL-FL-E02-05-GA, PL-FL-E02-05-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

### GDD-FL-E03 — Molienda y clasificación

**Padre:** GDD-FL. **Origen:** T08-E03. **Revisión:** R00.

#### Objetivo y principio
Liberación mineralógica mediante molienda y clasificación; evaluar recuperación frente a energía y generación de finos.

#### Interfaces
Triturado y agua → rebose de clasificación; retorno interno de gruesos.

#### Selección y diseño experimental
P80, liberación de oro y sulfuros, dureza, viscosidad. Comparar dominios con replicación; cuantificar incertidumbre y evitar extrapolar ensayos sin validación.

#### Instrumentación y control
Densidad, caudal, potencia, presión de clasificación. Definir rangos y alarmas en ingeniería de detalle.

#### Mantenimiento y seguridad
Revestimientos, bombas, aislamiento y derrames. Revisión de riesgos y procedimientos autorizados.

#### Documentos de etapa (referencias de registro, no entregables aprobados)

**INF**
- `INF-FL-E03-01` — Layout funcional: Molienda y clasificación
- `INF-FL-E03-02` — Diagrama de interfaces: Molienda y clasificación
- `INF-FL-E03-03` — Inventario y ubicación de activos: Molienda y clasificación
- `INF-FL-E03-04` — Control y seguridad: Molienda y clasificación
- `INF-FL-E03-05` — Balance y puntos de muestreo: Molienda y clasificación

**PL**
- `PL-FL-E03-BFD` — Diagrama de bloques: Molienda y clasificación
- `PL-FL-E03-PFD` — Flujo y corrientes: Molienda y clasificación
- `PL-FL-E03-LAY` — Arreglo general: Molienda y clasificación
- `PL-FL-E03-PID` — Tuberías e instrumentación, si aplica: Molienda y clasificación
- `PL-FL-E03-MEC` — Montaje mecánico: Molienda y clasificación
- `PL-FL-E03-CIV` — Implantación civil: Molienda y clasificación
- `PL-FL-E03-ELE` — Distribución eléctrica: Molienda y clasificación
- `PL-FL-E03-ICA` — Arquitectura de control: Molienda y clasificación
- `PL-FL-E03-HSE` — Seguridad y evacuación: Molienda y clasificación

**BAL**
- `BAL-FL-E03-01` — Masa seca y húmeda; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E03-02` — Inventario y flujo de Au/Ag; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E03-03` — Agua y recirculaciones; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E03-04` — Carga circulante y partición granulométrica; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E03-05` — Energía específica y liberación; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

**LAB**
- `LAB-FL-E03-01` — Alimentación de molino: granulometría y Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E03-02` — Rebose y descarga de ciclón: granulometría, sólidos y Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E03-03` — Muestra mineralógica por fracciones. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

#### Gemelos individuales de activos

##### GDD-FL-E03-01 — Molino

| Campo | Valor |
|---|---|
| TAG | FL-E03-01 |
| Padre | GDD-FL-E03 |
| Origen | T08-E03-01 |
| Ficha requerida | FT-FL-E03-01 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E03-01 (registro) |
| Planos de activo | PL-FL-E03-01-GA, PL-FL-E03-01-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E03-02 — hidrociclones

| Campo | Valor |
|---|---|
| TAG | FL-E03-02 |
| Padre | GDD-FL-E03 |
| Origen | T08-E03-02 |
| Ficha requerida | FT-FL-E03-02 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E03-02 (registro) |
| Planos de activo | PL-FL-E03-02-GA, PL-FL-E03-02-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E03-03 — bomba de pulpa

| Campo | Valor |
|---|---|
| TAG | FL-E03-03 |
| Padre | GDD-FL-E03 |
| Origen | T08-E03-03 |
| Ficha requerida | FT-FL-E03-03 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E03-03 (registro) |
| Planos de activo | PL-FL-E03-03-GA, PL-FL-E03-03-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E03-04 — sumidero

| Campo | Valor |
|---|---|
| TAG | FL-E03-04 |
| Padre | GDD-FL-E03 |
| Origen | T08-E03-04 |
| Ficha requerida | FT-FL-E03-04 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E03-04 (registro) |
| Planos de activo | PL-FL-E03-04-GA, PL-FL-E03-04-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E03-05 — instrumentación de densidad

| Campo | Valor |
|---|---|
| TAG | FL-E03-05 |
| Padre | GDD-FL-E03 |
| Origen | T08-E03-05 |
| Ficha requerida | FT-FL-E03-05 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E03-05 (registro) |
| Planos de activo | PL-FL-E03-05-GA, PL-FL-E03-05-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

### GDD-FL-E04 — Acondicionamiento de pulpa

**Padre:** GDD-FL. **Origen:** T08-E04. **Revisión:** R00.

#### Objetivo y principio
Preparar propiedades de superficie y dispersión de pulpa para separación selectiva; selección de reactivos mediante ensayos autorizados.

#### Interfaces
Pulpa clasificada, agua e insumos → pulpa acondicionada.

#### Selección y diseño experimental
Mineralogía, química del agua, consumo específico, compatibilidad de insumos. Comparar dominios con replicación; cuantificar incertidumbre y evitar extrapolar ensayos sin validación.

#### Instrumentación y control
Nivel, densidad, pH, caudal y registro de dosificación. Definir rangos y alarmas en ingeniería de detalle.

#### Mantenimiento y seguridad
Contención, ventilación, SDS y segregación de insumos. Revisión de riesgos y procedimientos autorizados.

#### Documentos de etapa (referencias de registro, no entregables aprobados)

**INF**
- `INF-FL-E04-01` — Layout funcional: Acondicionamiento de pulpa
- `INF-FL-E04-02` — Diagrama de interfaces: Acondicionamiento de pulpa
- `INF-FL-E04-03` — Inventario y ubicación de activos: Acondicionamiento de pulpa
- `INF-FL-E04-04` — Control y seguridad: Acondicionamiento de pulpa
- `INF-FL-E04-05` — Balance y puntos de muestreo: Acondicionamiento de pulpa

**PL**
- `PL-FL-E04-BFD` — Diagrama de bloques: Acondicionamiento de pulpa
- `PL-FL-E04-PFD` — Flujo y corrientes: Acondicionamiento de pulpa
- `PL-FL-E04-LAY` — Arreglo general: Acondicionamiento de pulpa
- `PL-FL-E04-PID` — Tuberías e instrumentación, si aplica: Acondicionamiento de pulpa
- `PL-FL-E04-MEC` — Montaje mecánico: Acondicionamiento de pulpa
- `PL-FL-E04-CIV` — Implantación civil: Acondicionamiento de pulpa
- `PL-FL-E04-ELE` — Distribución eléctrica: Acondicionamiento de pulpa
- `PL-FL-E04-ICA` — Arquitectura de control: Acondicionamiento de pulpa
- `PL-FL-E04-HSE` — Seguridad y evacuación: Acondicionamiento de pulpa

**BAL**
- `BAL-FL-E04-01` — Masa seca y húmeda; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E04-02` — Inventario y flujo de Au/Ag; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E04-03` — Agua y recirculaciones; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E04-04` — Inventario y consumo de insumos; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E04-05` — Balance de agua de acondicionamiento; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

**LAB**
- `LAB-FL-E04-01` — Pulpa entrada/salida: sólidos, pH, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E04-02` — Agua de proceso: química y especies relevantes. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

#### Gemelos individuales de activos

##### GDD-FL-E04-01 — Tanque agitado

| Campo | Valor |
|---|---|
| TAG | FL-E04-01 |
| Padre | GDD-FL-E04 |
| Origen | T08-E04-01 |
| Ficha requerida | FT-FL-E04-01 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E04-01 (registro) |
| Planos de activo | PL-FL-E04-01-GA, PL-FL-E04-01-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E04-02 — bombas dosificadoras

| Campo | Valor |
|---|---|
| TAG | FL-E04-02 |
| Padre | GDD-FL-E04 |
| Origen | T08-E04-02 |
| Ficha requerida | FT-FL-E04-02 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E04-02 (registro) |
| Planos de activo | PL-FL-E04-02-GA, PL-FL-E04-02-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E04-03 — instrumentos

| Campo | Valor |
|---|---|
| TAG | FL-E04-03 |
| Padre | GDD-FL-E04 |
| Origen | T08-E04-03 |
| Ficha requerida | FT-FL-E04-03 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E04-03 (registro) |
| Planos de activo | PL-FL-E04-03-GA, PL-FL-E04-03-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E04-04 — contención

| Campo | Valor |
|---|---|
| TAG | FL-E04-04 |
| Padre | GDD-FL-E04 |
| Origen | T08-E04-04 |
| Ficha requerida | FT-FL-E04-04 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E04-04 (registro) |
| Planos de activo | PL-FL-E04-04-GA, PL-FL-E04-04-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

### GDD-FL-E05 — Flotación rougher–scavenger–cleaner

**Padre:** GDD-FL. **Origen:** T08-E05. **Revisión:** R00.

#### Objetivo y principio
Separación por adhesión selectiva a burbujas. Rougher prioriza captura, scavenger recupera remanentes, cleaner mejora ley. Retornos se definen mediante ensayos de ciclo cerrado.

#### Interfaces
Pulpa acondicionada y aire → concentrado final y colas; retornos internos.

#### Selección y diseño experimental
Cinética, recuperación, ley, rendimiento másico, selectividad y mineralogía. Comparar dominios con replicación; cuantificar incertidumbre y evitar extrapolar ensayos sin validación.

#### Instrumentación y control
Caudal de aire, nivel de pulpa, espuma, densidad y estado de bombas. Definir rangos y alarmas en ingeniería de detalle.

#### Mantenimiento y seguridad
Inspección de mecanismos, sopladores y canaletas; guardas y plataformas. Revisión de riesgos y procedimientos autorizados.

#### Documentos de etapa (referencias de registro, no entregables aprobados)

**INF**
- `INF-FL-E05-01` — Layout funcional: Flotación rougher–scavenger–cleaner
- `INF-FL-E05-02` — Diagrama de interfaces: Flotación rougher–scavenger–cleaner
- `INF-FL-E05-03` — Inventario y ubicación de activos: Flotación rougher–scavenger–cleaner
- `INF-FL-E05-04` — Control y seguridad: Flotación rougher–scavenger–cleaner
- `INF-FL-E05-05` — Balance y puntos de muestreo: Flotación rougher–scavenger–cleaner

**PL**
- `PL-FL-E05-BFD` — Diagrama de bloques: Flotación rougher–scavenger–cleaner
- `PL-FL-E05-PFD` — Flujo y corrientes: Flotación rougher–scavenger–cleaner
- `PL-FL-E05-LAY` — Arreglo general: Flotación rougher–scavenger–cleaner
- `PL-FL-E05-PID` — Tuberías e instrumentación, si aplica: Flotación rougher–scavenger–cleaner
- `PL-FL-E05-MEC` — Montaje mecánico: Flotación rougher–scavenger–cleaner
- `PL-FL-E05-CIV` — Implantación civil: Flotación rougher–scavenger–cleaner
- `PL-FL-E05-ELE` — Distribución eléctrica: Flotación rougher–scavenger–cleaner
- `PL-FL-E05-ICA` — Arquitectura de control: Flotación rougher–scavenger–cleaner
- `PL-FL-E05-HSE` — Seguridad y evacuación: Flotación rougher–scavenger–cleaner

**BAL**
- `BAL-FL-E05-01` — Masa seca y húmeda; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E05-02` — Inventario y flujo de Au/Ag; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E05-03` — Agua y recirculaciones; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E05-04` — Recuperación y rendimiento rougher/scavenger/cleaner; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E05-05` — Carga de retornos y recuperación global reconciliada; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

**LAB**
- `LAB-FL-E05-01` — Alimentación rougher: sólidos, Au/Ag, mineralogía. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-02` — Concentrado y cola rougher: masa, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-03` — Concentrado y cola scavenger: masa, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-04` — Concentrado y cola cleaner: masa, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-05` — Concentrado final y relave final: ley y humedad/sólidos. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-06` — Ensayos cinéticos y de ciclo cerrado: curva ley-recuperación. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

#### Gemelos individuales de activos

##### GDD-FL-E05-01 — Celdas rougher

| Campo | Valor |
|---|---|
| TAG | FL-E05-01 |
| Padre | GDD-FL-E05 |
| Origen | T08-E05-01 |
| Ficha requerida | FT-FL-E05-01 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E05-01 (registro) |
| Planos de activo | PL-FL-E05-01-GA, PL-FL-E05-01-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E05-02 — celdas scavenger

| Campo | Valor |
|---|---|
| TAG | FL-E05-02 |
| Padre | GDD-FL-E05 |
| Origen | T08-E05-02 |
| Ficha requerida | FT-FL-E05-02 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E05-02 (registro) |
| Planos de activo | PL-FL-E05-02-GA, PL-FL-E05-02-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E05-03 — celdas cleaner

| Campo | Valor |
|---|---|
| TAG | FL-E05-03 |
| Padre | GDD-FL-E05 |
| Origen | T08-E05-03 |
| Ficha requerida | FT-FL-E05-03 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E05-03 (registro) |
| Planos de activo | PL-FL-E05-03-GA, PL-FL-E05-03-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E05-04 — soplador

| Campo | Valor |
|---|---|
| TAG | FL-E05-04 |
| Padre | GDD-FL-E05 |
| Origen | T08-E05-04 |
| Ficha requerida | FT-FL-E05-04 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E05-04 (registro) |
| Planos de activo | PL-FL-E05-04-GA, PL-FL-E05-04-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E05-05 — bombas

| Campo | Valor |
|---|---|
| TAG | FL-E05-05 |
| Padre | GDD-FL-E05 |
| Origen | T08-E05-05 |
| Ficha requerida | FT-FL-E05-05 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E05-05 (registro) |
| Planos de activo | PL-FL-E05-05-GA, PL-FL-E05-05-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

### GDD-FL-E06 — Espesamiento, filtrado y despacho de concentrado

**Padre:** GDD-FL. **Origen:** T08-E06. **Revisión:** R00.

#### Objetivo y principio
Separación sólido-líquido y control de humedad comercial; el concentrado no equivale a doré.

#### Interfaces
Concentrado húmedo → torta, filtrado y despacho.

#### Selección y diseño experimental
Sedimentación, filtrabilidad, humedad, impurezas y condiciones de venta. Comparar dominios con replicación; cuantificar incertidumbre y evitar extrapolar ensayos sin validación.

#### Instrumentación y control
Nivel, turbidez, presión diferencial, pesaje. Definir rangos y alarmas en ingeniería de detalle.

#### Mantenimiento y seguridad
Aislamiento de equipos, partes móviles, polvo y custodia. Revisión de riesgos y procedimientos autorizados.

#### Documentos de etapa (referencias de registro, no entregables aprobados)

**INF**
- `INF-FL-E06-01` — Layout funcional: Espesamiento, filtrado y despacho de concentrado
- `INF-FL-E06-02` — Diagrama de interfaces: Espesamiento, filtrado y despacho de concentrado
- `INF-FL-E06-03` — Inventario y ubicación de activos: Espesamiento, filtrado y despacho de concentrado
- `INF-FL-E06-04` — Control y seguridad: Espesamiento, filtrado y despacho de concentrado
- `INF-FL-E06-05` — Balance y puntos de muestreo: Espesamiento, filtrado y despacho de concentrado

**PL**
- `PL-FL-E06-BFD` — Diagrama de bloques: Espesamiento, filtrado y despacho de concentrado
- `PL-FL-E06-PFD` — Flujo y corrientes: Espesamiento, filtrado y despacho de concentrado
- `PL-FL-E06-LAY` — Arreglo general: Espesamiento, filtrado y despacho de concentrado
- `PL-FL-E06-PID` — Tuberías e instrumentación, si aplica: Espesamiento, filtrado y despacho de concentrado
- `PL-FL-E06-MEC` — Montaje mecánico: Espesamiento, filtrado y despacho de concentrado
- `PL-FL-E06-CIV` — Implantación civil: Espesamiento, filtrado y despacho de concentrado
- `PL-FL-E06-ELE` — Distribución eléctrica: Espesamiento, filtrado y despacho de concentrado
- `PL-FL-E06-ICA` — Arquitectura de control: Espesamiento, filtrado y despacho de concentrado
- `PL-FL-E06-HSE` — Seguridad y evacuación: Espesamiento, filtrado y despacho de concentrado

**BAL**
- `BAL-FL-E06-01` — Masa seca y húmeda; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E06-02` — Inventario y flujo de Au/Ag; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E06-03` — Agua y recirculaciones; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E06-04` — Pérdidas metálicas en rebose y filtrado; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E06-05` — Masa seca comercial y conciliación de despacho; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

**LAB**
- `LAB-FL-E06-01` — Concentrado antes de espesamiento: Au/Ag y sólidos. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E06-02` — Torta por lote: humedad, Au/Ag e impurezas. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E06-03` — Rebose y filtrado: sólidos y Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

#### Gemelos individuales de activos

##### GDD-FL-E06-01 — Espesador

| Campo | Valor |
|---|---|
| TAG | FL-E06-01 |
| Padre | GDD-FL-E06 |
| Origen | T08-E06-01 |
| Ficha requerida | FT-FL-E06-01 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E06-01 (registro) |
| Planos de activo | PL-FL-E06-01-GA, PL-FL-E06-01-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E06-02 — filtro prensa

| Campo | Valor |
|---|---|
| TAG | FL-E06-02 |
| Padre | GDD-FL-E06 |
| Origen | T08-E06-02 |
| Ficha requerida | FT-FL-E06-02 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E06-02 (registro) |
| Planos de activo | PL-FL-E06-02-GA, PL-FL-E06-02-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E06-03 — tanque

| Campo | Valor |
|---|---|
| TAG | FL-E06-03 |
| Padre | GDD-FL-E06 |
| Origen | T08-E06-03 |
| Ficha requerida | FT-FL-E06-03 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E06-03 (registro) |
| Planos de activo | PL-FL-E06-03-GA, PL-FL-E06-03-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E06-04 — báscula

| Campo | Valor |
|---|---|
| TAG | FL-E06-04 |
| Padre | GDD-FL-E06 |
| Origen | T08-E06-04 |
| Ficha requerida | FT-FL-E06-04 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E06-04 (registro) |
| Planos de activo | PL-FL-E06-04-GA, PL-FL-E06-04-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E06-05 — almacén

| Campo | Valor |
|---|---|
| TAG | FL-E06-05 |
| Padre | GDD-FL-E06 |
| Origen | T08-E06-05 |
| Ficha requerida | FT-FL-E06-05 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E06-05 (registro) |
| Planos de activo | PL-FL-E06-05-GA, PL-FL-E06-05-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

### GDD-FL-E07 — Relaves y agua

**Padre:** GDD-FL. **Origen:** T08-E07. **Revisión:** R00.

#### Objetivo y principio
Gestión de relaves y recuperación de agua; selección de disposición a partir de geotecnia, geoquímica y permisos.

#### Interfaces
Colas y retornos compatibles → relave acondicionado y agua recuperada.

#### Selección y diseño experimental
Sedimentación, filtrabilidad, potencial de drenaje ácido, calidad del agua. Comparar dominios con replicación; cuantificar incertidumbre y evitar extrapolar ensayos sin validación.

#### Instrumentación y control
Caudal, densidad, turbidez, nivel y monitoreo de instalación. Definir rangos y alarmas en ingeniería de detalle.

#### Mantenimiento y seguridad
Estabilidad, inspecciones, contingencias y control de exposición. Revisión de riesgos y procedimientos autorizados.

#### Documentos de etapa (referencias de registro, no entregables aprobados)

**INF**
- `INF-FL-E07-01` — Layout funcional: Relaves y agua
- `INF-FL-E07-02` — Diagrama de interfaces: Relaves y agua
- `INF-FL-E07-03` — Inventario y ubicación de activos: Relaves y agua
- `INF-FL-E07-04` — Control y seguridad: Relaves y agua
- `INF-FL-E07-05` — Balance y puntos de muestreo: Relaves y agua

**PL**
- `PL-FL-E07-BFD` — Diagrama de bloques: Relaves y agua
- `PL-FL-E07-PFD` — Flujo y corrientes: Relaves y agua
- `PL-FL-E07-LAY` — Arreglo general: Relaves y agua
- `PL-FL-E07-PID` — Tuberías e instrumentación, si aplica: Relaves y agua
- `PL-FL-E07-MEC` — Montaje mecánico: Relaves y agua
- `PL-FL-E07-CIV` — Implantación civil: Relaves y agua
- `PL-FL-E07-ELE` — Distribución eléctrica: Relaves y agua
- `PL-FL-E07-ICA` — Arquitectura de control: Relaves y agua
- `PL-FL-E07-HSE` — Seguridad y evacuación: Relaves y agua

**BAL**
- `BAL-FL-E07-01` — Masa seca y húmeda; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E07-02` — Inventario y flujo de Au/Ag; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E07-03` — Agua y recirculaciones; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E07-04` — Balance de agua y recuperación de agua; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E07-05` — Inventario de relaves y pérdidas de Au/Ag; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

**LAB**
- `LAB-FL-E07-01` — Relave final: Au/Ag, sólidos, mineralogía. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E07-02` — Agua recuperada: calidad y sólidos. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E07-03` — Relave para caracterización geoquímica y geotécnica. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E07-04` — Descargas autorizadas: parámetros según permiso. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

#### Gemelos individuales de activos

##### GDD-FL-E07-01 — Espesador

| Campo | Valor |
|---|---|
| TAG | FL-E07-01 |
| Padre | GDD-FL-E07 |
| Origen | T08-E07-01 |
| Ficha requerida | FT-FL-E07-01 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E07-01 (registro) |
| Planos de activo | PL-FL-E07-01-GA, PL-FL-E07-01-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E07-02 — filtro

| Campo | Valor |
|---|---|
| TAG | FL-E07-02 |
| Padre | GDD-FL-E07 |
| Origen | T08-E07-02 |
| Ficha requerida | FT-FL-E07-02 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E07-02 (registro) |
| Planos de activo | PL-FL-E07-02-GA, PL-FL-E07-02-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E07-03 — bombas

| Campo | Valor |
|---|---|
| TAG | FL-E07-03 |
| Padre | GDD-FL-E07 |
| Origen | T08-E07-03 |
| Ficha requerida | FT-FL-E07-03 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E07-03 (registro) |
| Planos de activo | PL-FL-E07-03-GA, PL-FL-E07-03-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E07-04 — tanque de agua recuperada

| Campo | Valor |
|---|---|
| TAG | FL-E07-04 |
| Padre | GDD-FL-E07 |
| Origen | T08-E07-04 |
| Ficha requerida | FT-FL-E07-04 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E07-04 (registro) |
| Planos de activo | PL-FL-E07-04-GA, PL-FL-E07-04-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E07-05 — instalación de relaves

| Campo | Valor |
|---|---|
| TAG | FL-E07-05 |
| Padre | GDD-FL-E07 |
| Origen | T08-E07-05 |
| Ficha requerida | FT-FL-E07-05 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E07-05 (registro) |
| Planos de activo | PL-FL-E07-05-GA, PL-FL-E07-05-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

### GDD-FL-E08 — Servicios transversales

**Padre:** GDD-FL. **Origen:** T08-E08. **Revisión:** R00.

#### Objetivo y principio
Soporte transversal de disponibilidad, laboratorio, control y seguridad; no constituye una etapa metalúrgica en serie.

#### Interfaces
Energía, agua, insumos y datos → servicios a las demás etapas.

#### Selección y diseño experimental
Confiabilidad, mantenibilidad, capacidad de servicios y calidad metrológica. Comparar dominios con replicación; cuantificar incertidumbre y evitar extrapolar ensayos sin validación.

#### Instrumentación y control
MCC, PLC/SCADA, alarmas, calibración y registro histórico. Definir rangos y alarmas en ingeniería de detalle.

#### Mantenimiento y seguridad
LOTO, emergencias, ciberseguridad, competencias y mantenimiento. Revisión de riesgos y procedimientos autorizados.

#### Documentos de etapa (referencias de registro, no entregables aprobados)

**INF**
- `INF-FL-E08-01` — Layout funcional: Servicios transversales
- `INF-FL-E08-02` — Diagrama de interfaces: Servicios transversales
- `INF-FL-E08-03` — Inventario y ubicación de activos: Servicios transversales
- `INF-FL-E08-04` — Control y seguridad: Servicios transversales
- `INF-FL-E08-05` — Balance y puntos de muestreo: Servicios transversales

**PL**
- `PL-FL-E08-BFD` — Diagrama de bloques: Servicios transversales
- `PL-FL-E08-PFD` — Flujo y corrientes: Servicios transversales
- `PL-FL-E08-LAY` — Arreglo general: Servicios transversales
- `PL-FL-E08-PID` — Tuberías e instrumentación, si aplica: Servicios transversales
- `PL-FL-E08-MEC` — Montaje mecánico: Servicios transversales
- `PL-FL-E08-CIV` — Implantación civil: Servicios transversales
- `PL-FL-E08-ELE` — Distribución eléctrica: Servicios transversales
- `PL-FL-E08-ICA` — Arquitectura de control: Servicios transversales
- `PL-FL-E08-HSE` — Seguridad y evacuación: Servicios transversales

**BAL**
- `BAL-FL-E08-01` — Masa seca y húmeda; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E08-02` — Inventario y flujo de Au/Ag; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E08-03` — Agua y recirculaciones; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E08-04` — Consumo de servicios y distribución; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E08-05` — Disponibilidad y conciliación de inventarios auxiliares; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

**LAB**
- `LAB-FL-E08-01` — Agua de servicio: calidad según uso. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E08-02` — QA/QC: blancos, duplicados y materiales certificados. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E08-03` — Verificación de básculas, caudalímetros y laboratorio. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

#### Gemelos individuales de activos

##### GDD-FL-E08-01 — Subestación

| Campo | Valor |
|---|---|
| TAG | FL-E08-01 |
| Padre | GDD-FL-E08 |
| Origen | T08-E08-01 |
| Ficha requerida | FT-FL-E08-01 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E08-01 (registro) |
| Planos de activo | PL-FL-E08-01-GA, PL-FL-E08-01-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E08-02 — MCC

| Campo | Valor |
|---|---|
| TAG | FL-E08-02 |
| Padre | GDD-FL-E08 |
| Origen | T08-E08-02 |
| Ficha requerida | FT-FL-E08-02 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E08-02 (registro) |
| Planos de activo | PL-FL-E08-02-GA, PL-FL-E08-02-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E08-03 — PLC/SCADA

| Campo | Valor |
|---|---|
| TAG | FL-E08-03 |
| Padre | GDD-FL-E08 |
| Origen | T08-E08-03 |
| Ficha requerida | FT-FL-E08-03 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E08-03 (registro) |
| Planos de activo | PL-FL-E08-03-GA, PL-FL-E08-03-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E08-04 — laboratorio

| Campo | Valor |
|---|---|
| TAG | FL-E08-04 |
| Padre | GDD-FL-E08 |
| Origen | T08-E08-04 |
| Ficha requerida | FT-FL-E08-04 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E08-04 (registro) |
| Planos de activo | PL-FL-E08-04-GA, PL-FL-E08-04-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E08-05 — taller

| Campo | Valor |
|---|---|
| TAG | FL-E08-05 |
| Padre | GDD-FL-E08 |
| Origen | T08-E08-05 |
| Ficha requerida | FT-FL-E08-05 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E08-05 (registro) |
| Planos de activo | PL-FL-E08-05-GA, PL-FL-E08-05-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

##### GDD-FL-E08-06 — sistemas de emergencia

| Campo | Valor |
|---|---|
| TAG | FL-E08-06 |
| Padre | GDD-FL-E08 |
| Origen | T08-E08-06 |
| Ficha requerida | FT-FL-E08-06 |
| Estado | Conceptual; aprobación pendiente |
| OEM / modelo / serie / cantidad | Sin dato verificado |
| Infografía técnica | INF-A-FL-E08-06 (registro) |
| Planos de activo | PL-FL-E08-06-GA, PL-FL-E08-06-INT (registros) |
| BAL y LAB | Referencia contextual al expediente de etapa; asignación individual pendiente |
| Interfaces y consignas | Validar contra PFD/P&ID y ficha OEM |
| Mantenimiento y HSE | Procedimientos, riesgos, repuestos y frecuencias pendientes |
| Evidencia | FL_ACT_R00.md; FL_INF_R00.md; FL_PL_R00.md |

## 7. Integración y ciclo de vida

### Requisitos de intercambio (propuestos, sin conexión implementada)

| Sistema | Datos | Control |
|---|---|---|
| ERP / compras | TAG, requisición, orden, costo | separar estimado de real |
| WMS | repuestos, lotes, ubicación | conciliación inventario |
| CMMS/EAM | equipo instalado, órdenes, condición | identidad de unidad física independiente |
| SCADA/historiador | variable, valor, unidad, timestamp, calidad | lectura autorizada; sin escritura por defecto |
| LIMS | muestra, lote, ensayo, QA/QC | cadena de custodia y aprobación |
| Marketplace | catálogo, proveedor, RFQ | no confundir oferta con especificación aprobada |

### Ejemplo de registro interoperable

```yaml
id: GDD-FL-E05-01
parent_id: GDD-FL-E05
tag: FL-E05-01
origen: T08-E05-01
revision: R00
estado: conceptual
ficha_requerida: FT-FL-E05-01
fabricante: null
modelo: null
cantidad_instalada: null
telemetria: null
aprobacion: null
```

### Madurez y transición

D0: registro documental (presente); D1: ingeniería aprobada y unidades identificadas; D2: adquisición de datos validada y sincronizada; D3: simulación calibrada y contrastada; D4: optimización supervisada con autorización y controles. No se afirma alcanzar D1–D4. Para avanzar: aprobar fichas, planos y límites operativos; levantar unidades reales; validar instrumentación y ciberseguridad; verificar balances y ensayos; calibrar modelos; someter cambios a gestión de riesgos. Ningún expediente genera automáticamente consignas o acciones de control.

Responsables propuestos: custodio documental controla versiones; ingeniería valida interfaces; metalurgia valida balances; laboratorio valida QA/QC; mantenimiento valida unidades y repuestos; HSE valida riesgos; OT/IT valida accesos e integración; propietario de planta aprueba liberaciones. Roles aún no asignados nominalmente.

## 8. Validación y brechas

Verificación programática: 39 TAG distintos, 8 etapas, 79 INF, 150 PL, 40 BAL, 25 LAB; códigos únicos dentro de cada familia. Se utilizaron denominaciones originales, no cantidades inferidas. No se comprobaron existencia individual de los 79 gráficos o 150 dibujos, ni fichas OEM ni estado de instalación. Las imágenes agregadas del repositorio son contexto, no evidencia individual automática. No hay telemetría ni validación experimental certificada. Revisión técnica, permisos y criterios de aceptación pendientes.

Criterios de liberación: identidad y padre válidos; fuente y revisión presentes; discrepancias registradas; documentos requeridos revisados o brecha explícita; unidades, equipos y límites confirmados; firma del responsable. R00 no apto para construcción.

### Huellas de las fuentes utilizadas

| Archivo | SHA-256 |
|---|---|
| ACT-FL-MASTER-001-R00.md | `8fc30c7d1f43ba626dbfbad1b1f66c0ded027db7e39d48ea81c9da6a942df5b9` |
| FLOTACION_R00.zip | `976c16c3060c14d7084d2968ab147c40539f03f9de875a2c83197d0852bd4dfc` |
| FL_ACT_R00.md | `ead9769ececeeb161619b03b47ab2c34052635ef81da57e1707f01c76165bd3c` |
| FL_BAL_R00.md | `441f4a41ed8ba34a7831eafcb679313e2e7a3dd2cdf52aa806136ad296b555d3` |
| FL_INF_R00.md | `dc2eb2874c1da7fdcadeb79b3a5307c0071025680e9f1db65456c9d94ff82424` |
| FL_LAB_R00.md | `c06acf2129300080aace733b6c2f7da041dd03b5dd9c56331f6c6d331cb85ee8` |
| FL_MASTER_001_R00.md | `430fbcf0a7a1d01ffca6e6351c4fb4be87b27a34f7e65180734550c9d03b9312` |
| FL_PL_R00.md | `f242ab1fe5e83759764a44ae2c1311ed96586fdb1c18c97ae152b3965a4adef0` |
| INF-FL-MASTER-001-R00.md | `913d5e9952e03cef39db3728b20193c4f1638f6d6317610fe415ffc09eda3521` |
| VAL-FL-R00.md | `3a1624d3d21f0d08a5ccfe7ebd72b4307d96dd40fb867e1f2e84674a41daea8e` |

## 9. Anexos originales

Transcripción de los registros originales para trazabilidad y consulta autónoma.

### Anexo ACT — FL_ACT_R00.md

Listado maestro de activos físicos | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

##### FL-E01 — Recepción y alimentación

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E01-01 | Patio ROM | T08-E01-01 | FT-FL-E01-01 |
| FL-E01-02 | tolva | T08-E01-02 | FT-FL-E01-02 |
| FL-E01-03 | alimentador | T08-E01-03 | FT-FL-E01-03 |
| FL-E01-04 | báscula | T08-E01-04 | FT-FL-E01-04 |

##### FL-E02 — Trituración y cribado

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E02-01 | Trituradora primaria | T08-E02-01 | FT-FL-E02-01 |
| FL-E02-02 | trituradora secundaria | T08-E02-02 | FT-FL-E02-02 |
| FL-E02-03 | criba | T08-E02-03 | FT-FL-E02-03 |
| FL-E02-04 | transportador | T08-E02-04 | FT-FL-E02-04 |
| FL-E02-05 | detector de metales | T08-E02-05 | FT-FL-E02-05 |

##### FL-E03 — Molienda y clasificación

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E03-01 | Molino | T08-E03-01 | FT-FL-E03-01 |
| FL-E03-02 | hidrociclones | T08-E03-02 | FT-FL-E03-02 |
| FL-E03-03 | bomba de pulpa | T08-E03-03 | FT-FL-E03-03 |
| FL-E03-04 | sumidero | T08-E03-04 | FT-FL-E03-04 |
| FL-E03-05 | instrumentación de densidad | T08-E03-05 | FT-FL-E03-05 |

##### FL-E04 — Acondicionamiento de pulpa

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E04-01 | Tanque agitado | T08-E04-01 | FT-FL-E04-01 |
| FL-E04-02 | bombas dosificadoras | T08-E04-02 | FT-FL-E04-02 |
| FL-E04-03 | instrumentos | T08-E04-03 | FT-FL-E04-03 |
| FL-E04-04 | contención | T08-E04-04 | FT-FL-E04-04 |

##### FL-E05 — Flotación rougher–scavenger–cleaner

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E05-01 | Celdas rougher | T08-E05-01 | FT-FL-E05-01 |
| FL-E05-02 | celdas scavenger | T08-E05-02 | FT-FL-E05-02 |
| FL-E05-03 | celdas cleaner | T08-E05-03 | FT-FL-E05-03 |
| FL-E05-04 | soplador | T08-E05-04 | FT-FL-E05-04 |
| FL-E05-05 | bombas | T08-E05-05 | FT-FL-E05-05 |

##### FL-E06 — Espesamiento, filtrado y despacho de concentrado

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E06-01 | Espesador | T08-E06-01 | FT-FL-E06-01 |
| FL-E06-02 | filtro prensa | T08-E06-02 | FT-FL-E06-02 |
| FL-E06-03 | tanque | T08-E06-03 | FT-FL-E06-03 |
| FL-E06-04 | báscula | T08-E06-04 | FT-FL-E06-04 |
| FL-E06-05 | almacén | T08-E06-05 | FT-FL-E06-05 |

##### FL-E07 — Relaves y agua

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E07-01 | Espesador | T08-E07-01 | FT-FL-E07-01 |
| FL-E07-02 | filtro | T08-E07-02 | FT-FL-E07-02 |
| FL-E07-03 | bombas | T08-E07-03 | FT-FL-E07-03 |
| FL-E07-04 | tanque de agua recuperada | T08-E07-04 | FT-FL-E07-04 |
| FL-E07-05 | instalación de relaves | T08-E07-05 | FT-FL-E07-05 |

##### FL-E08 — Servicios transversales

| TAG | Activo | Origen T08 | Ficha requerida |
|---|---|---|---|
| FL-E08-01 | Subestación | T08-E08-01 | FT-FL-E08-01 |
| FL-E08-02 | MCC | T08-E08-02 | FT-FL-E08-02 |
| FL-E08-03 | PLC/SCADA | T08-E08-03 | FT-FL-E08-03 |
| FL-E08-04 | laboratorio | T08-E08-04 | FT-FL-E08-04 |
| FL-E08-05 | taller | T08-E08-05 | FT-FL-E08-05 |
| FL-E08-06 | sistemas de emergencia | T08-E08-06 | FT-FL-E08-06 |



### Anexo INF — FL_INF_R00.md

Listado maestro de infografías (solo títulos) | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

##### FL-E01 — Recepción y alimentación

- `INF-FL-E01-01` — Layout funcional: Recepción y alimentación
- `INF-FL-E01-02` — Diagrama de interfaces: Recepción y alimentación
- `INF-FL-E01-03` — Inventario y ubicación de activos: Recepción y alimentación
- `INF-FL-E01-04` — Control y seguridad: Recepción y alimentación
- `INF-FL-E01-05` — Balance y puntos de muestreo: Recepción y alimentación
- `INF-A-FL-E01-01` — Infografía técnica de Patio ROM
- `INF-A-FL-E01-02` — Infografía técnica de tolva
- `INF-A-FL-E01-03` — Infografía técnica de alimentador
- `INF-A-FL-E01-04` — Infografía técnica de báscula

##### FL-E02 — Trituración y cribado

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

##### FL-E03 — Molienda y clasificación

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

##### FL-E04 — Acondicionamiento de pulpa

- `INF-FL-E04-01` — Layout funcional: Acondicionamiento de pulpa
- `INF-FL-E04-02` — Diagrama de interfaces: Acondicionamiento de pulpa
- `INF-FL-E04-03` — Inventario y ubicación de activos: Acondicionamiento de pulpa
- `INF-FL-E04-04` — Control y seguridad: Acondicionamiento de pulpa
- `INF-FL-E04-05` — Balance y puntos de muestreo: Acondicionamiento de pulpa
- `INF-A-FL-E04-01` — Infografía técnica de Tanque agitado
- `INF-A-FL-E04-02` — Infografía técnica de bombas dosificadoras
- `INF-A-FL-E04-03` — Infografía técnica de instrumentos
- `INF-A-FL-E04-04` — Infografía técnica de contención

##### FL-E05 — Flotación rougher–scavenger–cleaner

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

##### FL-E06 — Espesamiento, filtrado y despacho de concentrado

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

##### FL-E07 — Relaves y agua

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

##### FL-E08 — Servicios transversales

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



### Anexo PL — FL_PL_R00.md

Listado maestro de planos de ingeniería | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

##### FL-E01 — Recepción y alimentación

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

##### FL-E02 — Trituración y cribado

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

##### FL-E03 — Molienda y clasificación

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

##### FL-E04 — Acondicionamiento de pulpa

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

##### FL-E05 — Flotación rougher–scavenger–cleaner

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

##### FL-E06 — Espesamiento, filtrado y despacho de concentrado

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

##### FL-E07 — Relaves y agua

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

##### FL-E08 — Servicios transversales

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



### Anexo BAL — FL_BAL_R00.md

Listado maestro de balances metalúrgicos | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

##### FL-E01 — Recepción y alimentación

- `BAL-FL-E01-01` — Masa seca y húmeda; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E01-02` — Inventario y flujo de Au/Ag; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E01-03` — Agua y recirculaciones; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E01-04` — Inventario de acopio y variación de humedad; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E01-05` — Homogeneidad de alimentación; frontera: ROM y mineral dosificado. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

##### FL-E02 — Trituración y cribado

- `BAL-FL-E02-01` — Masa seca y húmeda; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E02-02` — Inventario y flujo de Au/Ag; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E02-03` — Agua y recirculaciones; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E02-04` — Carga circulante de trituración; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E02-05` — Distribución granulométrica y rendimiento; frontera: Mineral dosificado → triturado y retorno de sobretamaño. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

##### FL-E03 — Molienda y clasificación

- `BAL-FL-E03-01` — Masa seca y húmeda; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E03-02` — Inventario y flujo de Au/Ag; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E03-03` — Agua y recirculaciones; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E03-04` — Carga circulante y partición granulométrica; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E03-05` — Energía específica y liberación; frontera: Triturado y agua → rebose de clasificación; retorno interno de gruesos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

##### FL-E04 — Acondicionamiento de pulpa

- `BAL-FL-E04-01` — Masa seca y húmeda; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E04-02` — Inventario y flujo de Au/Ag; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E04-03` — Agua y recirculaciones; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E04-04` — Inventario y consumo de insumos; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E04-05` — Balance de agua de acondicionamiento; frontera: Pulpa clasificada, agua e insumos → pulpa acondicionada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

##### FL-E05 — Flotación rougher–scavenger–cleaner

- `BAL-FL-E05-01` — Masa seca y húmeda; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E05-02` — Inventario y flujo de Au/Ag; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E05-03` — Agua y recirculaciones; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E05-04` — Recuperación y rendimiento rougher/scavenger/cleaner; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E05-05` — Carga de retornos y recuperación global reconciliada; frontera: Pulpa acondicionada y aire → concentrado final y colas; retornos internos. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

##### FL-E06 — Espesamiento, filtrado y despacho de concentrado

- `BAL-FL-E06-01` — Masa seca y húmeda; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E06-02` — Inventario y flujo de Au/Ag; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E06-03` — Agua y recirculaciones; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E06-04` — Pérdidas metálicas en rebose y filtrado; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E06-05` — Masa seca comercial y conciliación de despacho; frontera: Concentrado húmedo → torta, filtrado y despacho. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

##### FL-E07 — Relaves y agua

- `BAL-FL-E07-01` — Masa seca y húmeda; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E07-02` — Inventario y flujo de Au/Ag; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E07-03` — Agua y recirculaciones; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E07-04` — Balance de agua y recuperación de agua; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E07-05` — Inventario de relaves y pérdidas de Au/Ag; frontera: Colas y retornos compatibles → relave acondicionado y agua recuperada. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

##### FL-E08 — Servicios transversales

- `BAL-FL-E08-01` — Masa seca y húmeda; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E08-02` — Inventario y flujo de Au/Ag; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E08-03` — Agua y recirculaciones; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E08-04` — Consumo de servicios y distribución; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.
- `BAL-FL-E08-05` — Disponibilidad y conciliación de inventarios auxiliares; frontera: Energía, agua, insumos y datos → servicios a las demás etapas. Aplicabilidad por confirmar; E08 es soporte, no recuperación metalúrgica.

##### Cierre global y ejemplo académico
F=C+T; Ff=Cc+Tt (base seca, sin acumulación). Recuperación Au=100 Cc/(Ff); rendimiento másico=100 C/F. Ejemplo hipotético: 500 t/d a 5 g/t, 25 t/d de concentrado a 90 g/t y 475 t/d de colas a 0,5263158 g/t: 2,5 kg/d alimentados, 2,25 kg/d en concentrado, 0,25 kg/d en colas; recuperación 90%, rendimiento 5%. No es producción de doré ni garantía. Reconciliar incertidumbre y acumulaciones; agua por separado, retornos internos no son salidas globales.


### Anexo LAB — FL_LAB_R00.md

Listado maestro de muestreo y laboratorio | FL | R00

Proyecto doctoral conceptual, 500 t/d de sólidos secos como referencia heredada. Fecha: 10-12-2026. No apto para construcción.

##### FL-E01 — Recepción y alimentación

- `LAB-FL-E01-01` — ROM por lote: Au/Ag, humedad y granulometría. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E01-02` — Mineral dosificado: Au/Ag y masa de referencia. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

##### FL-E02 — Trituración y cribado

- `LAB-FL-E02-01` — Alimentación y producto: granulometría, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E02-02` — Retorno de criba: granulometría y masa. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

##### FL-E03 — Molienda y clasificación

- `LAB-FL-E03-01` — Alimentación de molino: granulometría y Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E03-02` — Rebose y descarga de ciclón: granulometría, sólidos y Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E03-03` — Muestra mineralógica por fracciones. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

##### FL-E04 — Acondicionamiento de pulpa

- `LAB-FL-E04-01` — Pulpa entrada/salida: sólidos, pH, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E04-02` — Agua de proceso: química y especies relevantes. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

##### FL-E05 — Flotación rougher–scavenger–cleaner

- `LAB-FL-E05-01` — Alimentación rougher: sólidos, Au/Ag, mineralogía. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-02` — Concentrado y cola rougher: masa, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-03` — Concentrado y cola scavenger: masa, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-04` — Concentrado y cola cleaner: masa, Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-05` — Concentrado final y relave final: ley y humedad/sólidos. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E05-06` — Ensayos cinéticos y de ciclo cerrado: curva ley-recuperación. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

##### FL-E06 — Espesamiento, filtrado y despacho de concentrado

- `LAB-FL-E06-01` — Concentrado antes de espesamiento: Au/Ag y sólidos. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E06-02` — Torta por lote: humedad, Au/Ag e impurezas. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E06-03` — Rebose y filtrado: sólidos y Au/Ag. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

##### FL-E07 — Relaves y agua

- `LAB-FL-E07-01` — Relave final: Au/Ag, sólidos, mineralogía. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E07-02` — Agua recuperada: calidad y sólidos. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E07-03` — Relave para caracterización geoquímica y geotécnica. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E07-04` — Descargas autorizadas: parámetros según permiso. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

##### FL-E08 — Servicios transversales

- `LAB-FL-E08-01` — Agua de servicio: calidad según uso. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E08-02` — QA/QC: blancos, duplicados y materiales certificados. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.
- `LAB-FL-E08-03` — Verificación de básculas, caudalímetros y laboratorio. Frecuencia, masa de incremento y método pendientes de estudio de representatividad; registrar lote, hora, matriz y custodia.

##### QA/QC transversal
Definir blancos, duplicados, materiales certificados, límites de detección y cuantificación, criterios de aceptación, cadena de custodia y tratamiento de resultados fuera de control. Métodos candidatos: ensayo al fuego para Au/Ag con acabado apropiado; análisis granulométrico, mineralogía y humedad según matriz; validar con laboratorio competente ISO/IEC 17025.

