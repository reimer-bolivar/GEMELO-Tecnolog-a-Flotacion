# Tesis doctoral maestra — Tecnologías de obtención de oro

**Código:** TES-AU-MASTER-001 | **Revisión:** R01 | **Fecha:** 10-12-2026 | **Estado:** anteproyecto doctoral / prediseño conceptual | **Capacidad de referencia:** 500 t/d

Repositorio: tecnología de planta de oro. Esta revisión consolida el inventario R00 en un único Markdown autocontenido, sin alterar los códigos de origen. No constituye tesis defendida, diseño constructivo ni certificación OEM.

## Índice

1. Fundamentos, metodología y bases de cálculo
2. Matriz maestra de tecnologías, etapas y activos
3. Desarrollo de los 28 capítulos y sus 165 etapas
4. Marco de validación, gobernanza y referencias

## 1. Fundamentos y bases de investigación

## Resumen
Se propone comparar 28 configuraciones y operaciones del catálogo adjunto mediante caracterización mineralógica, ensayos, balances reconciliados, evaluación de activos, riesgos y costo de ciclo de vida. No todas son plantas autónomas: algunas son equipos, etapas o módulos complementarios.

## Pregunta e hipótesis
¿Qué ruta maximiza el valor recuperable con restricciones de agua, energía, seguridad y ambiente para una alimentación de 500 t/d? Hipótesis contrastable: la selección basada en dominios mineralógicos y ensayos supera una selección basada solamente en ley de cabeza. No se presentan resultados experimentales inexistentes.

## Metodología
Muestreo por dominios, mineralogía cuantitativa, granulometría y liberación; ensayos GRG, flotación, pruebas de extracción y refractariedad en laboratorio habilitado; reconciliación de masa, evaluación multicriterio con sensibilidad, CAPEX/OPEX y revisión independiente. Comparar escenarios con una alimentación común y distinguir concentrado de doré.

## Base de cálculo y auditoría de láminas
500 t/d × 5 g/t / 1000 = 2,5 kg Au/d contenido, no producción. A 90% hipotético: 2,25 kg Au/d. Capacidad continua nominal: 20,83 t/h; ajustar por disponibilidad real. F=C+T; Ff=Cc+Tt; R=100 Cc/(Ff). En solución 1, 500×2=1000 g/d, no 1000 kg/d; concentrado 12,5×80=1000 g/d deja sin cierre las colas de 487,5×0,03=14,625 g/d. Solución 2: 7,5×80=600 g/d y 492,5×0,81=398,925 g/d; el concentrado intermedio no debe sumarse como salida independiente sin topología. Solución 5: las recuperaciones de etapa 92%, 98%, 99%, 99,2% multiplicadas dan aproximadamente 88,5%, no 90%. Solución 6: patio histórico con mercurio no equivale a patio de lixiviación moderno; la alternativa sin mercurio es gravimetría. Solución 7: 0,920×0,99=0,9108 kg Au/d; distinguir Au contenido de masa doré. Los volúmenes de tanques y tiempos de residencia de las láminas 3 y 7 requieren reconciliación con caudal volumétrico y densidad; no adoptar directamente. Las leyes de cabeza de las siete láminas varían y no permiten ranking directo.

## 2. Matriz maestra de tecnologías

| Código | Tecnología | Etapas | Registros de activos |
|---|---|---:|---:|
| T01 | Lavado aluvial | 5 | 24 |
| T02 | Jig | 6 | 29 |
| T03 | Mesa vibratoria | 6 | 29 |
| T04 | Espirales LL | 6 | 29 |
| T05 | Knelson semicontinuo | 6 | 29 |
| T06 | Knelson CVD | 6 | 29 |
| T07 | Wet pan mill | 5 | 24 |
| T08 | Flotación | 8 | 39 |
| T09 | CIP | 8 | 38 |
| T10 | CIL | 7 | 34 |
| T11 | Pilas + CIC | 8 | 37 |
| T12 | Bateas + CIC | 7 | 34 |
| T13 | Tratamiento intensivo de concentrados | 4 | 19 |
| T14 | Merrill–Crowe | 5 | 24 |
| T15 | Gravedad + flotación | 9 | 43 |
| T16 | Gravedad + CIP | 8 | 38 |
| T17 | Gravedad + CIL | 7 | 34 |
| T18 | Recuperación final Zadra | 5 | 24 |
| T19 | Ore sorting | 4 | 20 |
| T20 | Molienda convencional | 4 | 20 |
| T21 | Falcon | 6 | 29 |
| T22 | Lixiviación en patio | 6 | 29 |
| T23 | BIOX | 4 | 20 |
| T24 | POX | 4 | 19 |
| T25 | Albion | 5 | 23 |
| T26 | Tostación | 4 | 19 |
| T27 | PRE + CIL sin espesador de cabeza | 7 | 33 |
| T28 | Recuperación final AARL | 5 | 24 |
| **Total** | | **165** | **793** |

Los registros son posiciones documentales por tecnología y etapa, no cantidades instaladas ni equipos únicos de una sola planta. Las tecnologías son alternativas o módulos, no una secuencia de 28 operaciones en serie.

## 3. Desarrollo por tecnología y etapa

### Capítulo 01 — Lavado aluvial (T01)

**Etapas:** 5 · **Registros de activos:** 24.

**Secuencia documental:** T01-E01: Recepción y alimentación → T01-E02: Lavado y deslamado → T01-E03: Concentración en canal → T01-E04: Relaves y agua → T01-E05: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T01-E01 — Recepción y alimentación

Tecnología: Lavado aluvial. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Lavado y deslamado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T01-E01-01 | Patio ROM | FT-T01-E01-01 | Solicitar al OEM |
| T01-E01-02 | tolva | FT-T01-E01-02 | Solicitar al OEM |
| T01-E01-03 | alimentador | FT-T01-E01-03 | Solicitar al OEM |
| T01-E01-04 | báscula | FT-T01-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T01-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T01-E01-02 — Inventario y ubicación de activos
- INF-T01-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T01-E02 — Lavado y deslamado

Tecnología: Lavado aluvial. Estado: propuesta conceptual.

##### Función y criterio de selección
Arcillas, pérdida de oro fino y consumo de agua. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Concentración en canal. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T01-E02-01 | Trommel | FT-T01-E02-01 | Solicitar al OEM |
| T01-E02-02 | lavador | FT-T01-E02-02 | Solicitar al OEM |
| T01-E02-03 | criba | FT-T01-E02-03 | Solicitar al OEM |
| T01-E02-04 | bomba | FT-T01-E02-04 | Solicitar al OEM |
| T01-E02-05 | distribuidor | FT-T01-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T01-E02-01 — Diagrama funcional de lavado y deslamado
- INF-T01-E02-02 — Inventario y ubicación de activos
- INF-T01-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T01-E03 — Concentración en canal

Tecnología: Lavado aluvial. Estado: propuesta conceptual.

##### Función y criterio de selección
Oro libre, distribución de tamaños y arrastre de finos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Lavado y deslamado. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T01-E03-01 | Canal gravimétrico | FT-T01-E03-01 | Solicitar al OEM |
| T01-E03-02 | distribuidor | FT-T01-E03-02 | Solicitar al OEM |
| T01-E03-03 | revestimiento | FT-T01-E03-03 | Solicitar al OEM |
| T01-E03-04 | colector | FT-T01-E03-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T01-E03-01 — Diagrama funcional de concentración en canal
- INF-T01-E03-02 — Inventario y ubicación de activos
- INF-T01-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T01-E04 — Relaves y agua

Tecnología: Lavado aluvial. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Concentración en canal. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T01-E04-01 | Espesador | FT-T01-E04-01 | Solicitar al OEM |
| T01-E04-02 | filtro | FT-T01-E04-02 | Solicitar al OEM |
| T01-E04-03 | bombas | FT-T01-E04-03 | Solicitar al OEM |
| T01-E04-04 | tanque de agua recuperada | FT-T01-E04-04 | Solicitar al OEM |
| T01-E04-05 | instalación de relaves | FT-T01-E04-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T01-E04-01 — Diagrama funcional de relaves y agua
- INF-T01-E04-02 — Inventario y ubicación de activos
- INF-T01-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T01-E05 — Servicios transversales

Tecnología: Lavado aluvial. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T01-E05-01 | Subestación | FT-T01-E05-01 | Solicitar al OEM |
| T01-E05-02 | MCC | FT-T01-E05-02 | Solicitar al OEM |
| T01-E05-03 | PLC/SCADA | FT-T01-E05-03 | Solicitar al OEM |
| T01-E05-04 | laboratorio | FT-T01-E05-04 | Solicitar al OEM |
| T01-E05-05 | taller | FT-T01-E05-05 | Solicitar al OEM |
| T01-E05-06 | sistemas de emergencia | FT-T01-E05-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T01-E05-01 — Diagrama funcional de servicios transversales
- INF-T01-E05-02 — Inventario y ubicación de activos
- INF-T01-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 02 — Jig (T02)

**Etapas:** 6 · **Registros de activos:** 29.

**Secuencia documental:** T02-E01: Recepción y alimentación → T02-E02: Trituración y cribado → T02-E03: Concentración por jig → T02-E04: Espesamiento, filtrado y despacho de concentrado → T02-E05: Relaves y agua → T02-E06: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T02-E01 — Recepción y alimentación

Tecnología: Jig. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Trituración y cribado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T02-E01-01 | Patio ROM | FT-T02-E01-01 | Solicitar al OEM |
| T02-E01-02 | tolva | FT-T02-E01-02 | Solicitar al OEM |
| T02-E01-03 | alimentador | FT-T02-E01-03 | Solicitar al OEM |
| T02-E01-04 | báscula | FT-T02-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T02-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T02-E01-02 — Inventario y ubicación de activos
- INF-T02-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T02-E02 — Trituración y cribado

Tecnología: Jig. Estado: propuesta conceptual.

##### Función y criterio de selección
Distribución granulométrica, abrasividad y disponibilidad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Concentración por jig. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T02-E02-01 | Trituradora primaria | FT-T02-E02-01 | Solicitar al OEM |
| T02-E02-02 | trituradora secundaria | FT-T02-E02-02 | Solicitar al OEM |
| T02-E02-03 | criba | FT-T02-E02-03 | Solicitar al OEM |
| T02-E02-04 | transportador | FT-T02-E02-04 | Solicitar al OEM |
| T02-E02-05 | detector de metales | FT-T02-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T02-E02-01 — Diagrama funcional de trituración y cribado
- INF-T02-E02-02 — Inventario y ubicación de activos
- INF-T02-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T02-E03 — Concentración por jig

Tecnología: Jig. Estado: propuesta conceptual.

