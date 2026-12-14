---
codigo: BAL-LAB-FL-MASTER-001-R00
revision: R00
fecha: 2026-12-14
tecnologia: FL/T08
capacidad_referencial_t_d_secas: 500
estado: ingeniería conceptual; no apto para construcción
registros_bal: 40
registros_lab: 25
---
# Listado maestro de balances metalúrgicos, muestreo y laboratorio por etapas

## 1. Gobernanza y alcance

Fuente oficial: [Tecnología Flotación](https://chatgpt.com/library/d/6b1af98d41308191b4b5d4a87972fd37). Repositorio: [Lago de datos](https://chatgpt.com/library/d/6b205176d07c819184f66e5eada81aa6). Se preservan los códigos y títulos de origen. Los enlaces BAL–LAB y criterios de medición siguientes son propuestas de ingeniería, no resultados experimentales ni procedimientos aprobados. Los registros LAB incluyen corrientes, campañas, controles QA/QC y verificaciones; no equivalen necesariamente a 25 puntos físicos de muestreo.

## 2. Inventario consolidado

| Etapa | Denominación | BAL | LAB | Total |
|---|---|---:|---:|---:|
| FL-E01 | Recepción y alimentación | 5 | 2 | 7 |
| FL-E02 | Trituración y cribado | 5 | 2 | 7 |
| FL-E03 | Molienda y clasificación | 5 | 3 | 8 |
| FL-E04 | Acondicionamiento de pulpa | 5 | 2 | 7 |
| FL-E05 | Flotación rougher–scavenger–cleaner | 5 | 6 | 11 |
| FL-E06 | Espesamiento, filtrado y despacho de concentrado | 5 | 3 | 8 |
| FL-E07 | Relaves y agua | 5 | 4 | 9 |
| FL-E08 | Servicios transversales | 5 | 3 | 8 |
| **Total** | | **40** | **25** | **65** |
## 3. Listados por etapa y matriz de trazabilidad

Las asociaciones son preliminares; un registro LAB no sustituye la medición de flujo, masa, inventario o energía necesaria para cerrar un balance.

### FL-E01 — Recepción y alimentación
**Frontera original:** ROM y mineral dosificado.
**Activos de referencia:** FL-E01-01 (Patio ROM); FL-E01-02 (tolva); FL-E01-03 (alimentador); FL-E01-04 (báscula).
**Gemelo de etapa:** GDD-FL-E01.

#### Balances

| Código original | Denominación original | LAB relacionado (propuesto) | Evidencia adicional requerida |
|---|---|---|---|
| BAL-FL-E01-01 | Masa seca y húmeda | LAB-FL-E01-01, LAB-FL-E01-02 | Báscula, humedad y variación de acopio |
| BAL-FL-E01-02 | Inventario y flujo de Au/Ag | LAB-FL-E01-01, LAB-FL-E01-02 | Leyes representativas y masa seca |
| BAL-FL-E01-03 | Agua y recirculaciones | LAB-FL-E01-01 | Medición de agua y humedad |
| BAL-FL-E01-04 | Inventario de acopio y variación de humedad | LAB-FL-E01-01 | Levantamiento de acopio, densidad aparente |
| BAL-FL-E01-05 | Homogeneidad de alimentación | LAB-FL-E01-01, LAB-FL-E01-02 | Variabilidad entre incrementos y lotes |

#### Muestreo y laboratorio

| Código original | Matriz / requerimiento original | Estado |
|---|---|---|
| LAB-FL-E01-01 | ROM por lote: Au/Ag, humedad y granulometría | Método, frecuencia, masa de incremento y ubicación por validar |
| LAB-FL-E01-02 | Mineral dosificado: Au/Ag y masa de referencia | Método, frecuencia, masa de incremento y ubicación por validar |

**Métodos candidatos de etapa:** Ensayo al fuego con acabado validado para Au/Ag; humedad gravimétrica; tamizado.

**Control:** registrar lote, hora, matriz, custodia, incertidumbre y estado QA/QC; sincronizar con las mediciones de proceso. Frecuencias y límites no fijados sin campaña de representatividad.

### FL-E02 — Trituración y cribado
**Frontera original:** Mineral dosificado → triturado y retorno de sobretamaño.
**Activos de referencia:** FL-E02-01 (Trituradora primaria); FL-E02-02 (trituradora secundaria); FL-E02-03 (criba); FL-E02-04 (transportador); FL-E02-05 (detector de metales).
**Gemelo de etapa:** GDD-FL-E02.

#### Balances

| Código original | Denominación original | LAB relacionado (propuesto) | Evidencia adicional requerida |
|---|---|---|---|
| BAL-FL-E02-01 | Masa seca y húmeda | LAB-FL-E02-01, LAB-FL-E02-02 | Pesaje de alimentación/producto/retorno |
| BAL-FL-E02-02 | Inventario y flujo de Au/Ag | LAB-FL-E02-01 | Masa y leyes por corriente |
| BAL-FL-E02-03 | Agua y recirculaciones | LAB-FL-E02-01 | Agua añadida y humedad |
| BAL-FL-E02-04 | Carga circulante de trituración | LAB-FL-E02-02 | Pesaje de retorno y alimentación fresca |
| BAL-FL-E02-05 | Distribución granulométrica y rendimiento | LAB-FL-E02-01, LAB-FL-E02-02 | Tamizado y masa por fracción |

#### Muestreo y laboratorio

| Código original | Matriz / requerimiento original | Estado |
|---|---|---|
| LAB-FL-E02-01 | Alimentación y producto: granulometría, Au/Ag | Método, frecuencia, masa de incremento y ubicación por validar |
| LAB-FL-E02-02 | Retorno de criba: granulometría y masa | Método, frecuencia, masa de incremento y ubicación por validar |

**Métodos candidatos de etapa:** Tamizado representativo; ensayo al fuego con acabado validado; pesaje calibrado.

**Control:** registrar lote, hora, matriz, custodia, incertidumbre y estado QA/QC; sincronizar con las mediciones de proceso. Frecuencias y límites no fijados sin campaña de representatividad.

### FL-E03 — Molienda y clasificación
**Frontera original:** Triturado y agua → rebose de clasificación; retorno interno de gruesos.
**Activos de referencia:** FL-E03-01 (Molino); FL-E03-02 (hidrociclones); FL-E03-03 (bomba de pulpa); FL-E03-04 (sumidero); FL-E03-05 (instrumentación de densidad).
**Gemelo de etapa:** GDD-FL-E03.

#### Balances

| Código original | Denominación original | LAB relacionado (propuesto) | Evidencia adicional requerida |
|---|---|---|---|
| BAL-FL-E03-01 | Masa seca y húmeda | LAB-FL-E03-01, LAB-FL-E03-02 | Caudal, densidad y fracción de sólidos |
| BAL-FL-E03-02 | Inventario y flujo de Au/Ag | LAB-FL-E03-01, LAB-FL-E03-02 | Leyes y caudales sincronizados |
| BAL-FL-E03-03 | Agua y recirculaciones | LAB-FL-E03-02 | Caudal de agua y pulpas |
| BAL-FL-E03-04 | Carga circulante y partición granulométrica | LAB-FL-E03-01, LAB-FL-E03-02 | Masa seca por corriente y granulometría |
| BAL-FL-E03-05 | Energía específica y liberación | LAB-FL-E03-01, LAB-FL-E03-02, LAB-FL-E03-03 | Medidor de energía y mineralogía de liberación |

#### Muestreo y laboratorio

| Código original | Matriz / requerimiento original | Estado |
|---|---|---|
| LAB-FL-E03-01 | Alimentación de molino: granulometría y Au/Ag | Método, frecuencia, masa de incremento y ubicación por validar |
| LAB-FL-E03-02 | Rebose y descarga de ciclón: granulometría, sólidos y Au/Ag | Método, frecuencia, masa de incremento y ubicación por validar |
| LAB-FL-E03-03 | Muestra mineralógica por fracciones | Método, frecuencia, masa de incremento y ubicación por validar |

**Métodos candidatos de etapa:** Granulometría por técnica validada; sólidos gravimétricos; mineralogía cuantitativa según objetivo.

**Control:** registrar lote, hora, matriz, custodia, incertidumbre y estado QA/QC; sincronizar con las mediciones de proceso. Frecuencias y límites no fijados sin campaña de representatividad.

### FL-E04 — Acondicionamiento de pulpa
**Frontera original:** Pulpa clasificada, agua e insumos → pulpa acondicionada.
**Activos de referencia:** FL-E04-01 (Tanque agitado); FL-E04-02 (bombas dosificadoras); FL-E04-03 (instrumentos); FL-E04-04 (contención).
**Gemelo de etapa:** GDD-FL-E04.

#### Balances

| Código original | Denominación original | LAB relacionado (propuesto) | Evidencia adicional requerida |
|---|---|---|---|
| BAL-FL-E04-01 | Masa seca y húmeda | LAB-FL-E04-01 | Caudal y densidad de entrada/salida |
| BAL-FL-E04-02 | Inventario y flujo de Au/Ag | LAB-FL-E04-01 | Leyes y masa seca |
| BAL-FL-E04-03 | Agua y recirculaciones | LAB-FL-E04-01, LAB-FL-E04-02 | Medición de agua añadida |
| BAL-FL-E04-04 | Inventario y consumo de insumos | LAB-FL-E04-01 | Inventario, dosificación y concentración de reactivos |
| BAL-FL-E04-05 | Balance de agua de acondicionamiento | LAB-FL-E04-01, LAB-FL-E04-02 | Caudales de agua y humedad |

#### Muestreo y laboratorio

| Código original | Matriz / requerimiento original | Estado |
|---|---|---|
| LAB-FL-E04-01 | Pulpa entrada/salida: sólidos, pH, Au/Ag | Método, frecuencia, masa de incremento y ubicación por validar |
| LAB-FL-E04-02 | Agua de proceso: química y especies relevantes | Método, frecuencia, masa de incremento y ubicación por validar |

**Métodos candidatos de etapa:** pH in situ con calibración; sólidos; química de agua según especies relevantes; Au/Ag validado.

**Control:** registrar lote, hora, matriz, custodia, incertidumbre y estado QA/QC; sincronizar con las mediciones de proceso. Frecuencias y límites no fijados sin campaña de representatividad.

### FL-E05 — Flotación rougher–scavenger–cleaner
**Frontera original:** Pulpa acondicionada y aire → concentrado final y colas; retornos internos.
**Activos de referencia:** FL-E05-01 (Celdas rougher); FL-E05-02 (celdas scavenger); FL-E05-03 (celdas cleaner); FL-E05-04 (soplador); FL-E05-05 (bombas).
**Gemelo de etapa:** GDD-FL-E05.

#### Balances

| Código original | Denominación original | LAB relacionado (propuesto) | Evidencia adicional requerida |
|---|---|---|---|
| BAL-FL-E05-01 | Masa seca y húmeda | LAB-FL-E05-01, LAB-FL-E05-02, LAB-FL-E05-03, LAB-FL-E05-04, LAB-FL-E05-05 | Caudales y sólidos de todas las corrientes |
| BAL-FL-E05-02 | Inventario y flujo de Au/Ag | LAB-FL-E05-01, LAB-FL-E05-02, LAB-FL-E05-03, LAB-FL-E05-04, LAB-FL-E05-05 | Leyes y masas secas por corriente |
| BAL-FL-E05-03 | Agua y recirculaciones | LAB-FL-E05-01, LAB-FL-E05-05 | Caudales de agua y sólidos |
| BAL-FL-E05-04 | Recuperación y rendimiento rougher/scavenger/cleaner | LAB-FL-E05-01, LAB-FL-E05-02, LAB-FL-E05-03, LAB-FL-E05-04, LAB-FL-E05-06 | Ensayos cinéticos y balance por banco |
| BAL-FL-E05-05 | Carga de retornos y recuperación global reconciliada | LAB-FL-E05-01, LAB-FL-E05-02, LAB-FL-E05-03, LAB-FL-E05-04, LAB-FL-E05-05, LAB-FL-E05-06 | Medir retornos e inventarios, sincronizar muestras |

#### Muestreo y laboratorio

| Código original | Matriz / requerimiento original | Estado |
|---|---|---|
| LAB-FL-E05-01 | Alimentación rougher: sólidos, Au/Ag, mineralogía | Método, frecuencia, masa de incremento y ubicación por validar |
| LAB-FL-E05-02 | Concentrado y cola rougher: masa, Au/Ag | Método, frecuencia, masa de incremento y ubicación por validar |
| LAB-FL-E05-03 | Concentrado y cola scavenger: masa, Au/Ag | Método, frecuencia, masa de incremento y ubicación por validar |
| LAB-FL-E05-04 | Concentrado y cola cleaner: masa, Au/Ag | Método, frecuencia, masa de incremento y ubicación por validar |
| LAB-FL-E05-05 | Concentrado final y relave final: ley y humedad/sólidos | Método, frecuencia, masa de incremento y ubicación por validar |
| LAB-FL-E05-06 | Ensayos cinéticos y de ciclo cerrado: curva ley-recuperación | Método, frecuencia, masa de incremento y ubicación por validar |

**Métodos candidatos de etapa:** Ensayo al fuego con acabado apropiado; sólidos; mineralogía; ensayos batch y ciclo cerrado.

**Control:** registrar lote, hora, matriz, custodia, incertidumbre y estado QA/QC; sincronizar con las mediciones de proceso. Frecuencias y límites no fijados sin campaña de representatividad.

### FL-E06 — Espesamiento, filtrado y despacho de concentrado
**Frontera original:** Concentrado húmedo → torta, filtrado y despacho.
**Activos de referencia:** FL-E06-01 (Espesador); FL-E06-02 (filtro prensa); FL-E06-03 (tanque); FL-E06-04 (báscula); FL-E06-05 (almacén).
**Gemelo de etapa:** GDD-FL-E06.

#### Balances

| Código original | Denominación original | LAB relacionado (propuesto) | Evidencia adicional requerida |
|---|---|---|---|
| BAL-FL-E06-01 | Masa seca y húmeda | LAB-FL-E06-01, LAB-FL-E06-02, LAB-FL-E06-03 | Pesaje, sólidos y humedad |
| BAL-FL-E06-02 | Inventario y flujo de Au/Ag | LAB-FL-E06-01, LAB-FL-E06-02, LAB-FL-E06-03 | Leyes y masas de torta/rebose/filtrado |
| BAL-FL-E06-03 | Agua y recirculaciones | LAB-FL-E06-01, LAB-FL-E06-02, LAB-FL-E06-03 | Caudal de rebose y filtrado |
| BAL-FL-E06-04 | Pérdidas metálicas en rebose y filtrado | LAB-FL-E06-03 | Caudal y ley de pérdidas; distinguir disuelto y particulado |
| BAL-FL-E06-05 | Masa seca comercial y conciliación de despacho | LAB-FL-E06-02 | Pesaje comercial, humedad e inventario |

#### Muestreo y laboratorio

| Código original | Matriz / requerimiento original | Estado |
|---|---|---|
| LAB-FL-E06-01 | Concentrado antes de espesamiento: Au/Ag y sólidos | Método, frecuencia, masa de incremento y ubicación por validar |
| LAB-FL-E06-02 | Torta por lote: humedad, Au/Ag e impurezas | Método, frecuencia, masa de incremento y ubicación por validar |
| LAB-FL-E06-03 | Rebose y filtrado: sólidos y Au/Ag | Método, frecuencia, masa de incremento y ubicación por validar |

**Métodos candidatos de etapa:** Humedad gravimétrica validada; Au/Ag; impurezas por técnica apropiada; sólidos de filtrado.

**Control:** registrar lote, hora, matriz, custodia, incertidumbre y estado QA/QC; sincronizar con las mediciones de proceso. Frecuencias y límites no fijados sin campaña de representatividad.

### FL-E07 — Relaves y agua
**Frontera original:** Colas y retornos compatibles → relave acondicionado y agua recuperada.
**Activos de referencia:** FL-E07-01 (Espesador); FL-E07-02 (filtro); FL-E07-03 (bombas); FL-E07-04 (tanque de agua recuperada); FL-E07-05 (instalación de relaves).
**Gemelo de etapa:** GDD-FL-E07.

#### Balances

| Código original | Denominación original | LAB relacionado (propuesto) | Evidencia adicional requerida |
|---|---|---|---|
| BAL-FL-E07-01 | Masa seca y húmeda | LAB-FL-E07-01, LAB-FL-E07-02 | Caudal, sólidos y masa de relave |
| BAL-FL-E07-02 | Inventario y flujo de Au/Ag | LAB-FL-E07-01 | Ley de relave y metal en agua si aplica |
| BAL-FL-E07-03 | Agua y recirculaciones | LAB-FL-E07-01, LAB-FL-E07-02 | Agua fresca, retornos, descarga y evaporación |
| BAL-FL-E07-04 | Balance de agua y recuperación de agua | LAB-FL-E07-02, LAB-FL-E07-04 | Caudalímetros y calidad de agua |
| BAL-FL-E07-05 | Inventario de relaves y pérdidas de Au/Ag | LAB-FL-E07-01, LAB-FL-E07-03 | Inventario, masa seca y ley representativa |

#### Muestreo y laboratorio

| Código original | Matriz / requerimiento original | Estado |
|---|---|---|
| LAB-FL-E07-01 | Relave final: Au/Ag, sólidos, mineralogía | Método, frecuencia, masa de incremento y ubicación por validar |
| LAB-FL-E07-02 | Agua recuperada: calidad y sólidos | Método, frecuencia, masa de incremento y ubicación por validar |
| LAB-FL-E07-03 | Relave para caracterización geoquímica y geotécnica | Método, frecuencia, masa de incremento y ubicación por validar |
| LAB-FL-E07-04 | Descargas autorizadas: parámetros según permiso | Método, frecuencia, masa de incremento y ubicación por validar |

**Métodos candidatos de etapa:** Au/Ag; sólidos; química de agua; caracterización geoquímica/geotécnica por laboratorio competente.

**Control:** registrar lote, hora, matriz, custodia, incertidumbre y estado QA/QC; sincronizar con las mediciones de proceso. Frecuencias y límites no fijados sin campaña de representatividad.

### FL-E08 — Servicios transversales
**Frontera original:** Energía, agua, insumos y datos → servicios a las demás etapas.
**Activos de referencia:** FL-E08-01 (Subestación); FL-E08-02 (MCC); FL-E08-03 (PLC/SCADA); FL-E08-04 (laboratorio); FL-E08-05 (taller); FL-E08-06 (sistemas de emergencia).
**Gemelo de etapa:** GDD-FL-E08.

#### Balances

| Código original | Denominación original | LAB relacionado (propuesto) | Evidencia adicional requerida |
|---|---|---|---|
| BAL-FL-E08-01 | Masa seca y húmeda | LAB-FL-E08-03 | Inventario de consumibles si aplica; no balance de mena |
| BAL-FL-E08-02 | Inventario y flujo de Au/Ag | Sin asociación directa; confirmar aplicabilidad | No aplica al flujo normal de servicios; confirmar residuos con metal |
| BAL-FL-E08-03 | Agua y recirculaciones | LAB-FL-E08-01, LAB-FL-E08-03 | Medición de agua por usuario |
| BAL-FL-E08-04 | Consumo de servicios y distribución | LAB-FL-E08-01, LAB-FL-E08-03 | Medidores eléctricos y de agua; consumo por centro |
| BAL-FL-E08-05 | Disponibilidad y conciliación de inventarios auxiliares | LAB-FL-E08-02, LAB-FL-E08-03 | Inventario y registros de disponibilidad |

#### Muestreo y laboratorio

| Código original | Matriz / requerimiento original | Estado |
|---|---|---|
| LAB-FL-E08-01 | Agua de servicio: calidad según uso | Método, frecuencia, masa de incremento y ubicación por validar |
| LAB-FL-E08-02 | QA/QC: blancos, duplicados y materiales certificados | Método, frecuencia, masa de incremento y ubicación por validar |
| LAB-FL-E08-03 | Verificación de básculas, caudalímetros y laboratorio | Método, frecuencia, masa de incremento y ubicación por validar |

**Métodos candidatos de etapa:** Verificación metrológica; blancos, duplicados y materiales de referencia certificados; análisis de agua según uso.

**Control:** registrar lote, hora, matriz, custodia, incertidumbre y estado QA/QC; sincronizar con las mediciones de proceso. Frecuencias y límites no fijados sin campaña de representatividad.

## 4. Modelo de balance y reconciliación

Para cada frontera y período común: entradas − salidas − variación de inventario = residual. Usar sólidos secos (t/d), agua (m³/d o t/d con densidad explícita), leyes Au/Ag (g/t seca) y metal contenido (g/d). Para masa húmeda M y fracción másica de humedad h: masa seca = M(1−h). Para pulpa: masa seca = volumen × densidad de pulpa × fracción másica de sólidos. Medir densidad y sólidos; no asumirlos.

En estado estacionario y dos productos: F=C+T; Ff=Cc+Tt. Recuperación Au (%) = 100 Cc/(Ff); rendimiento másico (%) = 100 C/F. Aplicar separadamente a Ag. Los retornos internos se contabilizan por etapa, pero no como salidas netas de planta. Incluir metal disuelto cuando corresponda, con unidades compatibles. E08 es soporte, no una etapa de recuperación metalúrgica. No duplicar resultados globales al sumar etapas.

### Ejemplo académico heredado de FL_BAL_R00

| Corriente | t/d secas | Au g/t | Au g/d |
|---|---:|---:|---:|
| Alimentación | 500 | 5 | 2500 |
| Concentrado | 25 | 90 | 2250 |
| Relave | 475 | 0,526315789 | 250 |

Cierre de masa y Au: cero por construcción (salvo redondeo). Recuperación 90%; rendimiento másico 5%. Hipotético, no producción de doré ni garantía.

### Reconciliación ilustrativa de la lámina heredada (escenario independiente)

El ebook documenta 500 t/d a 2 g/t, concentrado 12,5 t/d a 80 g/t y relave 487,5 t/d a 0,03 g/t. Entradas: 1000 g/d; salidas: 1014,625 g/d; residual entrada−salida = −14,625 g/d. Manteniendo alimentación, masas y ley de relave, la ley de concentrado ajustada es (1000−14,625)/12,5 = 78,83 g/t; recuperación 98,5375%. Este ajuste aritmético no es una reconciliación estadística ni un rendimiento demostrado. No mezclar con el ejemplo de 5 g/t.

### Reconciliación estadística propuesta

Minimizar la suma ponderada de cuadrados de ajustes respecto de las mediciones, sujeta a conservación de masa, agua y metal, restricciones físicas e inventarios. Estimar incertidumbres y covarianzas de medición; identificar errores gruesos; conservar valores brutos y ajustados, residuos, versión del modelo y aprobación. No ajustar arbitrariamente una ley para ocultar discrepancias. Definir tolerancias con evidencia metrológica.

## 5. Plan maestro de muestreo y QA/QC

| Elemento | Requisito de diseño |
|---|---|
| Representatividad | Estudio de heterogeneidad, segregación y variabilidad temporal; seleccionar incrementos y compósitos según objetivo |
| Localización | Verificar acceso seguro y representatividad; asignar coordenadas y código de punto físico después de inspección |
| Frecuencia y masa | Determinar mediante campaña y error objetivo; no hay valores aprobados |
| Custodia | Identificador único, sello, fechas, operador, transferencias y recepción |
| Preparación | Registrar secado, trituración, división, pulverización, limpieza y pérdidas |
| QA/QC | Blancos, duplicados de campo/preparación/análisis y materiales de referencia certificados adecuados a matriz y ley |
| Aceptación | Límites y reglas de aceptación por método validados; bloqueo de liberación si control falla |
| Metrología | Calibración/verificación de básculas, caudalímetros, densímetros y equipos analíticos |
| Resultados | Método, unidad, base seca/húmeda, LOD/LOQ, incertidumbre, flags y revisión |
| Seguridad | Muestreo sin contacto con equipos en movimiento; acceso, aislamiento y procedimientos aprobados |

La fuente propone laboratorio competente ISO/IEC 17025; no se afirma acreditación ni alcance aprobado. El método de Au/Ag debe elegirse según mineralogía, matriz, rango y validación. El muestreo de descargas se sujeta al permiso aplicable, aún no verificado.

## 6. Integración digital y modelo de datos

```mermaid
flowchart LR
 A[Activo TAG] --> S[Punto de muestreo validado]
 S --> M[Muestra y cadena de custodia]
 M --> L[LIMS: resultado bruto y QA/QC]
 T[Medición de masa y caudal] --> B[Balance por etapa]
 L --> B
 B --> R[Reconciliación y aprobación]
 R --> G[Gemelo documental GDD]
 G --> D[Lago de datos / OroTech]
```

| Entidad | Campos mínimos propuestos |
|---|---|
| Corriente | ID, etapa, origen/destino, período, unidades, versión PFD |
| Muestra | ID único, LAB de referencia, corriente, lote, fecha, tipo, custodia |
| Resultado | ID muestra, analito, método, valor, unidad, base, LOD/LOQ, incertidumbre, QA/QC |
| Medición | ID instrumento, TAG, período, valor, unidad, calibración, calidad |
| Balance | Código BAL, período, frontera, corrientes, inventarios, residual, versión |
| Reconciliación | ID balance, mediciones originales, ajustes, incertidumbre, modelo, aprobación |

Los identificadores de muestras y corrientes son entidades nuevas a implementar; no se asignan puntos físicos inexistentes. Mantener permisos, historial de cambios y vínculo al gemelo de etapa. Integraciones LIMS/SCADA son conceptuales; no hay conexión operacional.

## 7. Indicadores y criterios de aceptación propuestos

| Indicador | Cálculo / control |
|---|---|
| Residual de masa y metal | Entrada − salida − acumulación; tolerancia basada en incertidumbre |
| Recuperación Au y Ag | Metal en concentrado / metal alimentado × 100 |
| Rendimiento másico | Masa seca concentrado / masa seca alimentación × 100 |
| Carga circulante | Masa seca retorno / masa seca alimentación fresca × 100; definir frontera |
| Agua recuperada | Agua recuperada / agua elegible para recuperación × 100; definir denominador |
| Energía específica | kWh medidos / t seca procesada |
| Cumplimiento QA/QC | Controles aceptados / controles evaluados × 100 |
| Completitud | Registros válidos recibidos / registros programados × 100 |

Sin metas operacionales aprobadas. Revisión de ingeniería, metalurgia, laboratorio y operación antes de emitir para uso.

## 8. Validación y trazabilidad de fuentes

Se verificaron 40 códigos BAL y 25 LAB únicos, las ocho etapas y 39 TAG del inventario. Las asociaciones y métodos adicionales son propuestas. No se dispone de resultados certificados ni se han verificado permisos o estándares vigentes en esta revisión.

| Fuente | SHA-256 |
|---|---|
| EBOOK-FL-MASTER-001-R00.md | `585411ec92e8aac9390edf5da312c73d0eda3ae2823c57a59b9359f77390f26e` |
| FL_ACT_R00.md | `ead9769ececeeb161619b03b47ab2c34052635ef81da57e1707f01c76165bd3c` |
| FL_BAL_R00.md | `441f4a41ed8ba34a7831eafcb679313e2e7a3dd2cdf52aa806136ad296b555d3` |
| FL_LAB_R00.md | `c06acf2129300080aace733b6c2f7da041dd03b5dd9c56331f6c6d331cb85ee8` |
| VAL-FL-R00.md | `3a1624d3d21f0d08a5ccfe7ebd72b4307d96dd40fb867e1f2e84674a41daea8e` |

## Anexo A — Registro BAL original íntegro

# Listado maestro de balances metalúrgicos | FL | R00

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


## Anexo B — Registro LAB original íntegro

# Listado maestro de muestreo y laboratorio | FL | R00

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


## Anexo C — Inventario de activos original íntegro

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