##### Función y criterio de selección
Contraste de densidad y granulometría. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Trituración y cribado. Salida principal conceptual: Espesamiento, filtrado y despacho de concentrado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T02-E03-01 | Jig | FT-T02-E03-01 | Solicitar al OEM |
| T02-E03-02 | distribuidor | FT-T02-E03-02 | Solicitar al OEM |
| T02-E03-03 | criba de protección | FT-T02-E03-03 | Solicitar al OEM |
| T02-E03-04 | bomba de agua | FT-T02-E03-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T02-E03-01 — Diagrama funcional de concentración por jig
- INF-T02-E03-02 — Inventario y ubicación de activos
- INF-T02-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [MUL](https://www.multotec.com/en/mineral-processing-plants)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T02-E04 — Espesamiento, filtrado y despacho de concentrado

Tecnología: Jig. Estado: propuesta conceptual.

##### Función y criterio de selección
Humedad de producto, pérdidas y términos comerciales. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Concentración por jig. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T02-E04-01 | Espesador | FT-T02-E04-01 | Solicitar al OEM |
| T02-E04-02 | filtro prensa | FT-T02-E04-02 | Solicitar al OEM |
| T02-E04-03 | tanque | FT-T02-E04-03 | Solicitar al OEM |
| T02-E04-04 | báscula | FT-T02-E04-04 | Solicitar al OEM |
| T02-E04-05 | almacén | FT-T02-E04-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T02-E04-01 — Diagrama funcional de espesamiento, filtrado y despacho de concentrado
- INF-T02-E04-02 — Inventario y ubicación de activos
- INF-T02-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T02-E05 — Relaves y agua

Tecnología: Jig. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Espesamiento, filtrado y despacho de concentrado. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T02-E05-01 | Espesador | FT-T02-E05-01 | Solicitar al OEM |
| T02-E05-02 | filtro | FT-T02-E05-02 | Solicitar al OEM |
| T02-E05-03 | bombas | FT-T02-E05-03 | Solicitar al OEM |
| T02-E05-04 | tanque de agua recuperada | FT-T02-E05-04 | Solicitar al OEM |
| T02-E05-05 | instalación de relaves | FT-T02-E05-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T02-E05-01 — Diagrama funcional de relaves y agua
- INF-T02-E05-02 — Inventario y ubicación de activos
- INF-T02-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T02-E06 — Servicios transversales

Tecnología: Jig. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T02-E06-01 | Subestación | FT-T02-E06-01 | Solicitar al OEM |
| T02-E06-02 | MCC | FT-T02-E06-02 | Solicitar al OEM |
| T02-E06-03 | PLC/SCADA | FT-T02-E06-03 | Solicitar al OEM |
| T02-E06-04 | laboratorio | FT-T02-E06-04 | Solicitar al OEM |
| T02-E06-05 | taller | FT-T02-E06-05 | Solicitar al OEM |
| T02-E06-06 | sistemas de emergencia | FT-T02-E06-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T02-E06-01 — Diagrama funcional de servicios transversales
- INF-T02-E06-02 — Inventario y ubicación de activos
- INF-T02-E06-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 03 — Mesa vibratoria (T03)

**Etapas:** 6 · **Registros de activos:** 29.

**Secuencia documental:** T03-E01: Recepción y alimentación → T03-E02: Molienda y clasificación → T03-E03: Limpieza en mesa vibratoria → T03-E04: Espesamiento, filtrado y despacho de concentrado → T03-E05: Relaves y agua → T03-E06: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T03-E01 — Recepción y alimentación

Tecnología: Mesa vibratoria. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Molienda y clasificación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T03-E01-01 | Patio ROM | FT-T03-E01-01 | Solicitar al OEM |
| T03-E01-02 | tolva | FT-T03-E01-02 | Solicitar al OEM |
| T03-E01-03 | alimentador | FT-T03-E01-03 | Solicitar al OEM |
| T03-E01-04 | báscula | FT-T03-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T03-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T03-E01-02 — Inventario y ubicación de activos
- INF-T03-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T03-E02 — Molienda y clasificación

Tecnología: Mesa vibratoria. Estado: propuesta conceptual.

##### Función y criterio de selección
Liberación, índice Bond, carga circulante y energía específica. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Limpieza en mesa vibratoria. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T03-E02-01 | Molino | FT-T03-E02-01 | Solicitar al OEM |
| T03-E02-02 | hidrociclones | FT-T03-E02-02 | Solicitar al OEM |
| T03-E02-03 | bomba de pulpa | FT-T03-E02-03 | Solicitar al OEM |
| T03-E02-04 | sumidero | FT-T03-E02-04 | Solicitar al OEM |
| T03-E02-05 | instrumentación de densidad | FT-T03-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T03-E02-01 — Diagrama funcional de molienda y clasificación
- INF-T03-E02-02 — Inventario y ubicación de activos
- INF-T03-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T03-E03 — Limpieza en mesa vibratoria

Tecnología: Mesa vibratoria. Estado: propuesta conceptual.

##### Función y criterio de selección
Separación de concentrado, medios y colas. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Molienda y clasificación. Salida principal conceptual: Espesamiento, filtrado y despacho de concentrado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T03-E03-01 | Mesa vibratoria | FT-T03-E03-01 | Solicitar al OEM |
| T03-E03-02 | distribuidor | FT-T03-E03-02 | Solicitar al OEM |
| T03-E03-03 | colectores | FT-T03-E03-03 | Solicitar al OEM |
| T03-E03-04 | bomba | FT-T03-E03-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T03-E03-01 — Diagrama funcional de limpieza en mesa vibratoria
- INF-T03-E03-02 — Inventario y ubicación de activos
- INF-T03-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T03-E04 — Espesamiento, filtrado y despacho de concentrado

Tecnología: Mesa vibratoria. Estado: propuesta conceptual.

##### Función y criterio de selección
Humedad de producto, pérdidas y términos comerciales. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Limpieza en mesa vibratoria. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T03-E04-01 | Espesador | FT-T03-E04-01 | Solicitar al OEM |
| T03-E04-02 | filtro prensa | FT-T03-E04-02 | Solicitar al OEM |
| T03-E04-03 | tanque | FT-T03-E04-03 | Solicitar al OEM |
| T03-E04-04 | báscula | FT-T03-E04-04 | Solicitar al OEM |
| T03-E04-05 | almacén | FT-T03-E04-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T03-E04-01 — Diagrama funcional de espesamiento, filtrado y despacho de concentrado
- INF-T03-E04-02 — Inventario y ubicación de activos
- INF-T03-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T03-E05 — Relaves y agua

Tecnología: Mesa vibratoria. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Espesamiento, filtrado y despacho de concentrado. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T03-E05-01 | Espesador | FT-T03-E05-01 | Solicitar al OEM |
| T03-E05-02 | filtro | FT-T03-E05-02 | Solicitar al OEM |
| T03-E05-03 | bombas | FT-T03-E05-03 | Solicitar al OEM |
| T03-E05-04 | tanque de agua recuperada | FT-T03-E05-04 | Solicitar al OEM |
| T03-E05-05 | instalación de relaves | FT-T03-E05-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T03-E05-01 — Diagrama funcional de relaves y agua
- INF-T03-E05-02 — Inventario y ubicación de activos
- INF-T03-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T03-E06 — Servicios transversales

Tecnología: Mesa vibratoria. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T03-E06-01 | Subestación | FT-T03-E06-01 | Solicitar al OEM |
| T03-E06-02 | MCC | FT-T03-E06-02 | Solicitar al OEM |
| T03-E06-03 | PLC/SCADA | FT-T03-E06-03 | Solicitar al OEM |
| T03-E06-04 | laboratorio | FT-T03-E06-04 | Solicitar al OEM |
| T03-E06-05 | taller | FT-T03-E06-05 | Solicitar al OEM |
| T03-E06-06 | sistemas de emergencia | FT-T03-E06-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T03-E06-01 — Diagrama funcional de servicios transversales
- INF-T03-E06-02 — Inventario y ubicación de activos
- INF-T03-E06-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 04 — Espirales LL (T04)

**Etapas:** 6 · **Registros de activos:** 29.

**Secuencia documental:** T04-E01: Recepción y alimentación → T04-E02: Molienda y clasificación → T04-E03: Concentración en espirales → T04-E04: Espesamiento, filtrado y despacho de concentrado → T04-E05: Relaves y agua → T04-E06: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T04-E01 — Recepción y alimentación

Tecnología: Espirales LL. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Molienda y clasificación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T04-E01-01 | Patio ROM | FT-T04-E01-01 | Solicitar al OEM |
| T04-E01-02 | tolva | FT-T04-E01-02 | Solicitar al OEM |
| T04-E01-03 | alimentador | FT-T04-E01-03 | Solicitar al OEM |
| T04-E01-04 | báscula | FT-T04-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T04-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T04-E01-02 — Inventario y ubicación de activos
- INF-T04-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T04-E02 — Molienda y clasificación

Tecnología: Espirales LL. Estado: propuesta conceptual.

##### Función y criterio de selección
Liberación, índice Bond, carga circulante y energía específica. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Concentración en espirales. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T04-E02-01 | Molino | FT-T04-E02-01 | Solicitar al OEM |
| T04-E02-02 | hidrociclones | FT-T04-E02-02 | Solicitar al OEM |
| T04-E02-03 | bomba de pulpa | FT-T04-E02-03 | Solicitar al OEM |
| T04-E02-04 | sumidero | FT-T04-E02-04 | Solicitar al OEM |
| T04-E02-05 | instrumentación de densidad | FT-T04-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T04-E02-01 — Diagrama funcional de molienda y clasificación
- INF-T04-E02-02 — Inventario y ubicación de activos
- INF-T04-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T04-E03 — Concentración en espirales

Tecnología: Espirales LL. Estado: propuesta conceptual.

##### Función y criterio de selección
Clasificación previa y respuesta gravimétrica. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Molienda y clasificación. Salida principal conceptual: Espesamiento, filtrado y despacho de concentrado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T04-E03-01 | Banco de espirales | FT-T04-E03-01 | Solicitar al OEM |
| T04-E03-02 | distribuidor | FT-T04-E03-02 | Solicitar al OEM |
| T04-E03-03 | colectores | FT-T04-E03-03 | Solicitar al OEM |
| T04-E03-04 | bomba | FT-T04-E03-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T04-E03-01 — Diagrama funcional de concentración en espirales
- INF-T04-E03-02 — Inventario y ubicación de activos
- INF-T04-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [MUL](https://www.multotec.com/en/mineral-processing-plants)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T04-E04 — Espesamiento, filtrado y despacho de concentrado

Tecnología: Espirales LL. Estado: propuesta conceptual.

##### Función y criterio de selección
Humedad de producto, pérdidas y términos comerciales. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Concentración en espirales. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T04-E04-01 | Espesador | FT-T04-E04-01 | Solicitar al OEM |
| T04-E04-02 | filtro prensa | FT-T04-E04-02 | Solicitar al OEM |
| T04-E04-03 | tanque | FT-T04-E04-03 | Solicitar al OEM |
| T04-E04-04 | báscula | FT-T04-E04-04 | Solicitar al OEM |
| T04-E04-05 | almacén | FT-T04-E04-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T04-E04-01 — Diagrama funcional de espesamiento, filtrado y despacho de concentrado
- INF-T04-E04-02 — Inventario y ubicación de activos
- INF-T04-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T04-E05 — Relaves y agua

Tecnología: Espirales LL. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Espesamiento, filtrado y despacho de concentrado. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T04-E05-01 | Espesador | FT-T04-E05-01 | Solicitar al OEM |
| T04-E05-02 | filtro | FT-T04-E05-02 | Solicitar al OEM |
| T04-E05-03 | bombas | FT-T04-E05-03 | Solicitar al OEM |
| T04-E05-04 | tanque de agua recuperada | FT-T04-E05-04 | Solicitar al OEM |
| T04-E05-05 | instalación de relaves | FT-T04-E05-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T04-E05-01 — Diagrama funcional de relaves y agua
- INF-T04-E05-02 — Inventario y ubicación de activos
- INF-T04-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T04-E06 — Servicios transversales

Tecnología: Espirales LL. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T04-E06-01 | Subestación | FT-T04-E06-01 | Solicitar al OEM |
| T04-E06-02 | MCC | FT-T04-E06-02 | Solicitar al OEM |
| T04-E06-03 | PLC/SCADA | FT-T04-E06-03 | Solicitar al OEM |
| T04-E06-04 | laboratorio | FT-T04-E06-04 | Solicitar al OEM |
| T04-E06-05 | taller | FT-T04-E06-05 | Solicitar al OEM |
| T04-E06-06 | sistemas de emergencia | FT-T04-E06-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T04-E06-01 — Diagrama funcional de servicios transversales
- INF-T04-E06-02 — Inventario y ubicación de activos
- INF-T04-E06-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 05 — Knelson semicontinuo (T05)

**Etapas:** 6 · **Registros de activos:** 29.

**Secuencia documental:** T05-E01: Recepción y alimentación → T05-E02: Molienda y clasificación → T05-E03: Concentración Knelson semicontinua → T05-E04: Espesamiento, filtrado y despacho de concentrado → T05-E05: Relaves y agua → T05-E06: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T05-E01 — Recepción y alimentación

Tecnología: Knelson semicontinuo. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Molienda y clasificación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T05-E01-01 | Patio ROM | FT-T05-E01-01 | Solicitar al OEM |
| T05-E01-02 | tolva | FT-T05-E01-02 | Solicitar al OEM |
| T05-E01-03 | alimentador | FT-T05-E01-03 | Solicitar al OEM |
| T05-E01-04 | báscula | FT-T05-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T05-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T05-E01-02 — Inventario y ubicación de activos
- INF-T05-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T05-E02 — Molienda y clasificación

Tecnología: Knelson semicontinuo. Estado: propuesta conceptual.

##### Función y criterio de selección
Liberación, índice Bond, carga circulante y energía específica. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Concentración Knelson semicontinua. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T05-E02-01 | Molino | FT-T05-E02-01 | Solicitar al OEM |
| T05-E02-02 | hidrociclones | FT-T05-E02-02 | Solicitar al OEM |
| T05-E02-03 | bomba de pulpa | FT-T05-E02-03 | Solicitar al OEM |
| T05-E02-04 | sumidero | FT-T05-E02-04 | Solicitar al OEM |
| T05-E02-05 | instrumentación de densidad | FT-T05-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T05-E02-01 — Diagrama funcional de molienda y clasificación
- INF-T05-E02-02 — Inventario y ubicación de activos
- INF-T05-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T05-E03 — Concentración Knelson semicontinua

Tecnología: Knelson semicontinuo. Estado: propuesta conceptual.

##### Función y criterio de selección
Ensayo GRG, recuperación por ciclo e inventario de oro. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Molienda y clasificación. Salida principal conceptual: Espesamiento, filtrado y despacho de concentrado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T05-E03-01 | Concentrador Knelson | FT-T05-E03-01 | Solicitar al OEM |
| T05-E03-02 | criba de protección | FT-T05-E03-02 | Solicitar al OEM |
| T05-E03-03 | sistema de agua | FT-T05-E03-03 | Solicitar al OEM |
| T05-E03-04 | colector | FT-T05-E03-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T05-E03-01 — Diagrama funcional de concentración knelson semicontinua
- INF-T05-E03-02 — Inventario y ubicación de activos
- INF-T05-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [FLS](https://fls.com/en/equipment/precious-metal-recovery/gravity-concentration)
- [CON](https://consep.com.au/gold-and-mineral-processing/)
- [VKN](https://www.youtube.com/watch?v=4_2Pldf934U)
- [ACA](https://www.tandfonline.com/doi/full/10.1080/08827508.2024.2395824)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T05-E04 — Espesamiento, filtrado y despacho de concentrado

Tecnología: Knelson semicontinuo. Estado: propuesta conceptual.

##### Función y criterio de selección
Humedad de producto, pérdidas y términos comerciales. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Concentración Knelson semicontinua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T05-E04-01 | Espesador | FT-T05-E04-01 | Solicitar al OEM |
| T05-E04-02 | filtro prensa | FT-T05-E04-02 | Solicitar al OEM |
| T05-E04-03 | tanque | FT-T05-E04-03 | Solicitar al OEM |
| T05-E04-04 | báscula | FT-T05-E04-04 | Solicitar al OEM |
| T05-E04-05 | almacén | FT-T05-E04-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T05-E04-01 — Diagrama funcional de espesamiento, filtrado y despacho de concentrado
- INF-T05-E04-02 — Inventario y ubicación de activos
- INF-T05-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T05-E05 — Relaves y agua

Tecnología: Knelson semicontinuo. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Espesamiento, filtrado y despacho de concentrado. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T05-E05-01 | Espesador | FT-T05-E05-01 | Solicitar al OEM |
| T05-E05-02 | filtro | FT-T05-E05-02 | Solicitar al OEM |
| T05-E05-03 | bombas | FT-T05-E05-03 | Solicitar al OEM |
| T05-E05-04 | tanque de agua recuperada | FT-T05-E05-04 | Solicitar al OEM |
| T05-E05-05 | instalación de relaves | FT-T05-E05-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T05-E05-01 — Diagrama funcional de relaves y agua
- INF-T05-E05-02 — Inventario y ubicación de activos
- INF-T05-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T05-E06 — Servicios transversales

Tecnología: Knelson semicontinuo. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T05-E06-01 | Subestación | FT-T05-E06-01 | Solicitar al OEM |
| T05-E06-02 | MCC | FT-T05-E06-02 | Solicitar al OEM |
| T05-E06-03 | PLC/SCADA | FT-T05-E06-03 | Solicitar al OEM |
| T05-E06-04 | laboratorio | FT-T05-E06-04 | Solicitar al OEM |
| T05-E06-05 | taller | FT-T05-E06-05 | Solicitar al OEM |
| T05-E06-06 | sistemas de emergencia | FT-T05-E06-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T05-E06-01 — Diagrama funcional de servicios transversales
- INF-T05-E06-02 — Inventario y ubicación de activos
- INF-T05-E06-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 06 — Knelson CVD (T06)

**Etapas:** 6 · **Registros de activos:** 29.

**Secuencia documental:** T06-E01: Recepción y alimentación → T06-E02: Molienda y clasificación → T06-E03: Concentración Knelson CVD → T06-E04: Espesamiento, filtrado y despacho de concentrado → T06-E05: Relaves y agua → T06-E06: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T06-E01 — Recepción y alimentación

Tecnología: Knelson CVD. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Molienda y clasificación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T06-E01-01 | Patio ROM | FT-T06-E01-01 | Solicitar al OEM |
| T06-E01-02 | tolva | FT-T06-E01-02 | Solicitar al OEM |
| T06-E01-03 | alimentador | FT-T06-E01-03 | Solicitar al OEM |
| T06-E01-04 | báscula | FT-T06-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T06-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T06-E01-02 — Inventario y ubicación de activos
- INF-T06-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T06-E02 — Molienda y clasificación

Tecnología: Knelson CVD. Estado: propuesta conceptual.

##### Función y criterio de selección
Liberación, índice Bond, carga circulante y energía específica. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Concentración Knelson CVD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T06-E02-01 | Molino | FT-T06-E02-01 | Solicitar al OEM |
| T06-E02-02 | hidrociclones | FT-T06-E02-02 | Solicitar al OEM |
| T06-E02-03 | bomba de pulpa | FT-T06-E02-03 | Solicitar al OEM |
| T06-E02-04 | sumidero | FT-T06-E02-04 | Solicitar al OEM |
| T06-E02-05 | instrumentación de densidad | FT-T06-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T06-E02-01 — Diagrama funcional de molienda y clasificación
- INF-T06-E02-02 — Inventario y ubicación de activos
- INF-T06-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T06-E03 — Concentración Knelson CVD

Tecnología: Knelson CVD. Estado: propuesta conceptual.

##### Función y criterio de selección
Recuperación continua y rendimiento másico. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Molienda y clasificación. Salida principal conceptual: Espesamiento, filtrado y despacho de concentrado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T06-E03-01 | Concentrador CVD | FT-T06-E03-01 | Solicitar al OEM |
| T06-E03-02 | distribuidor | FT-T06-E03-02 | Solicitar al OEM |
| T06-E03-03 | válvulas de descarga | FT-T06-E03-03 | Solicitar al OEM |
| T06-E03-04 | control | FT-T06-E03-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T06-E03-01 — Diagrama funcional de concentración knelson cvd
- INF-T06-E03-02 — Inventario y ubicación de activos
- INF-T06-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [FLS](https://fls.com/en/equipment/precious-metal-recovery/gravity-concentration)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T06-E04 — Espesamiento, filtrado y despacho de concentrado

Tecnología: Knelson CVD. Estado: propuesta conceptual.

##### Función y criterio de selección
Humedad de producto, pérdidas y términos comerciales. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Concentración Knelson CVD. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T06-E04-01 | Espesador | FT-T06-E04-01 | Solicitar al OEM |
| T06-E04-02 | filtro prensa | FT-T06-E04-02 | Solicitar al OEM |
| T06-E04-03 | tanque | FT-T06-E04-03 | Solicitar al OEM |
| T06-E04-04 | báscula | FT-T06-E04-04 | Solicitar al OEM |
| T06-E04-05 | almacén | FT-T06-E04-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T06-E04-01 — Diagrama funcional de espesamiento, filtrado y despacho de concentrado
- INF-T06-E04-02 — Inventario y ubicación de activos
- INF-T06-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T06-E05 — Relaves y agua

Tecnología: Knelson CVD. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Espesamiento, filtrado y despacho de concentrado. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T06-E05-01 | Espesador | FT-T06-E05-01 | Solicitar al OEM |
| T06-E05-02 | filtro | FT-T06-E05-02 | Solicitar al OEM |
| T06-E05-03 | bombas | FT-T06-E05-03 | Solicitar al OEM |
| T06-E05-04 | tanque de agua recuperada | FT-T06-E05-04 | Solicitar al OEM |
| T06-E05-05 | instalación de relaves | FT-T06-E05-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T06-E05-01 — Diagrama funcional de relaves y agua
- INF-T06-E05-02 — Inventario y ubicación de activos
- INF-T06-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T06-E06 — Servicios transversales

Tecnología: Knelson CVD. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T06-E06-01 | Subestación | FT-T06-E06-01 | Solicitar al OEM |
| T06-E06-02 | MCC | FT-T06-E06-02 | Solicitar al OEM |
| T06-E06-03 | PLC/SCADA | FT-T06-E06-03 | Solicitar al OEM |
| T06-E06-04 | laboratorio | FT-T06-E06-04 | Solicitar al OEM |
| T06-E06-05 | taller | FT-T06-E06-05 | Solicitar al OEM |
| T06-E06-06 | sistemas de emergencia | FT-T06-E06-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T06-E06-01 — Diagrama funcional de servicios transversales
- INF-T06-E06-02 — Inventario y ubicación de activos
- INF-T06-E06-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 07 — Wet pan mill (T07)

**Etapas:** 5 · **Registros de activos:** 24.

**Secuencia documental:** T07-E01: Recepción y alimentación → T07-E02: Trituración y cribado → T07-E03: Molienda húmeda de ruedas → T07-E04: Relaves y agua → T07-E05: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T07-E01 — Recepción y alimentación

Tecnología: Wet pan mill. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Trituración y cribado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T07-E01-01 | Patio ROM | FT-T07-E01-01 | Solicitar al OEM |
| T07-E01-02 | tolva | FT-T07-E01-02 | Solicitar al OEM |
| T07-E01-03 | alimentador | FT-T07-E01-03 | Solicitar al OEM |
| T07-E01-04 | báscula | FT-T07-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T07-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T07-E01-02 — Inventario y ubicación de activos
- INF-T07-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T07-E02 — Trituración y cribado

Tecnología: Wet pan mill. Estado: propuesta conceptual.

##### Función y criterio de selección
Distribución granulométrica, abrasividad y disponibilidad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Molienda húmeda de ruedas. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T07-E02-01 | Trituradora primaria | FT-T07-E02-01 | Solicitar al OEM |
| T07-E02-02 | trituradora secundaria | FT-T07-E02-02 | Solicitar al OEM |
| T07-E02-03 | criba | FT-T07-E02-03 | Solicitar al OEM |
| T07-E02-04 | transportador | FT-T07-E02-04 | Solicitar al OEM |
| T07-E02-05 | detector de metales | FT-T07-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T07-E02-01 — Diagrama funcional de trituración y cribado
- INF-T07-E02-02 — Inventario y ubicación de activos
- INF-T07-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T07-E03 — Molienda húmeda de ruedas

Tecnología: Wet pan mill. Estado: propuesta conceptual.

##### Función y criterio de selección
Liberación, desgaste y resguardos mecánicos; sin mercurio. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Trituración y cribado. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T07-E03-01 | Wet pan mill | FT-T07-E03-01 | Solicitar al OEM |
| T07-E03-02 | motor | FT-T07-E03-02 | Solicitar al OEM |
| T07-E03-03 | transmisión | FT-T07-E03-03 | Solicitar al OEM |
| T07-E03-04 | clasificador | FT-T07-E03-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T07-E03-01 — Diagrama funcional de molienda húmeda de ruedas
- INF-T07-E03-02 — Inventario y ubicación de activos
- INF-T07-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T07-E04 — Relaves y agua

Tecnología: Wet pan mill. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Molienda húmeda de ruedas. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T07-E04-01 | Espesador | FT-T07-E04-01 | Solicitar al OEM |
| T07-E04-02 | filtro | FT-T07-E04-02 | Solicitar al OEM |
| T07-E04-03 | bombas | FT-T07-E04-03 | Solicitar al OEM |
| T07-E04-04 | tanque de agua recuperada | FT-T07-E04-04 | Solicitar al OEM |
| T07-E04-05 | instalación de relaves | FT-T07-E04-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T07-E04-01 — Diagrama funcional de relaves y agua
- INF-T07-E04-02 — Inventario y ubicación de activos
- INF-T07-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T07-E05 — Servicios transversales

Tecnología: Wet pan mill. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T07-E05-01 | Subestación | FT-T07-E05-01 | Solicitar al OEM |
| T07-E05-02 | MCC | FT-T07-E05-02 | Solicitar al OEM |
| T07-E05-03 | PLC/SCADA | FT-T07-E05-03 | Solicitar al OEM |
| T07-E05-04 | laboratorio | FT-T07-E05-04 | Solicitar al OEM |
| T07-E05-05 | taller | FT-T07-E05-05 | Solicitar al OEM |
| T07-E05-06 | sistemas de emergencia | FT-T07-E05-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T07-E05-01 — Diagrama funcional de servicios transversales
- INF-T07-E05-02 — Inventario y ubicación de activos
- INF-T07-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 08 — Flotación (T08)

**Etapas:** 8 · **Registros de activos:** 39.

**Secuencia documental:** T08-E01: Recepción y alimentación → T08-E02: Trituración y cribado → T08-E03: Molienda y clasificación → T08-E04: Acondicionamiento de pulpa → T08-E05: Flotación rougher–scavenger–cleaner → T08-E06: Espesamiento, filtrado y despacho de concentrado → T08-E07: Relaves y agua → T08-E08: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T08-E01 — Recepción y alimentación

Tecnología: Flotación. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Trituración y cribado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T08-E01-01 | Patio ROM | FT-T08-E01-01 | Solicitar al OEM |
| T08-E01-02 | tolva | FT-T08-E01-02 | Solicitar al OEM |
| T08-E01-03 | alimentador | FT-T08-E01-03 | Solicitar al OEM |
| T08-E01-04 | báscula | FT-T08-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T08-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T08-E01-02 — Inventario y ubicación de activos
- INF-T08-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T08-E02 — Trituración y cribado

Tecnología: Flotación. Estado: propuesta conceptual.

##### Función y criterio de selección
Distribución granulométrica, abrasividad y disponibilidad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Molienda y clasificación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T08-E02-01 | Trituradora primaria | FT-T08-E02-01 | Solicitar al OEM |
| T08-E02-02 | trituradora secundaria | FT-T08-E02-02 | Solicitar al OEM |
| T08-E02-03 | criba | FT-T08-E02-03 | Solicitar al OEM |
| T08-E02-04 | transportador | FT-T08-E02-04 | Solicitar al OEM |
| T08-E02-05 | detector de metales | FT-T08-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T08-E02-01 — Diagrama funcional de trituración y cribado
- INF-T08-E02-02 — Inventario y ubicación de activos
- INF-T08-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T08-E03 — Molienda y clasificación

Tecnología: Flotación. Estado: propuesta conceptual.

##### Función y criterio de selección
Liberación, índice Bond, carga circulante y energía específica. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Trituración y cribado. Salida principal conceptual: Acondicionamiento de pulpa. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T08-E03-01 | Molino | FT-T08-E03-01 | Solicitar al OEM |
| T08-E03-02 | hidrociclones | FT-T08-E03-02 | Solicitar al OEM |
| T08-E03-03 | bomba de pulpa | FT-T08-E03-03 | Solicitar al OEM |
| T08-E03-04 | sumidero | FT-T08-E03-04 | Solicitar al OEM |
| T08-E03-05 | instrumentación de densidad | FT-T08-E03-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T08-E03-01 — Diagrama funcional de molienda y clasificación
- INF-T08-E03-02 — Inventario y ubicación de activos
- INF-T08-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T08-E04 — Acondicionamiento de pulpa

Tecnología: Flotación. Estado: propuesta conceptual.

##### Función y criterio de selección
Compatibilidad mineralógica y química validada por laboratorio. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Molienda y clasificación. Salida principal conceptual: Flotación rougher–scavenger–cleaner. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T08-E04-01 | Tanque agitado | FT-T08-E04-01 | Solicitar al OEM |
| T08-E04-02 | bombas dosificadoras | FT-T08-E04-02 | Solicitar al OEM |
| T08-E04-03 | instrumentos | FT-T08-E04-03 | Solicitar al OEM |
| T08-E04-04 | contención | FT-T08-E04-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T08-E04-01 — Diagrama funcional de acondicionamiento de pulpa
- INF-T08-E04-02 — Inventario y ubicación de activos
- INF-T08-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T08-E05 — Flotación rougher–scavenger–cleaner

Tecnología: Flotación. Estado: propuesta conceptual.

##### Función y criterio de selección
Cinética, selectividad, recuperación y ley de concentrado. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Acondicionamiento de pulpa. Salida principal conceptual: Espesamiento, filtrado y despacho de concentrado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T08-E05-01 | Celdas rougher | FT-T08-E05-01 | Solicitar al OEM |
| T08-E05-02 | celdas scavenger | FT-T08-E05-02 | Solicitar al OEM |
| T08-E05-03 | celdas cleaner | FT-T08-E05-03 | Solicitar al OEM |
| T08-E05-04 | soplador | FT-T08-E05-04 | Solicitar al OEM |
| T08-E05-05 | bombas | FT-T08-E05-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T08-E05-01 — Diagrama funcional de flotación rougher–scavenger–cleaner
- INF-T08-E05-02 — Inventario y ubicación de activos
- INF-T08-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T08-E06 — Espesamiento, filtrado y despacho de concentrado

Tecnología: Flotación. Estado: propuesta conceptual.

##### Función y criterio de selección
Humedad de producto, pérdidas y términos comerciales. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Flotación rougher–scavenger–cleaner. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T08-E06-01 | Espesador | FT-T08-E06-01 | Solicitar al OEM |
| T08-E06-02 | filtro prensa | FT-T08-E06-02 | Solicitar al OEM |
| T08-E06-03 | tanque | FT-T08-E06-03 | Solicitar al OEM |
| T08-E06-04 | báscula | FT-T08-E06-04 | Solicitar al OEM |
| T08-E06-05 | almacén | FT-T08-E06-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T08-E06-01 — Diagrama funcional de espesamiento, filtrado y despacho de concentrado
- INF-T08-E06-02 — Inventario y ubicación de activos
- INF-T08-E06-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T08-E07 — Relaves y agua

Tecnología: Flotación. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Espesamiento, filtrado y despacho de concentrado. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T08-E07-01 | Espesador | FT-T08-E07-01 | Solicitar al OEM |
| T08-E07-02 | filtro | FT-T08-E07-02 | Solicitar al OEM |
| T08-E07-03 | bombas | FT-T08-E07-03 | Solicitar al OEM |
| T08-E07-04 | tanque de agua recuperada | FT-T08-E07-04 | Solicitar al OEM |
| T08-E07-05 | instalación de relaves | FT-T08-E07-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T08-E07-01 — Diagrama funcional de relaves y agua
- INF-T08-E07-02 — Inventario y ubicación de activos
- INF-T08-E07-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T08-E08 — Servicios transversales

Tecnología: Flotación. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T08-E08-01 | Subestación | FT-T08-E08-01 | Solicitar al OEM |
| T08-E08-02 | MCC | FT-T08-E08-02 | Solicitar al OEM |
| T08-E08-03 | PLC/SCADA | FT-T08-E08-03 | Solicitar al OEM |
| T08-E08-04 | laboratorio | FT-T08-E08-04 | Solicitar al OEM |
| T08-E08-05 | taller | FT-T08-E08-05 | Solicitar al OEM |
| T08-E08-06 | sistemas de emergencia | FT-T08-E08-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T08-E08-01 — Diagrama funcional de servicios transversales
- INF-T08-E08-02 — Inventario y ubicación de activos
- INF-T08-E08-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 09 — CIP (T09)

**Etapas:** 8 · **Registros de activos:** 38.

**Secuencia documental:** T09-E01: Recepción y alimentación → T09-E02: Trituración y cribado → T09-E03: Molienda y clasificación → T09-E04: Acondicionamiento de pulpa → T09-E05: Lixiviación industrial agitada → T09-E06: Adsorción en carbón posterior a lixiviación → T09-E07: Relaves y agua → T09-E08: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T09-E01 — Recepción y alimentación

Tecnología: CIP. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Trituración y cribado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T09-E01-01 | Patio ROM | FT-T09-E01-01 | Solicitar al OEM |
| T09-E01-02 | tolva | FT-T09-E01-02 | Solicitar al OEM |
| T09-E01-03 | alimentador | FT-T09-E01-03 | Solicitar al OEM |
| T09-E01-04 | báscula | FT-T09-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T09-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T09-E01-02 — Inventario y ubicación de activos
- INF-T09-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T09-E02 — Trituración y cribado

Tecnología: CIP. Estado: propuesta conceptual.

##### Función y criterio de selección
Distribución granulométrica, abrasividad y disponibilidad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Molienda y clasificación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T09-E02-01 | Trituradora primaria | FT-T09-E02-01 | Solicitar al OEM |
| T09-E02-02 | trituradora secundaria | FT-T09-E02-02 | Solicitar al OEM |
| T09-E02-03 | criba | FT-T09-E02-03 | Solicitar al OEM |
| T09-E02-04 | transportador | FT-T09-E02-04 | Solicitar al OEM |
| T09-E02-05 | detector de metales | FT-T09-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T09-E02-01 — Diagrama funcional de trituración y cribado
- INF-T09-E02-02 — Inventario y ubicación de activos
- INF-T09-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T09-E03 — Molienda y clasificación

Tecnología: CIP. Estado: propuesta conceptual.

##### Función y criterio de selección
Liberación, índice Bond, carga circulante y energía específica. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Trituración y cribado. Salida principal conceptual: Acondicionamiento de pulpa. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T09-E03-01 | Molino | FT-T09-E03-01 | Solicitar al OEM |
| T09-E03-02 | hidrociclones | FT-T09-E03-02 | Solicitar al OEM |
| T09-E03-03 | bomba de pulpa | FT-T09-E03-03 | Solicitar al OEM |
| T09-E03-04 | sumidero | FT-T09-E03-04 | Solicitar al OEM |
| T09-E03-05 | instrumentación de densidad | FT-T09-E03-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T09-E03-01 — Diagrama funcional de molienda y clasificación
- INF-T09-E03-02 — Inventario y ubicación de activos
- INF-T09-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T09-E04 — Acondicionamiento de pulpa

Tecnología: CIP. Estado: propuesta conceptual.

##### Función y criterio de selección
Compatibilidad mineralógica y química validada por laboratorio. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Molienda y clasificación. Salida principal conceptual: Lixiviación industrial agitada. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T09-E04-01 | Tanque agitado | FT-T09-E04-01 | Solicitar al OEM |
| T09-E04-02 | bombas dosificadoras | FT-T09-E04-02 | Solicitar al OEM |
| T09-E04-03 | instrumentos | FT-T09-E04-03 | Solicitar al OEM |
| T09-E04-04 | contención | FT-T09-E04-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T09-E04-01 — Diagrama funcional de acondicionamiento de pulpa
- INF-T09-E04-02 — Inventario y ubicación de activos
- INF-T09-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T09-E05 — Lixiviación industrial agitada

Tecnología: CIP. Estado: propuesta conceptual.

##### Función y criterio de selección
Ensayos de extracción, interferencias mineralógicas y control ambiental. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Acondicionamiento de pulpa. Salida principal conceptual: Adsorción en carbón posterior a lixiviación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T09-E05-01 | Reactores cerrados | FT-T09-E05-01 | Solicitar al OEM |
| T09-E05-02 | agitadores | FT-T09-E05-02 | Solicitar al OEM |
| T09-E05-03 | instrumentación | FT-T09-E05-03 | Solicitar al OEM |
| T09-E05-04 | contención | FT-T09-E05-04 | Solicitar al OEM |
| T09-E05-05 | sistemas de emergencia | FT-T09-E05-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T09-E05-01 — Diagrama funcional de lixiviación industrial agitada
- INF-T09-E05-02 — Inventario y ubicación de activos
- INF-T09-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [MET](https://www.metso.com/commodities/gold/)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [ICMI](https://cyanidecode.org/about-the-cyanide-code/the-cyanide-code/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T09-E06 — Adsorción en carbón posterior a lixiviación

Tecnología: CIP. Estado: propuesta conceptual.

##### Función y criterio de selección
Isotermas de adsorción, pérdidas de carbón y balance de oro. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Lixiviación industrial agitada. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T09-E06-01 | Tanques CIP | FT-T09-E06-01 | Solicitar al OEM |
| T09-E06-02 | cribas interetapa | FT-T09-E06-02 | Solicitar al OEM |
| T09-E06-03 | bombas | FT-T09-E06-03 | Solicitar al OEM |
| T09-E06-04 | cribas de seguridad | FT-T09-E06-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T09-E06-01 — Diagrama funcional de adsorción en carbón posterior a lixiviación
- INF-T09-E06-02 — Inventario y ubicación de activos
- INF-T09-E06-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [MET](https://www.metso.com/commodities/gold/)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [ICMI](https://cyanidecode.org/about-the-cyanide-code/the-cyanide-code/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T09-E07 — Relaves y agua

Tecnología: CIP. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Adsorción en carbón posterior a lixiviación. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T09-E07-01 | Espesador | FT-T09-E07-01 | Solicitar al OEM |
| T09-E07-02 | filtro | FT-T09-E07-02 | Solicitar al OEM |
| T09-E07-03 | bombas | FT-T09-E07-03 | Solicitar al OEM |
| T09-E07-04 | tanque de agua recuperada | FT-T09-E07-04 | Solicitar al OEM |
| T09-E07-05 | instalación de relaves | FT-T09-E07-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T09-E07-01 — Diagrama funcional de relaves y agua
- INF-T09-E07-02 — Inventario y ubicación de activos
- INF-T09-E07-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T09-E08 — Servicios transversales

Tecnología: CIP. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T09-E08-01 | Subestación | FT-T09-E08-01 | Solicitar al OEM |
| T09-E08-02 | MCC | FT-T09-E08-02 | Solicitar al OEM |
| T09-E08-03 | PLC/SCADA | FT-T09-E08-03 | Solicitar al OEM |
| T09-E08-04 | laboratorio | FT-T09-E08-04 | Solicitar al OEM |
| T09-E08-05 | taller | FT-T09-E08-05 | Solicitar al OEM |
| T09-E08-06 | sistemas de emergencia | FT-T09-E08-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T09-E08-01 — Diagrama funcional de servicios transversales
- INF-T09-E08-02 — Inventario y ubicación de activos
- INF-T09-E08-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 10 — CIL (T10)

**Etapas:** 7 · **Registros de activos:** 34.

**Secuencia documental:** T10-E01: Recepción y alimentación → T10-E02: Trituración y cribado → T10-E03: Molienda y clasificación → T10-E04: Acondicionamiento de pulpa → T10-E05: Lixiviación y adsorción simultáneas → T10-E06: Relaves y agua → T10-E07: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T10-E01 — Recepción y alimentación

Tecnología: CIL. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Trituración y cribado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T10-E01-01 | Patio ROM | FT-T10-E01-01 | Solicitar al OEM |
| T10-E01-02 | tolva | FT-T10-E01-02 | Solicitar al OEM |
| T10-E01-03 | alimentador | FT-T10-E01-03 | Solicitar al OEM |
| T10-E01-04 | báscula | FT-T10-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T10-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T10-E01-02 — Inventario y ubicación de activos
- INF-T10-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T10-E02 — Trituración y cribado

Tecnología: CIL. Estado: propuesta conceptual.

##### Función y criterio de selección
Distribución granulométrica, abrasividad y disponibilidad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Molienda y clasificación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T10-E02-01 | Trituradora primaria | FT-T10-E02-01 | Solicitar al OEM |
| T10-E02-02 | trituradora secundaria | FT-T10-E02-02 | Solicitar al OEM |
| T10-E02-03 | criba | FT-T10-E02-03 | Solicitar al OEM |
| T10-E02-04 | transportador | FT-T10-E02-04 | Solicitar al OEM |
| T10-E02-05 | detector de metales | FT-T10-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T10-E02-01 — Diagrama funcional de trituración y cribado
- INF-T10-E02-02 — Inventario y ubicación de activos
- INF-T10-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T10-E03 — Molienda y clasificación

Tecnología: CIL. Estado: propuesta conceptual.

##### Función y criterio de selección
Liberación, índice Bond, carga circulante y energía específica. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Trituración y cribado. Salida principal conceptual: Acondicionamiento de pulpa. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T10-E03-01 | Molino | FT-T10-E03-01 | Solicitar al OEM |
| T10-E03-02 | hidrociclones | FT-T10-E03-02 | Solicitar al OEM |
| T10-E03-03 | bomba de pulpa | FT-T10-E03-03 | Solicitar al OEM |
| T10-E03-04 | sumidero | FT-T10-E03-04 | Solicitar al OEM |
| T10-E03-05 | instrumentación de densidad | FT-T10-E03-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T10-E03-01 — Diagrama funcional de molienda y clasificación
- INF-T10-E03-02 — Inventario y ubicación de activos
- INF-T10-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T10-E04 — Acondicionamiento de pulpa

Tecnología: CIL. Estado: propuesta conceptual.

##### Función y criterio de selección
Compatibilidad mineralógica y química validada por laboratorio. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Molienda y clasificación. Salida principal conceptual: Lixiviación y adsorción simultáneas. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T10-E04-01 | Tanque agitado | FT-T10-E04-01 | Solicitar al OEM |
| T10-E04-02 | bombas dosificadoras | FT-T10-E04-02 | Solicitar al OEM |
| T10-E04-03 | instrumentos | FT-T10-E04-03 | Solicitar al OEM |
| T10-E04-04 | contención | FT-T10-E04-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T10-E04-01 — Diagrama funcional de acondicionamiento de pulpa
- INF-T10-E04-02 — Inventario y ubicación de activos
- INF-T10-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T10-E05 — Lixiviación y adsorción simultáneas

Tecnología: CIL. Estado: propuesta conceptual.

##### Función y criterio de selección
Cinética integrada, preg-robbing y balance de carbón. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Acondicionamiento de pulpa. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T10-E05-01 | Reactores CIL | FT-T10-E05-01 | Solicitar al OEM |
| T10-E05-02 | agitadores | FT-T10-E05-02 | Solicitar al OEM |
| T10-E05-03 | cribas interetapa | FT-T10-E05-03 | Solicitar al OEM |
| T10-E05-04 | bombas | FT-T10-E05-04 | Solicitar al OEM |
| T10-E05-05 | instrumentación | FT-T10-E05-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T10-E05-01 — Diagrama funcional de lixiviación y adsorción simultáneas
- INF-T10-E05-02 — Inventario y ubicación de activos
- INF-T10-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [MET](https://www.metso.com/commodities/gold/)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [ICMI](https://cyanidecode.org/about-the-cyanide-code/the-cyanide-code/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T10-E06 — Relaves y agua

Tecnología: CIL. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Lixiviación y adsorción simultáneas. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T10-E06-01 | Espesador | FT-T10-E06-01 | Solicitar al OEM |
| T10-E06-02 | filtro | FT-T10-E06-02 | Solicitar al OEM |
| T10-E06-03 | bombas | FT-T10-E06-03 | Solicitar al OEM |
| T10-E06-04 | tanque de agua recuperada | FT-T10-E06-04 | Solicitar al OEM |
| T10-E06-05 | instalación de relaves | FT-T10-E06-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T10-E06-01 — Diagrama funcional de relaves y agua
- INF-T10-E06-02 — Inventario y ubicación de activos
- INF-T10-E06-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T10-E07 — Servicios transversales

Tecnología: CIL. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T10-E07-01 | Subestación | FT-T10-E07-01 | Solicitar al OEM |
| T10-E07-02 | MCC | FT-T10-E07-02 | Solicitar al OEM |
| T10-E07-03 | PLC/SCADA | FT-T10-E07-03 | Solicitar al OEM |
| T10-E07-04 | laboratorio | FT-T10-E07-04 | Solicitar al OEM |
| T10-E07-05 | taller | FT-T10-E07-05 | Solicitar al OEM |
| T10-E07-06 | sistemas de emergencia | FT-T10-E07-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T10-E07-01 — Diagrama funcional de servicios transversales
- INF-T10-E07-02 — Inventario y ubicación de activos
- INF-T10-E07-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 11 — Pilas + CIC (T11)

**Etapas:** 8 · **Registros de activos:** 37.

**Secuencia documental:** T11-E01: Recepción y alimentación → T11-E02: Trituración y cribado → T11-E03: Aglomeración y preparación → T11-E04: Lixiviación en pilas → T11-E05: Gestión de soluciones → T11-E06: Adsorción en columnas → T11-E07: Relaves y agua → T11-E08: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T11-E01 — Recepción y alimentación

Tecnología: Pilas + CIC. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Trituración y cribado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T11-E01-01 | Patio ROM | FT-T11-E01-01 | Solicitar al OEM |
| T11-E01-02 | tolva | FT-T11-E01-02 | Solicitar al OEM |
| T11-E01-03 | alimentador | FT-T11-E01-03 | Solicitar al OEM |
| T11-E01-04 | báscula | FT-T11-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T11-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T11-E01-02 — Inventario y ubicación de activos
- INF-T11-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T11-E02 — Trituración y cribado

Tecnología: Pilas + CIC. Estado: propuesta conceptual.

##### Función y criterio de selección
Distribución granulométrica, abrasividad y disponibilidad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Aglomeración y preparación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T11-E02-01 | Trituradora primaria | FT-T11-E02-01 | Solicitar al OEM |
| T11-E02-02 | trituradora secundaria | FT-T11-E02-02 | Solicitar al OEM |
| T11-E02-03 | criba | FT-T11-E02-03 | Solicitar al OEM |
| T11-E02-04 | transportador | FT-T11-E02-04 | Solicitar al OEM |
| T11-E02-05 | detector de metales | FT-T11-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T11-E02-01 — Diagrama funcional de trituración y cribado
- INF-T11-E02-02 — Inventario y ubicación de activos
- INF-T11-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T11-E03 — Aglomeración y preparación

Tecnología: Pilas + CIC. Estado: propuesta conceptual.

##### Función y criterio de selección
Permeabilidad, resistencia de aglomerados y ensayos en columna. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Trituración y cribado. Salida principal conceptual: Lixiviación en pilas. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T11-E03-01 | Tambor aglomerador | FT-T11-E03-01 | Solicitar al OEM |
| T11-E03-02 | alimentador | FT-T11-E03-02 | Solicitar al OEM |
| T11-E03-03 | transportadores | FT-T11-E03-03 | Solicitar al OEM |
| T11-E03-04 | sistema de apilamiento | FT-T11-E03-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T11-E03-01 — Diagrama funcional de aglomeración y preparación
- INF-T11-E03-02 — Inventario y ubicación de activos
- INF-T11-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T11-E04 — Lixiviación en pilas

Tecnología: Pilas + CIC. Estado: propuesta conceptual.

##### Función y criterio de selección
Estabilidad, balance hídrico y contención diseñados por especialistas. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Aglomeración y preparación. Salida principal conceptual: Gestión de soluciones. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T11-E04-01 | Plataforma impermeabilizada | FT-T11-E04-01 | Solicitar al OEM |
| T11-E04-02 | drenaje | FT-T11-E04-02 | Solicitar al OEM |
| T11-E04-03 | distribución de solución | FT-T11-E04-03 | Solicitar al OEM |
| T11-E04-04 | instrumentación | FT-T11-E04-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T11-E04-01 — Diagrama funcional de lixiviación en pilas
- INF-T11-E04-02 — Inventario y ubicación de activos
- INF-T11-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [ICMI](https://cyanidecode.org/about-the-cyanide-code/the-cyanide-code/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T11-E05 — Gestión de soluciones

Tecnología: Pilas + CIC. Estado: propuesta conceptual.

##### Función y criterio de selección
Capacidad frente a eventos meteorológicos, integridad y balance hídrico. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Lixiviación en pilas. Salida principal conceptual: Adsorción en columnas. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T11-E05-01 | Pozas | FT-T11-E05-01 | Solicitar al OEM |
| T11-E05-02 | bombas | FT-T11-E05-02 | Solicitar al OEM |
| T11-E05-03 | tuberías | FT-T11-E05-03 | Solicitar al OEM |
| T11-E05-04 | detección de fugas | FT-T11-E05-04 | Solicitar al OEM |
| T11-E05-05 | instrumentación | FT-T11-E05-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T11-E05-01 — Diagrama funcional de gestión de soluciones
- INF-T11-E05-02 — Inventario y ubicación de activos
- INF-T11-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ICMI](https://cyanidecode.org/about-the-cyanide-code/the-cyanide-code/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T11-E06 — Adsorción en columnas

Tecnología: Pilas + CIC. Estado: propuesta conceptual.

##### Función y criterio de selección
Curvas de ruptura y pérdidas de carbón. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Gestión de soluciones. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T11-E06-01 | Columnas de carbón | FT-T11-E06-01 | Solicitar al OEM |
| T11-E06-02 | cribas | FT-T11-E06-02 | Solicitar al OEM |
| T11-E06-03 | bombas | FT-T11-E06-03 | Solicitar al OEM |
| T11-E06-04 | colectores | FT-T11-E06-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T11-E06-01 — Diagrama funcional de adsorción en columnas
- INF-T11-E06-02 — Inventario y ubicación de activos
- INF-T11-E06-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [MET](https://www.metso.com/commodities/gold/)
- [ICMI](https://cyanidecode.org/about-the-cyanide-code/the-cyanide-code/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T11-E07 — Relaves y agua

Tecnología: Pilas + CIC. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Adsorción en columnas. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T11-E07-01 | Espesador | FT-T11-E07-01 | Solicitar al OEM |
| T11-E07-02 | filtro | FT-T11-E07-02 | Solicitar al OEM |
| T11-E07-03 | bombas | FT-T11-E07-03 | Solicitar al OEM |
| T11-E07-04 | tanque de agua recuperada | FT-T11-E07-04 | Solicitar al OEM |
| T11-E07-05 | instalación de relaves | FT-T11-E07-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T11-E07-01 — Diagrama funcional de relaves y agua
- INF-T11-E07-02 — Inventario y ubicación de activos
- INF-T11-E07-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T11-E08 — Servicios transversales

Tecnología: Pilas + CIC. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T11-E08-01 | Subestación | FT-T11-E08-01 | Solicitar al OEM |
| T11-E08-02 | MCC | FT-T11-E08-02 | Solicitar al OEM |
| T11-E08-03 | PLC/SCADA | FT-T11-E08-03 | Solicitar al OEM |
| T11-E08-04 | laboratorio | FT-T11-E08-04 | Solicitar al OEM |
| T11-E08-05 | taller | FT-T11-E08-05 | Solicitar al OEM |
| T11-E08-06 | sistemas de emergencia | FT-T11-E08-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T11-E08-01 — Diagrama funcional de servicios transversales
- INF-T11-E08-02 — Inventario y ubicación de activos
- INF-T11-E08-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 12 — Bateas + CIC (T12)

**Etapas:** 7 · **Registros de activos:** 34.

**Secuencia documental:** T12-E01: Recepción y alimentación → T12-E02: Trituración y cribado → T12-E03: Lixiviación en bateas → T12-E04: Gestión de soluciones → T12-E05: Adsorción en columnas → T12-E06: Relaves y agua → T12-E07: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T12-E01 — Recepción y alimentación

Tecnología: Bateas + CIC. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Trituración y cribado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T12-E01-01 | Patio ROM | FT-T12-E01-01 | Solicitar al OEM |
| T12-E01-02 | tolva | FT-T12-E01-02 | Solicitar al OEM |
| T12-E01-03 | alimentador | FT-T12-E01-03 | Solicitar al OEM |
| T12-E01-04 | báscula | FT-T12-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T12-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T12-E01-02 — Inventario y ubicación de activos
- INF-T12-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T12-E02 — Trituración y cribado

Tecnología: Bateas + CIC. Estado: propuesta conceptual.

##### Función y criterio de selección
Distribución granulométrica, abrasividad y disponibilidad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Lixiviación en bateas. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T12-E02-01 | Trituradora primaria | FT-T12-E02-01 | Solicitar al OEM |
| T12-E02-02 | trituradora secundaria | FT-T12-E02-02 | Solicitar al OEM |
| T12-E02-03 | criba | FT-T12-E02-03 | Solicitar al OEM |
| T12-E02-04 | transportador | FT-T12-E02-04 | Solicitar al OEM |
| T12-E02-05 | detector de metales | FT-T12-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T12-E02-01 — Diagrama funcional de trituración y cribado
- INF-T12-E02-02 — Inventario y ubicación de activos
- INF-T12-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T12-E03 — Lixiviación en bateas

Tecnología: Bateas + CIC. Estado: propuesta conceptual.

##### Función y criterio de selección
Percolación y manejo de sólidos por lotes. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Trituración y cribado. Salida principal conceptual: Gestión de soluciones. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T12-E03-01 | Bateas | FT-T12-E03-01 | Solicitar al OEM |
| T12-E03-02 | drenajes | FT-T12-E03-02 | Solicitar al OEM |
| T12-E03-03 | colectores | FT-T12-E03-03 | Solicitar al OEM |
| T12-E03-04 | bombas | FT-T12-E03-04 | Solicitar al OEM |
| T12-E03-05 | contención | FT-T12-E03-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T12-E03-01 — Diagrama funcional de lixiviación en bateas
- INF-T12-E03-02 — Inventario y ubicación de activos
- INF-T12-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [ICMI](https://cyanidecode.org/about-the-cyanide-code/the-cyanide-code/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T12-E04 — Gestión de soluciones

Tecnología: Bateas + CIC. Estado: propuesta conceptual.

##### Función y criterio de selección
Capacidad frente a eventos meteorológicos, integridad y balance hídrico. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Lixiviación en bateas. Salida principal conceptual: Adsorción en columnas. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T12-E04-01 | Pozas | FT-T12-E04-01 | Solicitar al OEM |
| T12-E04-02 | bombas | FT-T12-E04-02 | Solicitar al OEM |
| T12-E04-03 | tuberías | FT-T12-E04-03 | Solicitar al OEM |
| T12-E04-04 | detección de fugas | FT-T12-E04-04 | Solicitar al OEM |
| T12-E04-05 | instrumentación | FT-T12-E04-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T12-E04-01 — Diagrama funcional de gestión de soluciones
- INF-T12-E04-02 — Inventario y ubicación de activos
- INF-T12-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ICMI](https://cyanidecode.org/about-the-cyanide-code/the-cyanide-code/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T12-E05 — Adsorción en columnas

Tecnología: Bateas + CIC. Estado: propuesta conceptual.

##### Función y criterio de selección
Curvas de ruptura y pérdidas de carbón. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Gestión de soluciones. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T12-E05-01 | Columnas de carbón | FT-T12-E05-01 | Solicitar al OEM |
| T12-E05-02 | cribas | FT-T12-E05-02 | Solicitar al OEM |
| T12-E05-03 | bombas | FT-T12-E05-03 | Solicitar al OEM |
| T12-E05-04 | colectores | FT-T12-E05-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T12-E05-01 — Diagrama funcional de adsorción en columnas
- INF-T12-E05-02 — Inventario y ubicación de activos
- INF-T12-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [MET](https://www.metso.com/commodities/gold/)
- [ICMI](https://cyanidecode.org/about-the-cyanide-code/the-cyanide-code/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T12-E06 — Relaves y agua

Tecnología: Bateas + CIC. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Adsorción en columnas. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T12-E06-01 | Espesador | FT-T12-E06-01 | Solicitar al OEM |
| T12-E06-02 | filtro | FT-T12-E06-02 | Solicitar al OEM |
| T12-E06-03 | bombas | FT-T12-E06-03 | Solicitar al OEM |
| T12-E06-04 | tanque de agua recuperada | FT-T12-E06-04 | Solicitar al OEM |
| T12-E06-05 | instalación de relaves | FT-T12-E06-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T12-E06-01 — Diagrama funcional de relaves y agua
- INF-T12-E06-02 — Inventario y ubicación de activos
- INF-T12-E06-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T12-E07 — Servicios transversales

Tecnología: Bateas + CIC. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T12-E07-01 | Subestación | FT-T12-E07-01 | Solicitar al OEM |
| T12-E07-02 | MCC | FT-T12-E07-02 | Solicitar al OEM |
| T12-E07-03 | PLC/SCADA | FT-T12-E07-03 | Solicitar al OEM |
| T12-E07-04 | laboratorio | FT-T12-E07-04 | Solicitar al OEM |
| T12-E07-05 | taller | FT-T12-E07-05 | Solicitar al OEM |
| T12-E07-06 | sistemas de emergencia | FT-T12-E07-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T12-E07-01 — Diagrama funcional de servicios transversales
- INF-T12-E07-02 — Inventario y ubicación de activos
- INF-T12-E07-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 13 — Tratamiento intensivo de concentrados (T13)

**Etapas:** 4 · **Registros de activos:** 19.

**Secuencia documental:** T13-E01: Tratamiento intensivo de concentrados → T13-E02: Lavado y separación sólido-líquido → T13-E03: Relaves y agua → T13-E04: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T13-E01 — Tratamiento intensivo de concentrados

Tecnología: Tratamiento intensivo de concentrados. Estado: propuesta conceptual.

##### Función y criterio de selección
Ensayos OEM y trazabilidad de concentrado; no incluye receta química. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Lavado y separación sólido-líquido. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T13-E01-01 | Módulo industrial cerrado | FT-T13-E01-01 | Solicitar al OEM |
| T13-E01-02 | separación sólido-líquido | FT-T13-E01-02 | Solicitar al OEM |
| T13-E01-03 | instrumentación | FT-T13-E01-03 | Solicitar al OEM |
| T13-E01-04 | contención | FT-T13-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T13-E01-01 — Diagrama funcional de tratamiento intensivo de concentrados
- INF-T13-E01-02 — Inventario y ubicación de activos
- INF-T13-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [CON](https://consep.com.au/gold-and-mineral-processing/)
- [GEK](https://www.gekkos.com/processes/)
- [CUR](https://training.gekkos.com/courses/courses-intensive-leaching-of-gold-ilr/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T13-E02 — Lavado y separación sólido-líquido

Tecnología: Tratamiento intensivo de concentrados. Estado: propuesta conceptual.

##### Función y criterio de selección
Lavado, arrastre de solución y claridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Tratamiento intensivo de concentrados. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T13-E02-01 | Espesadores CCD | FT-T13-E02-01 | Solicitar al OEM |
| T13-E02-02 | bombas | FT-T13-E02-02 | Solicitar al OEM |
| T13-E02-03 | tanques | FT-T13-E02-03 | Solicitar al OEM |
| T13-E02-04 | filtros | FT-T13-E02-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T13-E02-01 — Diagrama funcional de lavado y separación sólido-líquido
- INF-T13-E02-02 — Inventario y ubicación de activos
- INF-T13-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T13-E03 — Relaves y agua

Tecnología: Tratamiento intensivo de concentrados. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Lavado y separación sólido-líquido. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T13-E03-01 | Espesador | FT-T13-E03-01 | Solicitar al OEM |
| T13-E03-02 | filtro | FT-T13-E03-02 | Solicitar al OEM |
| T13-E03-03 | bombas | FT-T13-E03-03 | Solicitar al OEM |
| T13-E03-04 | tanque de agua recuperada | FT-T13-E03-04 | Solicitar al OEM |
| T13-E03-05 | instalación de relaves | FT-T13-E03-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T13-E03-01 — Diagrama funcional de relaves y agua
- INF-T13-E03-02 — Inventario y ubicación de activos
- INF-T13-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T13-E04 — Servicios transversales

Tecnología: Tratamiento intensivo de concentrados. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T13-E04-01 | Subestación | FT-T13-E04-01 | Solicitar al OEM |
| T13-E04-02 | MCC | FT-T13-E04-02 | Solicitar al OEM |
| T13-E04-03 | PLC/SCADA | FT-T13-E04-03 | Solicitar al OEM |
| T13-E04-04 | laboratorio | FT-T13-E04-04 | Solicitar al OEM |
| T13-E04-05 | taller | FT-T13-E04-05 | Solicitar al OEM |
| T13-E04-06 | sistemas de emergencia | FT-T13-E04-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T13-E04-01 — Diagrama funcional de servicios transversales
- INF-T13-E04-02 — Inventario y ubicación de activos
- INF-T13-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 14 — Merrill–Crowe (T14)

**Etapas:** 5 · **Registros de activos:** 24.

**Secuencia documental:** T14-E01: Lavado y separación sólido-líquido → T14-E02: Recuperación Merrill–Crowe → T14-E03: Fundición y despacho → T14-E04: Relaves y agua → T14-E05: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T14-E01 — Lavado y separación sólido-líquido

Tecnología: Merrill–Crowe. Estado: propuesta conceptual.

##### Función y criterio de selección
Lavado, arrastre de solución y claridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Recuperación Merrill–Crowe. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T14-E01-01 | Espesadores CCD | FT-T14-E01-01 | Solicitar al OEM |
| T14-E01-02 | bombas | FT-T14-E01-02 | Solicitar al OEM |
| T14-E01-03 | tanques | FT-T14-E01-03 | Solicitar al OEM |
| T14-E01-04 | filtros | FT-T14-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T14-E01-01 — Diagrama funcional de lavado y separación sólido-líquido
- INF-T14-E01-02 — Inventario y ubicación de activos
- INF-T14-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T14-E02 — Recuperación Merrill–Crowe

Tecnología: Merrill–Crowe. Estado: propuesta conceptual.

##### Función y criterio de selección
Calidad de solución, recuperación Au–Ag y control de exposición. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Lavado y separación sólido-líquido. Salida principal conceptual: Fundición y despacho. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T14-E02-01 | Módulo de clarificación | FT-T14-E02-01 | Solicitar al OEM |
| T14-E02-02 | sistema de desaireación | FT-T14-E02-02 | Solicitar al OEM |
| T14-E02-03 | módulo de precipitación | FT-T14-E02-03 | Solicitar al OEM |
| T14-E02-04 | filtro | FT-T14-E02-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T14-E02-01 — Diagrama funcional de recuperación merrill–crowe
- INF-T14-E02-02 — Inventario y ubicación de activos
- INF-T14-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [NAS](https://www.nationalacademies.org/read/26643/chapter/5)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T14-E03 — Fundición y despacho

Tecnología: Merrill–Crowe. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de metal, composición doré y custodia. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recuperación Merrill–Crowe. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T14-E03-01 | Horno | FT-T14-E03-01 | Solicitar al OEM |
| T14-E03-02 | extracción localizada | FT-T14-E03-02 | Solicitar al OEM |
| T14-E03-03 | moldes | FT-T14-E03-03 | Solicitar al OEM |
| T14-E03-04 | báscula | FT-T14-E03-04 | Solicitar al OEM |
| T14-E03-05 | bóveda | FT-T14-E03-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T14-E03-01 — Diagrama funcional de fundición y despacho
- INF-T14-E03-02 — Inventario y ubicación de activos
- INF-T14-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ADR](https://www.metso.com/portfolio/elution-and-goldroom-plant/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T14-E04 — Relaves y agua

Tecnología: Merrill–Crowe. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Fundición y despacho. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T14-E04-01 | Espesador | FT-T14-E04-01 | Solicitar al OEM |
| T14-E04-02 | filtro | FT-T14-E04-02 | Solicitar al OEM |
| T14-E04-03 | bombas | FT-T14-E04-03 | Solicitar al OEM |
| T14-E04-04 | tanque de agua recuperada | FT-T14-E04-04 | Solicitar al OEM |
| T14-E04-05 | instalación de relaves | FT-T14-E04-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T14-E04-01 — Diagrama funcional de relaves y agua
- INF-T14-E04-02 — Inventario y ubicación de activos
- INF-T14-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T14-E05 — Servicios transversales

Tecnología: Merrill–Crowe. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T14-E05-01 | Subestación | FT-T14-E05-01 | Solicitar al OEM |
| T14-E05-02 | MCC | FT-T14-E05-02 | Solicitar al OEM |
| T14-E05-03 | PLC/SCADA | FT-T14-E05-03 | Solicitar al OEM |
| T14-E05-04 | laboratorio | FT-T14-E05-04 | Solicitar al OEM |
| T14-E05-05 | taller | FT-T14-E05-05 | Solicitar al OEM |
| T14-E05-06 | sistemas de emergencia | FT-T14-E05-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T14-E05-01 — Diagrama funcional de servicios transversales
- INF-T14-E05-02 — Inventario y ubicación de activos
- INF-T14-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 15 — Gravedad + flotación (T15)

**Etapas:** 9 · **Registros de activos:** 43.

**Secuencia documental:** T15-E01: Recepción y alimentación → T15-E02: Trituración y cribado → T15-E03: Molienda y clasificación → T15-E04: Concentración Knelson semicontinua → T15-E05: Acondicionamiento de pulpa → T15-E06: Flotación rougher–scavenger–cleaner → T15-E07: Espesamiento, filtrado y despacho de concentrado → T15-E08: Relaves y agua → T15-E09: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T15-E01 — Recepción y alimentación

Tecnología: Gravedad + flotación. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Trituración y cribado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T15-E01-01 | Patio ROM | FT-T15-E01-01 | Solicitar al OEM |
| T15-E01-02 | tolva | FT-T15-E01-02 | Solicitar al OEM |
| T15-E01-03 | alimentador | FT-T15-E01-03 | Solicitar al OEM |
| T15-E01-04 | báscula | FT-T15-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T15-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T15-E01-02 — Inventario y ubicación de activos
- INF-T15-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T15-E02 — Trituración y cribado

Tecnología: Gravedad + flotación. Estado: propuesta conceptual.

##### Función y criterio de selección
Distribución granulométrica, abrasividad y disponibilidad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Molienda y clasificación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T15-E02-01 | Trituradora primaria | FT-T15-E02-01 | Solicitar al OEM |
| T15-E02-02 | trituradora secundaria | FT-T15-E02-02 | Solicitar al OEM |
| T15-E02-03 | criba | FT-T15-E02-03 | Solicitar al OEM |
| T15-E02-04 | transportador | FT-T15-E02-04 | Solicitar al OEM |
| T15-E02-05 | detector de metales | FT-T15-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T15-E02-01 — Diagrama funcional de trituración y cribado
- INF-T15-E02-02 — Inventario y ubicación de activos
- INF-T15-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T15-E03 — Molienda y clasificación

Tecnología: Gravedad + flotación. Estado: propuesta conceptual.

##### Función y criterio de selección
Liberación, índice Bond, carga circulante y energía específica. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Trituración y cribado. Salida principal conceptual: Concentración Knelson semicontinua. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T15-E03-01 | Molino | FT-T15-E03-01 | Solicitar al OEM |
| T15-E03-02 | hidrociclones | FT-T15-E03-02 | Solicitar al OEM |
| T15-E03-03 | bomba de pulpa | FT-T15-E03-03 | Solicitar al OEM |
| T15-E03-04 | sumidero | FT-T15-E03-04 | Solicitar al OEM |
| T15-E03-05 | instrumentación de densidad | FT-T15-E03-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T15-E03-01 — Diagrama funcional de molienda y clasificación
- INF-T15-E03-02 — Inventario y ubicación de activos
- INF-T15-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T15-E04 — Concentración Knelson semicontinua

Tecnología: Gravedad + flotación. Estado: propuesta conceptual.

##### Función y criterio de selección
Ensayo GRG, recuperación por ciclo e inventario de oro. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Molienda y clasificación. Salida principal conceptual: Acondicionamiento de pulpa. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T15-E04-01 | Concentrador Knelson | FT-T15-E04-01 | Solicitar al OEM |
| T15-E04-02 | criba de protección | FT-T15-E04-02 | Solicitar al OEM |
| T15-E04-03 | sistema de agua | FT-T15-E04-03 | Solicitar al OEM |
| T15-E04-04 | colector | FT-T15-E04-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T15-E04-01 — Diagrama funcional de concentración knelson semicontinua
- INF-T15-E04-02 — Inventario y ubicación de activos
- INF-T15-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [FLS](https://fls.com/en/equipment/precious-metal-recovery/gravity-concentration)
- [CON](https://consep.com.au/gold-and-mineral-processing/)
- [VKN](https://www.youtube.com/watch?v=4_2Pldf934U)
- [ACA](https://www.tandfonline.com/doi/full/10.1080/08827508.2024.2395824)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T15-E05 — Acondicionamiento de pulpa

Tecnología: Gravedad + flotación. Estado: propuesta conceptual.

##### Función y criterio de selección
Compatibilidad mineralógica y química validada por laboratorio. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Concentración Knelson semicontinua. Salida principal conceptual: Flotación rougher–scavenger–cleaner. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T15-E05-01 | Tanque agitado | FT-T15-E05-01 | Solicitar al OEM |
| T15-E05-02 | bombas dosificadoras | FT-T15-E05-02 | Solicitar al OEM |
| T15-E05-03 | instrumentos | FT-T15-E05-03 | Solicitar al OEM |
| T15-E05-04 | contención | FT-T15-E05-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T15-E05-01 — Diagrama funcional de acondicionamiento de pulpa
- INF-T15-E05-02 — Inventario y ubicación de activos
- INF-T15-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T15-E06 — Flotación rougher–scavenger–cleaner

Tecnología: Gravedad + flotación. Estado: propuesta conceptual.

##### Función y criterio de selección
Cinética, selectividad, recuperación y ley de concentrado. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Acondicionamiento de pulpa. Salida principal conceptual: Espesamiento, filtrado y despacho de concentrado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T15-E06-01 | Celdas rougher | FT-T15-E06-01 | Solicitar al OEM |
| T15-E06-02 | celdas scavenger | FT-T15-E06-02 | Solicitar al OEM |
| T15-E06-03 | celdas cleaner | FT-T15-E06-03 | Solicitar al OEM |
| T15-E06-04 | soplador | FT-T15-E06-04 | Solicitar al OEM |
| T15-E06-05 | bombas | FT-T15-E06-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T15-E06-01 — Diagrama funcional de flotación rougher–scavenger–cleaner
- INF-T15-E06-02 — Inventario y ubicación de activos
- INF-T15-E06-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T15-E07 — Espesamiento, filtrado y despacho de concentrado

Tecnología: Gravedad + flotación. Estado: propuesta conceptual.

##### Función y criterio de selección
Humedad de producto, pérdidas y términos comerciales. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Flotación rougher–scavenger–cleaner. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T15-E07-01 | Espesador | FT-T15-E07-01 | Solicitar al OEM |
| T15-E07-02 | filtro prensa | FT-T15-E07-02 | Solicitar al OEM |
| T15-E07-03 | tanque | FT-T15-E07-03 | Solicitar al OEM |
| T15-E07-04 | báscula | FT-T15-E07-04 | Solicitar al OEM |
| T15-E07-05 | almacén | FT-T15-E07-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T15-E07-01 — Diagrama funcional de espesamiento, filtrado y despacho de concentrado
- INF-T15-E07-02 — Inventario y ubicación de activos
- INF-T15-E07-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T15-E08 — Relaves y agua

Tecnología: Gravedad + flotación. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Espesamiento, filtrado y despacho de concentrado. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T15-E08-01 | Espesador | FT-T15-E08-01 | Solicitar al OEM |
| T15-E08-02 | filtro | FT-T15-E08-02 | Solicitar al OEM |
| T15-E08-03 | bombas | FT-T15-E08-03 | Solicitar al OEM |
| T15-E08-04 | tanque de agua recuperada | FT-T15-E08-04 | Solicitar al OEM |
| T15-E08-05 | instalación de relaves | FT-T15-E08-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T15-E08-01 — Diagrama funcional de relaves y agua
- INF-T15-E08-02 — Inventario y ubicación de activos
- INF-T15-E08-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T15-E09 — Servicios transversales

Tecnología: Gravedad + flotación. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T15-E09-01 | Subestación | FT-T15-E09-01 | Solicitar al OEM |
| T15-E09-02 | MCC | FT-T15-E09-02 | Solicitar al OEM |
| T15-E09-03 | PLC/SCADA | FT-T15-E09-03 | Solicitar al OEM |
| T15-E09-04 | laboratorio | FT-T15-E09-04 | Solicitar al OEM |
| T15-E09-05 | taller | FT-T15-E09-05 | Solicitar al OEM |
| T15-E09-06 | sistemas de emergencia | FT-T15-E09-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T15-E09-01 — Diagrama funcional de servicios transversales
- INF-T15-E09-02 — Inventario y ubicación de activos
- INF-T15-E09-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 16 — Gravedad + CIP (T16)

**Etapas:** 8 · **Registros de activos:** 38.

**Secuencia documental:** T16-E01: Recepción y alimentación → T16-E02: Trituración y cribado → T16-E03: Molienda y clasificación → T16-E04: Concentración Knelson semicontinua → T16-E05: Lixiviación industrial agitada → T16-E06: Adsorción en carbón posterior a lixiviación → T16-E07: Relaves y agua → T16-E08: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T16-E01 — Recepción y alimentación

Tecnología: Gravedad + CIP. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Trituración y cribado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T16-E01-01 | Patio ROM | FT-T16-E01-01 | Solicitar al OEM |
| T16-E01-02 | tolva | FT-T16-E01-02 | Solicitar al OEM |
| T16-E01-03 | alimentador | FT-T16-E01-03 | Solicitar al OEM |
| T16-E01-04 | báscula | FT-T16-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T16-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T16-E01-02 — Inventario y ubicación de activos
- INF-T16-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T16-E02 — Trituración y cribado

Tecnología: Gravedad + CIP. Estado: propuesta conceptual.

##### Función y criterio de selección
Distribución granulométrica, abrasividad y disponibilidad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Molienda y clasificación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T16-E02-01 | Trituradora primaria | FT-T16-E02-01 | Solicitar al OEM |
| T16-E02-02 | trituradora secundaria | FT-T16-E02-02 | Solicitar al OEM |
| T16-E02-03 | criba | FT-T16-E02-03 | Solicitar al OEM |
| T16-E02-04 | transportador | FT-T16-E02-04 | Solicitar al OEM |
| T16-E02-05 | detector de metales | FT-T16-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T16-E02-01 — Diagrama funcional de trituración y cribado
- INF-T16-E02-02 — Inventario y ubicación de activos
- INF-T16-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T16-E03 — Molienda y clasificación

Tecnología: Gravedad + CIP. Estado: propuesta conceptual.

##### Función y criterio de selección
Liberación, índice Bond, carga circulante y energía específica. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Trituración y cribado. Salida principal conceptual: Concentración Knelson semicontinua. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T16-E03-01 | Molino | FT-T16-E03-01 | Solicitar al OEM |
| T16-E03-02 | hidrociclones | FT-T16-E03-02 | Solicitar al OEM |
| T16-E03-03 | bomba de pulpa | FT-T16-E03-03 | Solicitar al OEM |
| T16-E03-04 | sumidero | FT-T16-E03-04 | Solicitar al OEM |
| T16-E03-05 | instrumentación de densidad | FT-T16-E03-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T16-E03-01 — Diagrama funcional de molienda y clasificación
- INF-T16-E03-02 — Inventario y ubicación de activos
- INF-T16-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T16-E04 — Concentración Knelson semicontinua

Tecnología: Gravedad + CIP. Estado: propuesta conceptual.

##### Función y criterio de selección
Ensayo GRG, recuperación por ciclo e inventario de oro. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Molienda y clasificación. Salida principal conceptual: Lixiviación industrial agitada. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T16-E04-01 | Concentrador Knelson | FT-T16-E04-01 | Solicitar al OEM |
| T16-E04-02 | criba de protección | FT-T16-E04-02 | Solicitar al OEM |
| T16-E04-03 | sistema de agua | FT-T16-E04-03 | Solicitar al OEM |
| T16-E04-04 | colector | FT-T16-E04-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T16-E04-01 — Diagrama funcional de concentración knelson semicontinua
- INF-T16-E04-02 — Inventario y ubicación de activos
- INF-T16-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [FLS](https://fls.com/en/equipment/precious-metal-recovery/gravity-concentration)
- [CON](https://consep.com.au/gold-and-mineral-processing/)
- [VKN](https://www.youtube.com/watch?v=4_2Pldf934U)
- [ACA](https://www.tandfonline.com/doi/full/10.1080/08827508.2024.2395824)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T16-E05 — Lixiviación industrial agitada

Tecnología: Gravedad + CIP. Estado: propuesta conceptual.

##### Función y criterio de selección
Ensayos de extracción, interferencias mineralógicas y control ambiental. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Concentración Knelson semicontinua. Salida principal conceptual: Adsorción en carbón posterior a lixiviación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T16-E05-01 | Reactores cerrados | FT-T16-E05-01 | Solicitar al OEM |
| T16-E05-02 | agitadores | FT-T16-E05-02 | Solicitar al OEM |
| T16-E05-03 | instrumentación | FT-T16-E05-03 | Solicitar al OEM |
| T16-E05-04 | contención | FT-T16-E05-04 | Solicitar al OEM |
| T16-E05-05 | sistemas de emergencia | FT-T16-E05-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T16-E05-01 — Diagrama funcional de lixiviación industrial agitada
- INF-T16-E05-02 — Inventario y ubicación de activos
- INF-T16-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [MET](https://www.metso.com/commodities/gold/)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [ICMI](https://cyanidecode.org/about-the-cyanide-code/the-cyanide-code/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T16-E06 — Adsorción en carbón posterior a lixiviación

Tecnología: Gravedad + CIP. Estado: propuesta conceptual.

##### Función y criterio de selección
Isotermas de adsorción, pérdidas de carbón y balance de oro. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Lixiviación industrial agitada. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T16-E06-01 | Tanques CIP | FT-T16-E06-01 | Solicitar al OEM |
| T16-E06-02 | cribas interetapa | FT-T16-E06-02 | Solicitar al OEM |
| T16-E06-03 | bombas | FT-T16-E06-03 | Solicitar al OEM |
| T16-E06-04 | cribas de seguridad | FT-T16-E06-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T16-E06-01 — Diagrama funcional de adsorción en carbón posterior a lixiviación
- INF-T16-E06-02 — Inventario y ubicación de activos
- INF-T16-E06-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [MET](https://www.metso.com/commodities/gold/)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [ICMI](https://cyanidecode.org/about-the-cyanide-code/the-cyanide-code/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T16-E07 — Relaves y agua

Tecnología: Gravedad + CIP. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Adsorción en carbón posterior a lixiviación. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T16-E07-01 | Espesador | FT-T16-E07-01 | Solicitar al OEM |
| T16-E07-02 | filtro | FT-T16-E07-02 | Solicitar al OEM |
| T16-E07-03 | bombas | FT-T16-E07-03 | Solicitar al OEM |
| T16-E07-04 | tanque de agua recuperada | FT-T16-E07-04 | Solicitar al OEM |
| T16-E07-05 | instalación de relaves | FT-T16-E07-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T16-E07-01 — Diagrama funcional de relaves y agua
- INF-T16-E07-02 — Inventario y ubicación de activos
- INF-T16-E07-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T16-E08 — Servicios transversales

Tecnología: Gravedad + CIP. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T16-E08-01 | Subestación | FT-T16-E08-01 | Solicitar al OEM |
| T16-E08-02 | MCC | FT-T16-E08-02 | Solicitar al OEM |
| T16-E08-03 | PLC/SCADA | FT-T16-E08-03 | Solicitar al OEM |
| T16-E08-04 | laboratorio | FT-T16-E08-04 | Solicitar al OEM |
| T16-E08-05 | taller | FT-T16-E08-05 | Solicitar al OEM |
| T16-E08-06 | sistemas de emergencia | FT-T16-E08-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T16-E08-01 — Diagrama funcional de servicios transversales
- INF-T16-E08-02 — Inventario y ubicación de activos
- INF-T16-E08-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 17 — Gravedad + CIL (T17)

**Etapas:** 7 · **Registros de activos:** 34.

**Secuencia documental:** T17-E01: Recepción y alimentación → T17-E02: Trituración y cribado → T17-E03: Molienda y clasificación → T17-E04: Concentración Knelson semicontinua → T17-E05: Lixiviación y adsorción simultáneas → T17-E06: Relaves y agua → T17-E07: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T17-E01 — Recepción y alimentación

Tecnología: Gravedad + CIL. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Trituración y cribado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T17-E01-01 | Patio ROM | FT-T17-E01-01 | Solicitar al OEM |
| T17-E01-02 | tolva | FT-T17-E01-02 | Solicitar al OEM |
| T17-E01-03 | alimentador | FT-T17-E01-03 | Solicitar al OEM |
| T17-E01-04 | báscula | FT-T17-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T17-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T17-E01-02 — Inventario y ubicación de activos
- INF-T17-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T17-E02 — Trituración y cribado

Tecnología: Gravedad + CIL. Estado: propuesta conceptual.

##### Función y criterio de selección
Distribución granulométrica, abrasividad y disponibilidad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Molienda y clasificación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T17-E02-01 | Trituradora primaria | FT-T17-E02-01 | Solicitar al OEM |
| T17-E02-02 | trituradora secundaria | FT-T17-E02-02 | Solicitar al OEM |
| T17-E02-03 | criba | FT-T17-E02-03 | Solicitar al OEM |
| T17-E02-04 | transportador | FT-T17-E02-04 | Solicitar al OEM |
| T17-E02-05 | detector de metales | FT-T17-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T17-E02-01 — Diagrama funcional de trituración y cribado
- INF-T17-E02-02 — Inventario y ubicación de activos
- INF-T17-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T17-E03 — Molienda y clasificación

Tecnología: Gravedad + CIL. Estado: propuesta conceptual.

##### Función y criterio de selección
Liberación, índice Bond, carga circulante y energía específica. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Trituración y cribado. Salida principal conceptual: Concentración Knelson semicontinua. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T17-E03-01 | Molino | FT-T17-E03-01 | Solicitar al OEM |
| T17-E03-02 | hidrociclones | FT-T17-E03-02 | Solicitar al OEM |
| T17-E03-03 | bomba de pulpa | FT-T17-E03-03 | Solicitar al OEM |
| T17-E03-04 | sumidero | FT-T17-E03-04 | Solicitar al OEM |
| T17-E03-05 | instrumentación de densidad | FT-T17-E03-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T17-E03-01 — Diagrama funcional de molienda y clasificación
- INF-T17-E03-02 — Inventario y ubicación de activos
- INF-T17-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T17-E04 — Concentración Knelson semicontinua

Tecnología: Gravedad + CIL. Estado: propuesta conceptual.

##### Función y criterio de selección
Ensayo GRG, recuperación por ciclo e inventario de oro. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Molienda y clasificación. Salida principal conceptual: Lixiviación y adsorción simultáneas. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T17-E04-01 | Concentrador Knelson | FT-T17-E04-01 | Solicitar al OEM |
| T17-E04-02 | criba de protección | FT-T17-E04-02 | Solicitar al OEM |
| T17-E04-03 | sistema de agua | FT-T17-E04-03 | Solicitar al OEM |
| T17-E04-04 | colector | FT-T17-E04-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T17-E04-01 — Diagrama funcional de concentración knelson semicontinua
- INF-T17-E04-02 — Inventario y ubicación de activos
- INF-T17-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [FLS](https://fls.com/en/equipment/precious-metal-recovery/gravity-concentration)
- [CON](https://consep.com.au/gold-and-mineral-processing/)
- [VKN](https://www.youtube.com/watch?v=4_2Pldf934U)
- [ACA](https://www.tandfonline.com/doi/full/10.1080/08827508.2024.2395824)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T17-E05 — Lixiviación y adsorción simultáneas

Tecnología: Gravedad + CIL. Estado: propuesta conceptual.

##### Función y criterio de selección
Cinética integrada, preg-robbing y balance de carbón. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Concentración Knelson semicontinua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T17-E05-01 | Reactores CIL | FT-T17-E05-01 | Solicitar al OEM |
| T17-E05-02 | agitadores | FT-T17-E05-02 | Solicitar al OEM |
| T17-E05-03 | cribas interetapa | FT-T17-E05-03 | Solicitar al OEM |
| T17-E05-04 | bombas | FT-T17-E05-04 | Solicitar al OEM |
| T17-E05-05 | instrumentación | FT-T17-E05-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T17-E05-01 — Diagrama funcional de lixiviación y adsorción simultáneas
- INF-T17-E05-02 — Inventario y ubicación de activos
- INF-T17-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [MET](https://www.metso.com/commodities/gold/)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [ICMI](https://cyanidecode.org/about-the-cyanide-code/the-cyanide-code/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T17-E06 — Relaves y agua

Tecnología: Gravedad + CIL. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Lixiviación y adsorción simultáneas. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T17-E06-01 | Espesador | FT-T17-E06-01 | Solicitar al OEM |
| T17-E06-02 | filtro | FT-T17-E06-02 | Solicitar al OEM |
| T17-E06-03 | bombas | FT-T17-E06-03 | Solicitar al OEM |
| T17-E06-04 | tanque de agua recuperada | FT-T17-E06-04 | Solicitar al OEM |
| T17-E06-05 | instalación de relaves | FT-T17-E06-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T17-E06-01 — Diagrama funcional de relaves y agua
- INF-T17-E06-02 — Inventario y ubicación de activos
- INF-T17-E06-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T17-E07 — Servicios transversales

Tecnología: Gravedad + CIL. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T17-E07-01 | Subestación | FT-T17-E07-01 | Solicitar al OEM |
| T17-E07-02 | MCC | FT-T17-E07-02 | Solicitar al OEM |
| T17-E07-03 | PLC/SCADA | FT-T17-E07-03 | Solicitar al OEM |
| T17-E07-04 | laboratorio | FT-T17-E07-04 | Solicitar al OEM |
| T17-E07-05 | taller | FT-T17-E07-05 | Solicitar al OEM |
| T17-E07-06 | sistemas de emergencia | FT-T17-E07-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T17-E07-01 — Diagrama funcional de servicios transversales
- INF-T17-E07-02 — Inventario y ubicación de activos
- INF-T17-E07-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 18 — Recuperación final Zadra (T18)

**Etapas:** 5 · **Registros de activos:** 24.

**Secuencia documental:** T18-E01: Elución Zadra → T18-E02: Electroobtención → T18-E03: Regeneración de carbón → T18-E04: Fundición y despacho → T18-E05: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T18-E01 — Elución Zadra

Tecnología: Recuperación final Zadra. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de carbón y oro; especificación OEM. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Electroobtención. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T18-E01-01 | Módulo de elución | FT-T18-E01-01 | Solicitar al OEM |
| T18-E01-02 | columnas | FT-T18-E01-02 | Solicitar al OEM |
| T18-E01-03 | intercambiador | FT-T18-E01-03 | Solicitar al OEM |
| T18-E01-04 | instrumentación | FT-T18-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T18-E01-01 — Diagrama funcional de elución zadra
- INF-T18-E01-02 — Inventario y ubicación de activos
- INF-T18-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ADR](https://www.metso.com/portfolio/elution-and-goldroom-plant/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T18-E02 — Electroobtención

Tecnología: Recuperación final Zadra. Estado: propuesta conceptual.

##### Función y criterio de selección
Eficiencia eléctrica, inventario de metal y seguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Elución Zadra. Salida principal conceptual: Regeneración de carbón. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T18-E02-01 | Celdas | FT-T18-E02-01 | Solicitar al OEM |
| T18-E02-02 | rectificador | FT-T18-E02-02 | Solicitar al OEM |
| T18-E02-03 | tanque | FT-T18-E02-03 | Solicitar al OEM |
| T18-E02-04 | ventilación | FT-T18-E02-04 | Solicitar al OEM |
| T18-E02-05 | filtros | FT-T18-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T18-E02-01 — Diagrama funcional de electroobtención
- INF-T18-E02-02 — Inventario y ubicación de activos
- INF-T18-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ADR](https://www.metso.com/portfolio/elution-and-goldroom-plant/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T18-E03 — Regeneración de carbón

Tecnología: Recuperación final Zadra. Estado: propuesta conceptual.

##### Función y criterio de selección
Actividad residual, atrición y emisiones. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Electroobtención. Salida principal conceptual: Fundición y despacho. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T18-E03-01 | Horno de regeneración | FT-T18-E03-01 | Solicitar al OEM |
| T18-E03-02 | enfriador | FT-T18-E03-02 | Solicitar al OEM |
| T18-E03-03 | criba | FT-T18-E03-03 | Solicitar al OEM |
| T18-E03-04 | transportador | FT-T18-E03-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T18-E03-01 — Diagrama funcional de regeneración de carbón
- INF-T18-E03-02 — Inventario y ubicación de activos
- INF-T18-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ADR](https://www.metso.com/portfolio/elution-and-goldroom-plant/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T18-E04 — Fundición y despacho

Tecnología: Recuperación final Zadra. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de metal, composición doré y custodia. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Regeneración de carbón. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T18-E04-01 | Horno | FT-T18-E04-01 | Solicitar al OEM |
| T18-E04-02 | extracción localizada | FT-T18-E04-02 | Solicitar al OEM |
| T18-E04-03 | moldes | FT-T18-E04-03 | Solicitar al OEM |
| T18-E04-04 | báscula | FT-T18-E04-04 | Solicitar al OEM |
| T18-E04-05 | bóveda | FT-T18-E04-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T18-E04-01 — Diagrama funcional de fundición y despacho
- INF-T18-E04-02 — Inventario y ubicación de activos
- INF-T18-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ADR](https://www.metso.com/portfolio/elution-and-goldroom-plant/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T18-E05 — Servicios transversales

Tecnología: Recuperación final Zadra. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Fundición y despacho. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T18-E05-01 | Subestación | FT-T18-E05-01 | Solicitar al OEM |
| T18-E05-02 | MCC | FT-T18-E05-02 | Solicitar al OEM |
| T18-E05-03 | PLC/SCADA | FT-T18-E05-03 | Solicitar al OEM |
| T18-E05-04 | laboratorio | FT-T18-E05-04 | Solicitar al OEM |
| T18-E05-05 | taller | FT-T18-E05-05 | Solicitar al OEM |
| T18-E05-06 | sistemas de emergencia | FT-T18-E05-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T18-E05-01 — Diagrama funcional de servicios transversales
- INF-T18-E05-02 — Inventario y ubicación de activos
- INF-T18-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 19 — Ore sorting (T19)

**Etapas:** 4 · **Registros de activos:** 20.

**Secuencia documental:** T19-E01: Recepción y alimentación → T19-E02: Trituración y cribado → T19-E03: Clasificación por sensores → T19-E04: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T19-E01 — Recepción y alimentación

Tecnología: Ore sorting. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Trituración y cribado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T19-E01-01 | Patio ROM | FT-T19-E01-01 | Solicitar al OEM |
| T19-E01-02 | tolva | FT-T19-E01-02 | Solicitar al OEM |
| T19-E01-03 | alimentador | FT-T19-E01-03 | Solicitar al OEM |
| T19-E01-04 | báscula | FT-T19-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T19-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T19-E01-02 — Inventario y ubicación de activos
- INF-T19-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T19-E02 — Trituración y cribado

Tecnología: Ore sorting. Estado: propuesta conceptual.

##### Función y criterio de selección
Distribución granulométrica, abrasividad y disponibilidad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Clasificación por sensores. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T19-E02-01 | Trituradora primaria | FT-T19-E02-01 | Solicitar al OEM |
| T19-E02-02 | trituradora secundaria | FT-T19-E02-02 | Solicitar al OEM |
| T19-E02-03 | criba | FT-T19-E02-03 | Solicitar al OEM |
| T19-E02-04 | transportador | FT-T19-E02-04 | Solicitar al OEM |
| T19-E02-05 | detector de metales | FT-T19-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T19-E02-01 — Diagrama funcional de trituración y cribado
- INF-T19-E02-02 — Inventario y ubicación de activos
- INF-T19-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T19-E03 — Clasificación por sensores

Tecnología: Ore sorting. Estado: propuesta conceptual.

##### Función y criterio de selección
Curvas rechazo–recuperación, representatividad y calibración. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Trituración y cribado. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T19-E03-01 | Clasificador óptico o XRT | FT-T19-E03-01 | Solicitar al OEM |
| T19-E03-02 | alimentador | FT-T19-E03-02 | Solicitar al OEM |
| T19-E03-03 | cinta | FT-T19-E03-03 | Solicitar al OEM |
| T19-E03-04 | expulsión | FT-T19-E03-04 | Solicitar al OEM |
| T19-E03-05 | control | FT-T19-E03-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T19-E03-01 — Diagrama funcional de clasificación por sensores
- INF-T19-E03-02 — Inventario y ubicación de activos
- INF-T19-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [SOR](https://www.tomra.com/mining/media-center/customer-stories/vertex-minerals-gold-laser-sorting)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T19-E04 — Servicios transversales

Tecnología: Ore sorting. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Clasificación por sensores. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T19-E04-01 | Subestación | FT-T19-E04-01 | Solicitar al OEM |
| T19-E04-02 | MCC | FT-T19-E04-02 | Solicitar al OEM |
| T19-E04-03 | PLC/SCADA | FT-T19-E04-03 | Solicitar al OEM |
| T19-E04-04 | laboratorio | FT-T19-E04-04 | Solicitar al OEM |
| T19-E04-05 | taller | FT-T19-E04-05 | Solicitar al OEM |
| T19-E04-06 | sistemas de emergencia | FT-T19-E04-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T19-E04-01 — Diagrama funcional de servicios transversales
- INF-T19-E04-02 — Inventario y ubicación de activos
- INF-T19-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 20 — Molienda convencional (T20)

**Etapas:** 4 · **Registros de activos:** 20.

**Secuencia documental:** T20-E01: Recepción y alimentación → T20-E02: Trituración y cribado → T20-E03: Molienda y clasificación → T20-E04: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T20-E01 — Recepción y alimentación

Tecnología: Molienda convencional. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Trituración y cribado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T20-E01-01 | Patio ROM | FT-T20-E01-01 | Solicitar al OEM |
| T20-E01-02 | tolva | FT-T20-E01-02 | Solicitar al OEM |
| T20-E01-03 | alimentador | FT-T20-E01-03 | Solicitar al OEM |
| T20-E01-04 | báscula | FT-T20-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T20-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T20-E01-02 — Inventario y ubicación de activos
- INF-T20-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T20-E02 — Trituración y cribado

Tecnología: Molienda convencional. Estado: propuesta conceptual.

##### Función y criterio de selección
Distribución granulométrica, abrasividad y disponibilidad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Molienda y clasificación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T20-E02-01 | Trituradora primaria | FT-T20-E02-01 | Solicitar al OEM |
| T20-E02-02 | trituradora secundaria | FT-T20-E02-02 | Solicitar al OEM |
| T20-E02-03 | criba | FT-T20-E02-03 | Solicitar al OEM |
| T20-E02-04 | transportador | FT-T20-E02-04 | Solicitar al OEM |
| T20-E02-05 | detector de metales | FT-T20-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T20-E02-01 — Diagrama funcional de trituración y cribado
- INF-T20-E02-02 — Inventario y ubicación de activos
- INF-T20-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T20-E03 — Molienda y clasificación

Tecnología: Molienda convencional. Estado: propuesta conceptual.

##### Función y criterio de selección
Liberación, índice Bond, carga circulante y energía específica. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Trituración y cribado. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T20-E03-01 | Molino | FT-T20-E03-01 | Solicitar al OEM |
| T20-E03-02 | hidrociclones | FT-T20-E03-02 | Solicitar al OEM |
| T20-E03-03 | bomba de pulpa | FT-T20-E03-03 | Solicitar al OEM |
| T20-E03-04 | sumidero | FT-T20-E03-04 | Solicitar al OEM |
| T20-E03-05 | instrumentación de densidad | FT-T20-E03-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T20-E03-01 — Diagrama funcional de molienda y clasificación
- INF-T20-E03-02 — Inventario y ubicación de activos
- INF-T20-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T20-E04 — Servicios transversales

Tecnología: Molienda convencional. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Molienda y clasificación. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T20-E04-01 | Subestación | FT-T20-E04-01 | Solicitar al OEM |
| T20-E04-02 | MCC | FT-T20-E04-02 | Solicitar al OEM |
| T20-E04-03 | PLC/SCADA | FT-T20-E04-03 | Solicitar al OEM |
| T20-E04-04 | laboratorio | FT-T20-E04-04 | Solicitar al OEM |
| T20-E04-05 | taller | FT-T20-E04-05 | Solicitar al OEM |
| T20-E04-06 | sistemas de emergencia | FT-T20-E04-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T20-E04-01 — Diagrama funcional de servicios transversales
- INF-T20-E04-02 — Inventario y ubicación de activos
- INF-T20-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 21 — Falcon (T21)

**Etapas:** 6 · **Registros de activos:** 29.

**Secuencia documental:** T21-E01: Recepción y alimentación → T21-E02: Molienda y clasificación → T21-E03: Concentración Falcon → T21-E04: Espesamiento, filtrado y despacho de concentrado → T21-E05: Relaves y agua → T21-E06: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T21-E01 — Recepción y alimentación

Tecnología: Falcon. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Molienda y clasificación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T21-E01-01 | Patio ROM | FT-T21-E01-01 | Solicitar al OEM |
| T21-E01-02 | tolva | FT-T21-E01-02 | Solicitar al OEM |
| T21-E01-03 | alimentador | FT-T21-E01-03 | Solicitar al OEM |
| T21-E01-04 | báscula | FT-T21-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T21-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T21-E01-02 — Inventario y ubicación de activos
- INF-T21-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T21-E02 — Molienda y clasificación

Tecnología: Falcon. Estado: propuesta conceptual.

##### Función y criterio de selección
Liberación, índice Bond, carga circulante y energía específica. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Concentración Falcon. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T21-E02-01 | Molino | FT-T21-E02-01 | Solicitar al OEM |
| T21-E02-02 | hidrociclones | FT-T21-E02-02 | Solicitar al OEM |
| T21-E02-03 | bomba de pulpa | FT-T21-E02-03 | Solicitar al OEM |
| T21-E02-04 | sumidero | FT-T21-E02-04 | Solicitar al OEM |
| T21-E02-05 | instrumentación de densidad | FT-T21-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T21-E02-01 — Diagrama funcional de molienda y clasificación
- INF-T21-E02-02 — Inventario y ubicación de activos
- INF-T21-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T21-E03 — Concentración Falcon

Tecnología: Falcon. Estado: propuesta conceptual.

##### Función y criterio de selección
Selección SB/C/UF mediante pruebas, no por equivalencia nominal. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Molienda y clasificación. Salida principal conceptual: Espesamiento, filtrado y despacho de concentrado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T21-E03-01 | Concentrador Falcon | FT-T21-E03-01 | Solicitar al OEM |
| T21-E03-02 | variador | FT-T21-E03-02 | Solicitar al OEM |
| T21-E03-03 | criba | FT-T21-E03-03 | Solicitar al OEM |
| T21-E03-04 | colector | FT-T21-E03-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T21-E03-01 — Diagrama funcional de concentración falcon
- INF-T21-E03-02 — Inventario y ubicación de activos
- INF-T21-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [FAL](https://www.seprosystems.com/sepro-products/concentrators/)
- [VID](https://labs.seprosystems.com/resources/)
- [ACA](https://www.tandfonline.com/doi/full/10.1080/08827508.2024.2395824)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T21-E04 — Espesamiento, filtrado y despacho de concentrado

Tecnología: Falcon. Estado: propuesta conceptual.

##### Función y criterio de selección
Humedad de producto, pérdidas y términos comerciales. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Concentración Falcon. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T21-E04-01 | Espesador | FT-T21-E04-01 | Solicitar al OEM |
| T21-E04-02 | filtro prensa | FT-T21-E04-02 | Solicitar al OEM |
| T21-E04-03 | tanque | FT-T21-E04-03 | Solicitar al OEM |
| T21-E04-04 | báscula | FT-T21-E04-04 | Solicitar al OEM |
| T21-E04-05 | almacén | FT-T21-E04-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T21-E04-01 — Diagrama funcional de espesamiento, filtrado y despacho de concentrado
- INF-T21-E04-02 — Inventario y ubicación de activos
- INF-T21-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T21-E05 — Relaves y agua

Tecnología: Falcon. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Espesamiento, filtrado y despacho de concentrado. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T21-E05-01 | Espesador | FT-T21-E05-01 | Solicitar al OEM |
| T21-E05-02 | filtro | FT-T21-E05-02 | Solicitar al OEM |
| T21-E05-03 | bombas | FT-T21-E05-03 | Solicitar al OEM |
| T21-E05-04 | tanque de agua recuperada | FT-T21-E05-04 | Solicitar al OEM |
| T21-E05-05 | instalación de relaves | FT-T21-E05-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T21-E05-01 — Diagrama funcional de relaves y agua
- INF-T21-E05-02 — Inventario y ubicación de activos
- INF-T21-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T21-E06 — Servicios transversales

Tecnología: Falcon. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T21-E06-01 | Subestación | FT-T21-E06-01 | Solicitar al OEM |
| T21-E06-02 | MCC | FT-T21-E06-02 | Solicitar al OEM |
| T21-E06-03 | PLC/SCADA | FT-T21-E06-03 | Solicitar al OEM |
| T21-E06-04 | laboratorio | FT-T21-E06-04 | Solicitar al OEM |
| T21-E06-05 | taller | FT-T21-E06-05 | Solicitar al OEM |
| T21-E06-06 | sistemas de emergencia | FT-T21-E06-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T21-E06-01 — Diagrama funcional de servicios transversales
- INF-T21-E06-02 — Inventario y ubicación de activos
- INF-T21-E06-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 22 — Lixiviación en patio (T22)

**Etapas:** 6 · **Registros de activos:** 29.

**Secuencia documental:** T22-E01: Recepción y alimentación → T22-E02: Trituración y cribado → T22-E03: Lixiviación moderna en patio → T22-E04: Gestión de soluciones → T22-E05: Relaves y agua → T22-E06: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T22-E01 — Recepción y alimentación

Tecnología: Lixiviación en patio. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Trituración y cribado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T22-E01-01 | Patio ROM | FT-T22-E01-01 | Solicitar al OEM |
| T22-E01-02 | tolva | FT-T22-E01-02 | Solicitar al OEM |
| T22-E01-03 | alimentador | FT-T22-E01-03 | Solicitar al OEM |
| T22-E01-04 | báscula | FT-T22-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T22-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T22-E01-02 — Inventario y ubicación de activos
- INF-T22-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T22-E02 — Trituración y cribado

Tecnología: Lixiviación en patio. Estado: propuesta conceptual.

##### Función y criterio de selección
Distribución granulométrica, abrasividad y disponibilidad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Lixiviación moderna en patio. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T22-E02-01 | Trituradora primaria | FT-T22-E02-01 | Solicitar al OEM |
| T22-E02-02 | trituradora secundaria | FT-T22-E02-02 | Solicitar al OEM |
| T22-E02-03 | criba | FT-T22-E02-03 | Solicitar al OEM |
| T22-E02-04 | transportador | FT-T22-E02-04 | Solicitar al OEM |
| T22-E02-05 | detector de metales | FT-T22-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T22-E02-01 — Diagrama funcional de trituración y cribado
- INF-T22-E02-02 — Inventario y ubicación de activos
- INF-T22-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T22-E03 — Lixiviación moderna en patio

Tecnología: Lixiviación en patio. Estado: propuesta conceptual.

##### Función y criterio de selección
Diferenciar de amalgamación histórica; evaluar permeabilidad y contención. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Trituración y cribado. Salida principal conceptual: Gestión de soluciones. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T22-E03-01 | Patio impermeabilizado | FT-T22-E03-01 | Solicitar al OEM |
| T22-E03-02 | drenaje | FT-T22-E03-02 | Solicitar al OEM |
| T22-E03-03 | colectores | FT-T22-E03-03 | Solicitar al OEM |
| T22-E03-04 | bombas | FT-T22-E03-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T22-E03-01 — Diagrama funcional de lixiviación moderna en patio
- INF-T22-E03-02 — Inventario y ubicación de activos
- INF-T22-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [ICMI](https://cyanidecode.org/about-the-cyanide-code/the-cyanide-code/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T22-E04 — Gestión de soluciones

Tecnología: Lixiviación en patio. Estado: propuesta conceptual.

##### Función y criterio de selección
Capacidad frente a eventos meteorológicos, integridad y balance hídrico. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Lixiviación moderna en patio. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T22-E04-01 | Pozas | FT-T22-E04-01 | Solicitar al OEM |
| T22-E04-02 | bombas | FT-T22-E04-02 | Solicitar al OEM |
| T22-E04-03 | tuberías | FT-T22-E04-03 | Solicitar al OEM |
| T22-E04-04 | detección de fugas | FT-T22-E04-04 | Solicitar al OEM |
| T22-E04-05 | instrumentación | FT-T22-E04-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T22-E04-01 — Diagrama funcional de gestión de soluciones
- INF-T22-E04-02 — Inventario y ubicación de activos
- INF-T22-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ICMI](https://cyanidecode.org/about-the-cyanide-code/the-cyanide-code/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T22-E05 — Relaves y agua

Tecnología: Lixiviación en patio. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Gestión de soluciones. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T22-E05-01 | Espesador | FT-T22-E05-01 | Solicitar al OEM |
| T22-E05-02 | filtro | FT-T22-E05-02 | Solicitar al OEM |
| T22-E05-03 | bombas | FT-T22-E05-03 | Solicitar al OEM |
| T22-E05-04 | tanque de agua recuperada | FT-T22-E05-04 | Solicitar al OEM |
| T22-E05-05 | instalación de relaves | FT-T22-E05-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T22-E05-01 — Diagrama funcional de relaves y agua
- INF-T22-E05-02 — Inventario y ubicación de activos
- INF-T22-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T22-E06 — Servicios transversales

Tecnología: Lixiviación en patio. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T22-E06-01 | Subestación | FT-T22-E06-01 | Solicitar al OEM |
| T22-E06-02 | MCC | FT-T22-E06-02 | Solicitar al OEM |
| T22-E06-03 | PLC/SCADA | FT-T22-E06-03 | Solicitar al OEM |
| T22-E06-04 | laboratorio | FT-T22-E06-04 | Solicitar al OEM |
| T22-E06-05 | taller | FT-T22-E06-05 | Solicitar al OEM |
| T22-E06-06 | sistemas de emergencia | FT-T22-E06-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T22-E06-01 — Diagrama funcional de servicios transversales
- INF-T22-E06-02 — Inventario y ubicación de activos
- INF-T22-E06-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 23 — BIOX (T23)

**Etapas:** 4 · **Registros de activos:** 20.

**Secuencia documental:** T23-E01: Biooxidación → T23-E02: Acondicionamiento de residuos de oxidación → T23-E03: Relaves y agua → T23-E04: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T23-E01 — Biooxidación

Tecnología: BIOX. Estado: propuesta conceptual.

##### Función y criterio de selección
Ensayos de biooxidación, adaptación y gestión ambiental. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Acondicionamiento de residuos de oxidación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T23-E01-01 | Biorreactores | FT-T23-E01-01 | Solicitar al OEM |
| T23-E01-02 | agitadores | FT-T23-E01-02 | Solicitar al OEM |
| T23-E01-03 | aireación | FT-T23-E01-03 | Solicitar al OEM |
| T23-E01-04 | intercambiadores | FT-T23-E01-04 | Solicitar al OEM |
| T23-E01-05 | control | FT-T23-E01-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T23-E01-01 — Diagrama funcional de biooxidación
- INF-T23-E01-02 — Inventario y ubicación de activos
- INF-T23-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [BIO](https://www.metso.com/portfolio/biox-process/)
- [REF](https://www.metso.com/insights/blog/mining-and-metals/complete-process-and-equipment-solutions-for-refractory-gold-treatment/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T23-E02 — Acondicionamiento de residuos de oxidación

Tecnología: BIOX. Estado: propuesta conceptual.

##### Función y criterio de selección
Estabilidad química y aceptación del circuito receptor. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Biooxidación. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T23-E02-01 | Reactores | FT-T23-E02-01 | Solicitar al OEM |
| T23-E02-02 | separación sólido-líquido | FT-T23-E02-02 | Solicitar al OEM |
| T23-E02-03 | contención | FT-T23-E02-03 | Solicitar al OEM |
| T23-E02-04 | monitoreo | FT-T23-E02-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T23-E02-01 — Diagrama funcional de acondicionamiento de residuos de oxidación
- INF-T23-E02-02 — Inventario y ubicación de activos
- INF-T23-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T23-E03 — Relaves y agua

Tecnología: BIOX. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Acondicionamiento de residuos de oxidación. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T23-E03-01 | Espesador | FT-T23-E03-01 | Solicitar al OEM |
| T23-E03-02 | filtro | FT-T23-E03-02 | Solicitar al OEM |
| T23-E03-03 | bombas | FT-T23-E03-03 | Solicitar al OEM |
| T23-E03-04 | tanque de agua recuperada | FT-T23-E03-04 | Solicitar al OEM |
| T23-E03-05 | instalación de relaves | FT-T23-E03-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T23-E03-01 — Diagrama funcional de relaves y agua
- INF-T23-E03-02 — Inventario y ubicación de activos
- INF-T23-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T23-E04 — Servicios transversales

Tecnología: BIOX. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T23-E04-01 | Subestación | FT-T23-E04-01 | Solicitar al OEM |
| T23-E04-02 | MCC | FT-T23-E04-02 | Solicitar al OEM |
| T23-E04-03 | PLC/SCADA | FT-T23-E04-03 | Solicitar al OEM |
| T23-E04-04 | laboratorio | FT-T23-E04-04 | Solicitar al OEM |
| T23-E04-05 | taller | FT-T23-E04-05 | Solicitar al OEM |
| T23-E04-06 | sistemas de emergencia | FT-T23-E04-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T23-E04-01 — Diagrama funcional de servicios transversales
- INF-T23-E04-02 — Inventario y ubicación de activos
- INF-T23-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 24 — POX (T24)

**Etapas:** 4 · **Registros de activos:** 19.

**Secuencia documental:** T24-E01: Oxidación a presión → T24-E02: Acondicionamiento de residuos de oxidación → T24-E03: Relaves y agua → T24-E04: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T24-E01 — Oxidación a presión

Tecnología: POX. Estado: propuesta conceptual.

##### Función y criterio de selección
Ensayos especializados, integridad mecánica y análisis de riesgos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Acondicionamiento de residuos de oxidación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T24-E01-01 | Autoclave certificada | FT-T24-E01-01 | Solicitar al OEM |
| T24-E01-02 | sistemas auxiliares | FT-T24-E01-02 | Solicitar al OEM |
| T24-E01-03 | instrumentación | FT-T24-E01-03 | Solicitar al OEM |
| T24-E01-04 | tratamiento de gases | FT-T24-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T24-E01-01 — Diagrama funcional de oxidación a presión
- INF-T24-E01-02 — Inventario y ubicación de activos
- INF-T24-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [REF](https://www.metso.com/insights/blog/mining-and-metals/complete-process-and-equipment-solutions-for-refractory-gold-treatment/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T24-E02 — Acondicionamiento de residuos de oxidación

Tecnología: POX. Estado: propuesta conceptual.

##### Función y criterio de selección
Estabilidad química y aceptación del circuito receptor. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Oxidación a presión. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T24-E02-01 | Reactores | FT-T24-E02-01 | Solicitar al OEM |
| T24-E02-02 | separación sólido-líquido | FT-T24-E02-02 | Solicitar al OEM |
| T24-E02-03 | contención | FT-T24-E02-03 | Solicitar al OEM |
| T24-E02-04 | monitoreo | FT-T24-E02-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T24-E02-01 — Diagrama funcional de acondicionamiento de residuos de oxidación
- INF-T24-E02-02 — Inventario y ubicación de activos
- INF-T24-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T24-E03 — Relaves y agua

Tecnología: POX. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Acondicionamiento de residuos de oxidación. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T24-E03-01 | Espesador | FT-T24-E03-01 | Solicitar al OEM |
| T24-E03-02 | filtro | FT-T24-E03-02 | Solicitar al OEM |
| T24-E03-03 | bombas | FT-T24-E03-03 | Solicitar al OEM |
| T24-E03-04 | tanque de agua recuperada | FT-T24-E03-04 | Solicitar al OEM |
| T24-E03-05 | instalación de relaves | FT-T24-E03-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T24-E03-01 — Diagrama funcional de relaves y agua
- INF-T24-E03-02 — Inventario y ubicación de activos
- INF-T24-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T24-E04 — Servicios transversales

Tecnología: POX. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T24-E04-01 | Subestación | FT-T24-E04-01 | Solicitar al OEM |
| T24-E04-02 | MCC | FT-T24-E04-02 | Solicitar al OEM |
| T24-E04-03 | PLC/SCADA | FT-T24-E04-03 | Solicitar al OEM |
| T24-E04-04 | laboratorio | FT-T24-E04-04 | Solicitar al OEM |
| T24-E04-05 | taller | FT-T24-E04-05 | Solicitar al OEM |
| T24-E04-06 | sistemas de emergencia | FT-T24-E04-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T24-E04-01 — Diagrama funcional de servicios transversales
- INF-T24-E04-02 — Inventario y ubicación de activos
- INF-T24-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 25 — Albion (T25)

**Etapas:** 5 · **Registros de activos:** 23.

**Secuencia documental:** T25-E01: Molienda ultrafina → T25-E02: Oxidación atmosférica Albion → T25-E03: Acondicionamiento de residuos de oxidación → T25-E04: Relaves y agua → T25-E05: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T25-E01 — Molienda ultrafina

Tecnología: Albion. Estado: propuesta conceptual.

##### Función y criterio de selección
Liberación y energía específica. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Oxidación atmosférica Albion. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T25-E01-01 | Molino agitado | FT-T25-E01-01 | Solicitar al OEM |
| T25-E01-02 | clasificación | FT-T25-E01-02 | Solicitar al OEM |
| T25-E01-03 | bombas | FT-T25-E01-03 | Solicitar al OEM |
| T25-E01-04 | enfriamiento | FT-T25-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T25-E01-01 — Diagrama funcional de molienda ultrafina
- INF-T25-E01-02 — Inventario y ubicación de activos
- INF-T25-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ALB](https://www.glencoretechnology.com/en/technologies/albion-process)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T25-E02 — Oxidación atmosférica Albion

Tecnología: Albion. Estado: propuesta conceptual.

##### Función y criterio de selección
Ensayos bajo licencia y evaluación de residuos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Molienda ultrafina. Salida principal conceptual: Acondicionamiento de residuos de oxidación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T25-E02-01 | Reactores propietarios | FT-T25-E02-01 | Solicitar al OEM |
| T25-E02-02 | agitación | FT-T25-E02-02 | Solicitar al OEM |
| T25-E02-03 | instrumentación | FT-T25-E02-03 | Solicitar al OEM |
| T25-E02-04 | servicios | FT-T25-E02-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T25-E02-01 — Diagrama funcional de oxidación atmosférica albion
- INF-T25-E02-02 — Inventario y ubicación de activos
- INF-T25-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ALB](https://www.glencoretechnology.com/en/technologies/albion-process)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T25-E03 — Acondicionamiento de residuos de oxidación

Tecnología: Albion. Estado: propuesta conceptual.

##### Función y criterio de selección
Estabilidad química y aceptación del circuito receptor. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Oxidación atmosférica Albion. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T25-E03-01 | Reactores | FT-T25-E03-01 | Solicitar al OEM |
| T25-E03-02 | separación sólido-líquido | FT-T25-E03-02 | Solicitar al OEM |
| T25-E03-03 | contención | FT-T25-E03-03 | Solicitar al OEM |
| T25-E03-04 | monitoreo | FT-T25-E03-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T25-E03-01 — Diagrama funcional de acondicionamiento de residuos de oxidación
- INF-T25-E03-02 — Inventario y ubicación de activos
- INF-T25-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T25-E04 — Relaves y agua

Tecnología: Albion. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Acondicionamiento de residuos de oxidación. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T25-E04-01 | Espesador | FT-T25-E04-01 | Solicitar al OEM |
| T25-E04-02 | filtro | FT-T25-E04-02 | Solicitar al OEM |
| T25-E04-03 | bombas | FT-T25-E04-03 | Solicitar al OEM |
| T25-E04-04 | tanque de agua recuperada | FT-T25-E04-04 | Solicitar al OEM |
| T25-E04-05 | instalación de relaves | FT-T25-E04-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T25-E04-01 — Diagrama funcional de relaves y agua
- INF-T25-E04-02 — Inventario y ubicación de activos
- INF-T25-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T25-E05 — Servicios transversales

Tecnología: Albion. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T25-E05-01 | Subestación | FT-T25-E05-01 | Solicitar al OEM |
| T25-E05-02 | MCC | FT-T25-E05-02 | Solicitar al OEM |
| T25-E05-03 | PLC/SCADA | FT-T25-E05-03 | Solicitar al OEM |
| T25-E05-04 | laboratorio | FT-T25-E05-04 | Solicitar al OEM |
| T25-E05-05 | taller | FT-T25-E05-05 | Solicitar al OEM |
| T25-E05-06 | sistemas de emergencia | FT-T25-E05-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T25-E05-01 — Diagrama funcional de servicios transversales
- INF-T25-E05-02 — Inventario y ubicación de activos
- INF-T25-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 26 — Tostación (T26)

**Etapas:** 4 · **Registros de activos:** 19.

**Secuencia documental:** T26-E01: Tostación industrial → T26-E02: Acondicionamiento de residuos de oxidación → T26-E03: Relaves y agua → T26-E04: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T26-E01 — Tostación industrial

Tecnología: Tostación. Estado: propuesta conceptual.

##### Función y criterio de selección
Mineralogía, emisiones de azufre y arsénico, estabilidad de residuos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Acondicionamiento de residuos de oxidación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T26-E01-01 | Reactor térmico | FT-T26-E01-01 | Solicitar al OEM |
| T26-E01-02 | recuperación de calor | FT-T26-E01-02 | Solicitar al OEM |
| T26-E01-03 | tratamiento de gases | FT-T26-E01-03 | Solicitar al OEM |
| T26-E01-04 | monitoreo | FT-T26-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T26-E01-01 — Diagrama funcional de tostación industrial
- INF-T26-E01-02 — Inventario y ubicación de activos
- INF-T26-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [REF](https://www.metso.com/insights/blog/mining-and-metals/complete-process-and-equipment-solutions-for-refractory-gold-treatment/)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T26-E02 — Acondicionamiento de residuos de oxidación

Tecnología: Tostación. Estado: propuesta conceptual.

##### Función y criterio de selección
Estabilidad química y aceptación del circuito receptor. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Tostación industrial. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T26-E02-01 | Reactores | FT-T26-E02-01 | Solicitar al OEM |
| T26-E02-02 | separación sólido-líquido | FT-T26-E02-02 | Solicitar al OEM |
| T26-E02-03 | contención | FT-T26-E02-03 | Solicitar al OEM |
| T26-E02-04 | monitoreo | FT-T26-E02-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T26-E02-01 — Diagrama funcional de acondicionamiento de residuos de oxidación
- INF-T26-E02-02 — Inventario y ubicación de activos
- INF-T26-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T26-E03 — Relaves y agua

Tecnología: Tostación. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Acondicionamiento de residuos de oxidación. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T26-E03-01 | Espesador | FT-T26-E03-01 | Solicitar al OEM |
| T26-E03-02 | filtro | FT-T26-E03-02 | Solicitar al OEM |
| T26-E03-03 | bombas | FT-T26-E03-03 | Solicitar al OEM |
| T26-E03-04 | tanque de agua recuperada | FT-T26-E03-04 | Solicitar al OEM |
| T26-E03-05 | instalación de relaves | FT-T26-E03-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T26-E03-01 — Diagrama funcional de relaves y agua
- INF-T26-E03-02 — Inventario y ubicación de activos
- INF-T26-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T26-E04 — Servicios transversales

Tecnología: Tostación. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T26-E04-01 | Subestación | FT-T26-E04-01 | Solicitar al OEM |
| T26-E04-02 | MCC | FT-T26-E04-02 | Solicitar al OEM |
| T26-E04-03 | PLC/SCADA | FT-T26-E04-03 | Solicitar al OEM |
| T26-E04-04 | laboratorio | FT-T26-E04-04 | Solicitar al OEM |
| T26-E04-05 | taller | FT-T26-E04-05 | Solicitar al OEM |
| T26-E04-06 | sistemas de emergencia | FT-T26-E04-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T26-E04-01 — Diagrama funcional de servicios transversales
- INF-T26-E04-02 — Inventario y ubicación de activos
- INF-T26-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 27 — PRE + CIL sin espesador de cabeza (T27)

**Etapas:** 7 · **Registros de activos:** 33.

**Secuencia documental:** T27-E01: Recepción y alimentación → T27-E02: Trituración y cribado → T27-E03: Molienda y clasificación → T27-E04: Prelixiviación conceptual → T27-E05: Lixiviación y adsorción simultáneas → T27-E06: Relaves y agua → T27-E07: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T27-E01 — Recepción y alimentación

Tecnología: PRE + CIL sin espesador de cabeza. Estado: propuesta conceptual.

##### Función y criterio de selección
Variabilidad de alimentación, humedad y tamaño máximo. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Trituración y cribado. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T27-E01-01 | Patio ROM | FT-T27-E01-01 | Solicitar al OEM |
| T27-E01-02 | tolva | FT-T27-E01-02 | Solicitar al OEM |
| T27-E01-03 | alimentador | FT-T27-E01-03 | Solicitar al OEM |
| T27-E01-04 | báscula | FT-T27-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T27-E01-01 — Diagrama funcional de recepción y alimentación
- INF-T27-E01-02 — Inventario y ubicación de activos
- INF-T27-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T27-E02 — Trituración y cribado

Tecnología: PRE + CIL sin espesador de cabeza. Estado: propuesta conceptual.

##### Función y criterio de selección
Distribución granulométrica, abrasividad y disponibilidad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Recepción y alimentación. Salida principal conceptual: Molienda y clasificación. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T27-E02-01 | Trituradora primaria | FT-T27-E02-01 | Solicitar al OEM |
| T27-E02-02 | trituradora secundaria | FT-T27-E02-02 | Solicitar al OEM |
| T27-E02-03 | criba | FT-T27-E02-03 | Solicitar al OEM |
| T27-E02-04 | transportador | FT-T27-E02-04 | Solicitar al OEM |
| T27-E02-05 | detector de metales | FT-T27-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T27-E02-01 — Diagrama funcional de trituración y cribado
- INF-T27-E02-02 — Inventario y ubicación de activos
- INF-T27-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T27-E03 — Molienda y clasificación

Tecnología: PRE + CIL sin espesador de cabeza. Estado: propuesta conceptual.

##### Función y criterio de selección
Liberación, índice Bond, carga circulante y energía específica. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Trituración y cribado. Salida principal conceptual: Prelixiviación conceptual. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T27-E03-01 | Molino | FT-T27-E03-01 | Solicitar al OEM |
| T27-E03-02 | hidrociclones | FT-T27-E03-02 | Solicitar al OEM |
| T27-E03-03 | bomba de pulpa | FT-T27-E03-03 | Solicitar al OEM |
| T27-E03-04 | sumidero | FT-T27-E03-04 | Solicitar al OEM |
| T27-E03-05 | instrumentación de densidad | FT-T27-E03-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T27-E03-01 — Diagrama funcional de molienda y clasificación
- INF-T27-E03-02 — Inventario y ubicación de activos
- INF-T27-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T27-E04 — Prelixiviación conceptual

Tecnología: PRE + CIL sin espesador de cabeza. Estado: propuesta conceptual.

##### Función y criterio de selección
Definir función mediante ensayos; ausencia de espesador no es regla general. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Molienda y clasificación. Salida principal conceptual: Lixiviación y adsorción simultáneas. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T27-E04-01 | Reactores de acondicionamiento | FT-T27-E04-01 | Solicitar al OEM |
| T27-E04-02 | instrumentación | FT-T27-E04-02 | Solicitar al OEM |
| T27-E04-03 | contención | FT-T27-E04-03 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T27-E04-01 — Diagrama funcional de prelixiviación conceptual
- INF-T27-E04-02 — Inventario y ubicación de activos
- INF-T27-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T27-E05 — Lixiviación y adsorción simultáneas

Tecnología: PRE + CIL sin espesador de cabeza. Estado: propuesta conceptual.

##### Función y criterio de selección
Cinética integrada, preg-robbing y balance de carbón. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Prelixiviación conceptual. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T27-E05-01 | Reactores CIL | FT-T27-E05-01 | Solicitar al OEM |
| T27-E05-02 | agitadores | FT-T27-E05-02 | Solicitar al OEM |
| T27-E05-03 | cribas interetapa | FT-T27-E05-03 | Solicitar al OEM |
| T27-E05-04 | bombas | FT-T27-E05-04 | Solicitar al OEM |
| T27-E05-05 | instrumentación | FT-T27-E05-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T27-E05-01 — Diagrama funcional de lixiviación y adsorción simultáneas
- INF-T27-E05-02 — Inventario y ubicación de activos
- INF-T27-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [MET](https://www.metso.com/commodities/gold/)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [ICMI](https://cyanidecode.org/about-the-cyanide-code/the-cyanide-code/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T27-E06 — Relaves y agua

Tecnología: PRE + CIL sin espesador de cabeza. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de agua, caracterización geoquímica, GISTM y permisos. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Lixiviación y adsorción simultáneas. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T27-E06-01 | Espesador | FT-T27-E06-01 | Solicitar al OEM |
| T27-E06-02 | filtro | FT-T27-E06-02 | Solicitar al OEM |
| T27-E06-03 | bombas | FT-T27-E06-03 | Solicitar al OEM |
| T27-E06-04 | tanque de agua recuperada | FT-T27-E06-04 | Solicitar al OEM |
| T27-E06-05 | instalación de relaves | FT-T27-E06-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T27-E06-01 — Diagrama funcional de relaves y agua
- INF-T27-E06-02 — Inventario y ubicación de activos
- INF-T27-E06-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T27-E07 — Servicios transversales

Tecnología: PRE + CIL sin espesador de cabeza. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Relaves y agua. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T27-E07-01 | Subestación | FT-T27-E07-01 | Solicitar al OEM |
| T27-E07-02 | MCC | FT-T27-E07-02 | Solicitar al OEM |
| T27-E07-03 | PLC/SCADA | FT-T27-E07-03 | Solicitar al OEM |
| T27-E07-04 | laboratorio | FT-T27-E07-04 | Solicitar al OEM |
| T27-E07-05 | taller | FT-T27-E07-05 | Solicitar al OEM |
| T27-E07-06 | sistemas de emergencia | FT-T27-E07-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T27-E07-01 — Diagrama funcional de servicios transversales
- INF-T27-E07-02 — Inventario y ubicación de activos
- INF-T27-E07-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

### Capítulo 28 — Recuperación final AARL (T28)

**Etapas:** 5 · **Registros de activos:** 24.

**Secuencia documental:** T28-E01: Elución AARL → T28-E02: Electroobtención → T28-E03: Regeneración de carbón → T28-E04: Fundición y despacho → T28-E05: Servicios transversales. Los servicios, retornos y residuos son interfaces transversales, no necesariamente operaciones en serie.

#### T28-E01 — Elución AARL

Tecnología: Recuperación final AARL. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de carbón y oro; especificación OEM. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: alimentación externa caracterizada. Salida principal conceptual: Electroobtención. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T28-E01-01 | Módulo de elución AARL | FT-T28-E01-01 | Solicitar al OEM |
| T28-E01-02 | columnas | FT-T28-E01-02 | Solicitar al OEM |
| T28-E01-03 | intercambiador | FT-T28-E01-03 | Solicitar al OEM |
| T28-E01-04 | instrumentación | FT-T28-E01-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T28-E01-01 — Diagrama funcional de elución aarl
- INF-T28-E01-02 — Inventario y ubicación de activos
- INF-T28-E01-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ADR](https://www.metso.com/portfolio/elution-and-goldroom-plant/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T28-E02 — Electroobtención

Tecnología: Recuperación final AARL. Estado: propuesta conceptual.

##### Función y criterio de selección
Eficiencia eléctrica, inventario de metal y seguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Elución AARL. Salida principal conceptual: Regeneración de carbón. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T28-E02-01 | Celdas | FT-T28-E02-01 | Solicitar al OEM |
| T28-E02-02 | rectificador | FT-T28-E02-02 | Solicitar al OEM |
| T28-E02-03 | tanque | FT-T28-E02-03 | Solicitar al OEM |
| T28-E02-04 | ventilación | FT-T28-E02-04 | Solicitar al OEM |
| T28-E02-05 | filtros | FT-T28-E02-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T28-E02-01 — Diagrama funcional de electroobtención
- INF-T28-E02-02 — Inventario y ubicación de activos
- INF-T28-E02-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ADR](https://www.metso.com/portfolio/elution-and-goldroom-plant/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T28-E03 — Regeneración de carbón

Tecnología: Recuperación final AARL. Estado: propuesta conceptual.

##### Función y criterio de selección
Actividad residual, atrición y emisiones. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Electroobtención. Salida principal conceptual: Fundición y despacho. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T28-E03-01 | Horno de regeneración | FT-T28-E03-01 | Solicitar al OEM |
| T28-E03-02 | enfriador | FT-T28-E03-02 | Solicitar al OEM |
| T28-E03-03 | criba | FT-T28-E03-03 | Solicitar al OEM |
| T28-E03-04 | transportador | FT-T28-E03-04 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T28-E03-01 — Diagrama funcional de regeneración de carbón
- INF-T28-E03-02 — Inventario y ubicación de activos
- INF-T28-E03-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ADR](https://www.metso.com/portfolio/elution-and-goldroom-plant/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T28-E04 — Fundición y despacho

Tecnología: Recuperación final AARL. Estado: propuesta conceptual.

##### Función y criterio de selección
Balance de metal, composición doré y custodia. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Regeneración de carbón. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T28-E04-01 | Horno | FT-T28-E04-01 | Solicitar al OEM |
| T28-E04-02 | extracción localizada | FT-T28-E04-02 | Solicitar al OEM |
| T28-E04-03 | moldes | FT-T28-E04-03 | Solicitar al OEM |
| T28-E04-04 | báscula | FT-T28-E04-04 | Solicitar al OEM |
| T28-E04-05 | bóveda | FT-T28-E04-05 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T28-E04-01 — Diagrama funcional de fundición y despacho
- INF-T28-E04-02 — Inventario y ubicación de activos
- INF-T28-E04-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ADR](https://www.metso.com/portfolio/elution-and-goldroom-plant/)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

#### T28-E05 — Servicios transversales

Tecnología: Recuperación final AARL. Estado: propuesta conceptual.

##### Función y criterio de selección
Disponibilidad, calibración, mantenimiento, seguridad y ciberseguridad. La etapa debe demostrar su contribución al balance global mediante muestreo representativo y pruebas adecuadas.

##### Interfaces
Entrada: Fundición y despacho. Salida principal conceptual: producto o corriente a circuito receptor según PFD. Relaves, retornos y servicios son ramales, no necesariamente pasos en serie.

##### Activos y fichas técnicas requeridas
| TAG propuesto | Activo | Ficha requerida | Estado |
|---|---|---|---|
| T28-E05-01 | Subestación | FT-T28-E05-01 | Solicitar al OEM |
| T28-E05-02 | MCC | FT-T28-E05-02 | Solicitar al OEM |
| T28-E05-03 | PLC/SCADA | FT-T28-E05-03 | Solicitar al OEM |
| T28-E05-04 | laboratorio | FT-T28-E05-04 | Solicitar al OEM |
| T28-E05-05 | taller | FT-T28-E05-05 | Solicitar al OEM |
| T28-E05-06 | sistemas de emergencia | FT-T28-E05-06 | Solicitar al OEM |

##### Especificación y validación
Para cada ficha: fabricante, modelo, servicio, capacidad y rango, dimensiones, materiales, potencia, interfaces, protecciones, mantenimiento, repuestos, garantía, plano GA, manual IOM, FAT/SAT y revisión. No asignar valores sin datos de mineral y oferta técnica.

##### Control, mantenimiento y verificación
Registrar entradas y salidas, disponibilidad, consumo específico aplicable, calidad de producto y desviaciones. Definir instrumentos mediante P&ID y matriz causa-efecto; verificar calibración, inspecciones, aislamiento de energía y competencia del operador. Para operaciones químicas, térmicas o presurizadas exigir ingeniería especializada, procedimientos autorizados y evaluación HAZOP.

##### Listado de infografías (solo títulos)
- INF-T28-E05-01 — Diagrama funcional de servicios transversales
- INF-T28-E05-02 — Inventario y ubicación de activos
- INF-T28-E05-03 — Interfaces y controles críticos

##### Fuentes y material técnico
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)

Manuales IOM específicos y fichas certificadas: pendientes de selección de modelo y solicitud formal.

## 4. Validación, gobernanza y referencias

## Correspondencia con las siete soluciones adjuntas
1. Flotación: T08. 2. Gravedad: T02–T06/T21. 3. Cianuración convencional: T09/T10 más recuperación final. 4. Pilas: T11. 5. Merrill–Crowe: T14, alimentado por una ruta de extracción. 6. Patio: T22 solo para lixiviación moderna; lámina histórica corresponde a gravimetría alternativa T02/T03/T21. 7. CIL: T10/T17. Los circuitos de carbón cargado conectan con T18 o T28; pretratamientos T23–T26 requieren extracción posterior. T19 y T20 son preparación, no extracción autónoma.

## Marco normativo y gestión
ICMI: programa voluntario de gestión de cianuro; GISTM: gobernanza de instalaciones de relaves; IFC EHS: buena práctica internacional. ISO 9001, 14001, 45001, 55001 e ISO/IEC 17025: calidad, ambiente, SST, activos y competencia de laboratorio. Consultar ediciones y adopción local; ASME BPVC para recipientes a presión, IEC 61511 para seguridad funcional cuando aplique, IEC 62443 para ciberseguridad industrial: referencias candidatas, no verificación cláusula por cláusula. País y permisos pendientes.

## Diseño documental
Por tecnología: BFD, PFD con corrientes numeradas, balance, P&ID, GA, layouts, hojas de datos, listas de líneas e instrumentos, unifilar, filosofía de control, HAZOP, plan ambiental y mantenimiento. No se han generado planos constructivos.

## Evaluación económica y experimental
Comparar recuperación de Au y Ag, rendimiento másico, costo por tonelada y por onza, energía, agua fresca, residuos, disponibilidad, incertidumbre y valor neto de concentrados. Estimar VAN/TIR solo después de disponer de precios, costos, vida de mina y fiscalidad. Ejecutar sensibilidad y validación independiente.

## Referencias web consultadas
- [JIN](https://www.jinpengmining.com/gold.html)
- [XIN](https://www.xinhaimining.com/dynamic/gold)
- [MET](https://www.metso.com/commodities/gold/)
- [FLS](https://fls.com/en/equipment/precious-metal-recovery/gravity-concentration)
- [FAL](https://www.seprosystems.com/sepro-products/concentrators/)
- [MUL](https://www.multotec.com/en/mineral-processing-plants)
- [CON](https://consep.com.au/gold-and-mineral-processing/)
- [GEK](https://www.gekkos.com/processes/)
- [BIO](https://www.metso.com/portfolio/biox-process/)
- [ALB](https://www.glencoretechnology.com/en/technologies/albion-process)
- [REF](https://www.metso.com/insights/blog/mining-and-metals/complete-process-and-equipment-solutions-for-refractory-gold-treatment/)
- [ADR](https://www.metso.com/portfolio/elution-and-goldroom-plant/)
- [SOR](https://www.tomra.com/mining/media-center/customer-stories/vertex-minerals-gold-laser-sorting)
- [ACA](https://www.tandfonline.com/doi/full/10.1080/08827508.2024.2395824)
- [NAS](https://www.nationalacademies.org/read/26643/chapter/5)
- [ICMI](https://cyanidecode.org/about-the-cyanide-code/the-cyanide-code/)
- [GISTM](https://globaltailingsreview.org/global-industry-standard/)
- [IFC](https://www.ifc.org/en/insights-reports/general-environmental-health-and-safety-guidelines/ehs-guidelines-oil-gas-mining)
- [ISO](https://www.iso.org/management-system-standards-list.html)
- [VID](https://labs.seprosystems.com/resources/)
- [VKN](https://www.youtube.com/watch?v=4_2Pldf934U)
- [CUR](https://training.gekkos.com/courses/courses-intensive-leaching-of-gold-ilr/)

## Bibliografía académica para adquisición
Marsden y House, The Chemistry of Gold Extraction, 2.ª ed.; Adams (ed.), Gold Ore Processing, 2.ª ed.; Wills y Finch, Wills’ Mineral Processing Technology, 8.ª ed. Referencias de lectura, no copias incluidas.

## Limitaciones y pendientes
Las diez imágenes son material aportado, no documentos OEM autenticados. No se ha consultado la biblioteca técnica histórica citada dentro de ellas. Los catálogos y cursos enlazados no equivalen a manuales IOM obtenidos. Los capítulos son ebooks técnicos preliminares en Markdown, no monografías exhaustivas ni tesis terminada. No se reproducen procedimientos operativos peligrosos ni parámetros de diseño químico sin validación.

### Control documental R01

- Fuente primaria: tesis maestra R00, inventario CSV y 165 archivos de etapa del ZIP existente, derivados de las diez láminas aportadas.
- Jerarquía: tecnología Txx → etapa Txx-Eyy → activo Txx-Eyy-zz → ficha FT-Txx-Eyy-zz.
- Las fichas, manuales y ensayos pendientes deben vincularse al TAG correspondiente. Registrar fabricante, modelo, revisión, fecha y evidencia de aprobación.
- Las referencias se conservan del repositorio R00; no se ha realizado nueva verificación web en esta revisión.
- Mantener R00 como antecedente. R01 consolida el contenido; no implica validación de ingeniería.
