---
title: Listados maestros de tecnologías para desarrollar el ecosistema OroTech — Flotación
codigo: TEC-ECO-FL-MASTER-001-R00
revision: R00
fecha: 2026-12-14
tecnologia: FL
origen: T08
capacidad_referencial_t_d_secas: 500
estado: propuesta_conceptual_no_desplegada
idioma: es
---

# Listados maestros de tecnologías del ecosistema OroTech — Flotación aurífera

## 1. Gobernanza y alcance

[Carpeta oficial Tecnología Flotación](https://chatgpt.com/library/d/6b1af98d41308191b4b5d4a87972fd37) · [Lago de datos](https://chatgpt.com/library/d/6b205176d07c819184f66e5eada81aa6).

La arquitectura se limita a FL/T08 y sus servicios compartidos. La capacidad de 500 t/d es referencial, no una especificación aprobada. Producto: concentrado Au/Ag, no doré. Las fuentes originales prevalecen. Este documento es un catálogo de capacidades y requisitos de desarrollo, no inventario de software instalado ni especificación de construcción. Los códigos TEC y fases P son propuestos; los TAG y códigos EP se conservan. Las referencias externas heredadas no se han verificado de nuevo.

## 2. Índice y dimensiones

- §3 Tecnologías industriales y TAG
- §4 Arquitectura IT/OT y modelo de información
- §5 Tecnologías digitales y requisitos de aceptación
- §6 Épicas, casos de uso, historias y tareas
- §7 Matriz por etapa
- §8 Plan de desarrollo y decisiones tecnológicas
- §9 Gobernanza, indicadores y validación
- §10 Fuentes y anexos

| Dimensión | Cantidad | Naturaleza |
|---|---:|---|
| Tecnología metalúrgica | 1 | FL/T08 |
| Familias de proceso | 8 | Original |
| TAG de activos | 39 | Original; no unidades instaladas |
| Gemelos documentales | 48 | Modelo documental derivado |
| Registros técnicos | 333 | 39 ACT + 79 INF + 150 PL + 40 BAL + 25 LAB |
| Familias digitales | 8 | Clasificación propuesta |
| Capacidades digitales | 50 | Catálogo propuesto, no aplicaciones independientes |
| Épicas | 12 | Infografía maestra Marketplace |
| Casos de uso / historias / tareas | 36 / 36 / 108 | Estructura de la lámina; desarrollo propuesto §6 |

## 3. Listado maestro industrial

| Etapa | Denominación | TAG |
|---|---|---:|
| FL-E01 | Recepción y alimentación | 4 |
| FL-E02 | Trituración y cribado | 5 |
| FL-E03 | Molienda y clasificación | 5 |
| FL-E04 | Acondicionamiento de pulpa | 4 |
| FL-E05 | Flotación rougher–scavenger–cleaner | 5 |
| FL-E06 | Espesamiento, filtrado y despacho de concentrado | 5 |
| FL-E07 | Relaves y agua | 5 |
| FL-E08 | Servicios transversales | 6 |

### Inventario completo por tecnología y etapa

| Tecnología | TAG | Activo | Origen | Ficha requerida | Gemelo documental |
|---|---|---|---|---|---|
| FL | FL-E01-01 | Patio ROM | T08-E01-01 | FT-FL-E01-01 | GDD-FL-E01-01 |
| FL | FL-E01-02 | tolva | T08-E01-02 | FT-FL-E01-02 | GDD-FL-E01-02 |
| FL | FL-E01-03 | alimentador | T08-E01-03 | FT-FL-E01-03 | GDD-FL-E01-03 |
| FL | FL-E01-04 | báscula | T08-E01-04 | FT-FL-E01-04 | GDD-FL-E01-04 |
| FL | FL-E02-01 | Trituradora primaria | T08-E02-01 | FT-FL-E02-01 | GDD-FL-E02-01 |
| FL | FL-E02-02 | trituradora secundaria | T08-E02-02 | FT-FL-E02-02 | GDD-FL-E02-02 |
| FL | FL-E02-03 | criba | T08-E02-03 | FT-FL-E02-03 | GDD-FL-E02-03 |
| FL | FL-E02-04 | transportador | T08-E02-04 | FT-FL-E02-04 | GDD-FL-E02-04 |
| FL | FL-E02-05 | detector de metales | T08-E02-05 | FT-FL-E02-05 | GDD-FL-E02-05 |
| FL | FL-E03-01 | Molino | T08-E03-01 | FT-FL-E03-01 | GDD-FL-E03-01 |
| FL | FL-E03-02 | hidrociclones | T08-E03-02 | FT-FL-E03-02 | GDD-FL-E03-02 |
| FL | FL-E03-03 | bomba de pulpa | T08-E03-03 | FT-FL-E03-03 | GDD-FL-E03-03 |
| FL | FL-E03-04 | sumidero | T08-E03-04 | FT-FL-E03-04 | GDD-FL-E03-04 |
| FL | FL-E03-05 | instrumentación de densidad | T08-E03-05 | FT-FL-E03-05 | GDD-FL-E03-05 |
| FL | FL-E04-01 | Tanque agitado | T08-E04-01 | FT-FL-E04-01 | GDD-FL-E04-01 |
| FL | FL-E04-02 | bombas dosificadoras | T08-E04-02 | FT-FL-E04-02 | GDD-FL-E04-02 |
| FL | FL-E04-03 | instrumentos | T08-E04-03 | FT-FL-E04-03 | GDD-FL-E04-03 |
| FL | FL-E04-04 | contención | T08-E04-04 | FT-FL-E04-04 | GDD-FL-E04-04 |
| FL | FL-E05-01 | Celdas rougher | T08-E05-01 | FT-FL-E05-01 | GDD-FL-E05-01 |
| FL | FL-E05-02 | celdas scavenger | T08-E05-02 | FT-FL-E05-02 | GDD-FL-E05-02 |
| FL | FL-E05-03 | celdas cleaner | T08-E05-03 | FT-FL-E05-03 | GDD-FL-E05-03 |
| FL | FL-E05-04 | soplador | T08-E05-04 | FT-FL-E05-04 | GDD-FL-E05-04 |
| FL | FL-E05-05 | bombas | T08-E05-05 | FT-FL-E05-05 | GDD-FL-E05-05 |
| FL | FL-E06-01 | Espesador | T08-E06-01 | FT-FL-E06-01 | GDD-FL-E06-01 |
| FL | FL-E06-02 | filtro prensa | T08-E06-02 | FT-FL-E06-02 | GDD-FL-E06-02 |
| FL | FL-E06-03 | tanque | T08-E06-03 | FT-FL-E06-03 | GDD-FL-E06-03 |
| FL | FL-E06-04 | báscula | T08-E06-04 | FT-FL-E06-04 | GDD-FL-E06-04 |
| FL | FL-E06-05 | almacén | T08-E06-05 | FT-FL-E06-05 | GDD-FL-E06-05 |
| FL | FL-E07-01 | Espesador | T08-E07-01 | FT-FL-E07-01 | GDD-FL-E07-01 |
| FL | FL-E07-02 | filtro | T08-E07-02 | FT-FL-E07-02 | GDD-FL-E07-02 |
| FL | FL-E07-03 | bombas | T08-E07-03 | FT-FL-E07-03 | GDD-FL-E07-03 |
| FL | FL-E07-04 | tanque de agua recuperada | T08-E07-04 | FT-FL-E07-04 | GDD-FL-E07-04 |
| FL | FL-E07-05 | instalación de relaves | T08-E07-05 | FT-FL-E07-05 | GDD-FL-E07-05 |
| FL | FL-E08-01 | Subestación | T08-E08-01 | FT-FL-E08-01 | GDD-FL-E08-01 |
| FL | FL-E08-02 | MCC | T08-E08-02 | FT-FL-E08-02 | GDD-FL-E08-02 |
| FL | FL-E08-03 | PLC/SCADA | T08-E08-03 | FT-FL-E08-03 | GDD-FL-E08-03 |
| FL | FL-E08-04 | laboratorio | T08-E08-04 | FT-FL-E08-04 | GDD-FL-E08-04 |
| FL | FL-E08-05 | taller | T08-E08-05 | FT-FL-E08-05 | GDD-FL-E08-05 |
| FL | FL-E08-06 | sistemas de emergencia | T08-E08-06 | FT-FL-E08-06 | GDD-FL-E08-06 |

## 4. Arquitectura IT/OT y modelo de información

La lámina maestra plantea entorno público Marketplace y entorno privado de planta. Referencias funcionales de la lámina: Mercado Libre, Yelp y Odoo Inventory + GS1, no decisiones de compra ni obligación de copiar interfaces. Arquitectura base propuesta en la lámina: web/móvil, REST/OpenAPI, autorización RBAC/ABAC/MFA, monolito modular, PostgreSQL, objetos privados, índice de búsqueda, outbox, integración ERP/EAM/LIMS, historiador OT de solo lectura, CI/CD, cifrado y auditoría.

```mermaid
flowchart TD
  PUB[Marketplace público] --> API[API y autorización]
  PRI[Gestión privada de planta] --> API
  API --> MOD[Servicios de dominio modulares]
  MOD --> DB[Base transaccional]
  MOD --> DOC[Objetos y documentos privados]
  MOD --> BUS[Eventos outbox]
  BUS --> ERP[ERP / EAM / LIMS]
  MOD --> GDD[Gemelos documentales]
  OT[PLC / SCADA / historiador OT] --> GW[Pasarela segregada de solo lectura]
  GW --> DATA[Datos industriales]
  DATA --> GDD
```

No existe ruta de comandos desde el Marketplace a PLC, SCADA o SIS. Los sistemas de protección y control se diseñan, validan y operan en su dominio industrial independiente. Cualquier modificación de OT requiere ingeniería y gestión de cambios aprobadas.

| Entidad | Identidad | Regla |
|---|---|---|
| Tecnología | FL / T08 | Identificador estable |
| Etapa | FL-E## | Pertenece a tecnología |
| Posición de activo | FL-E##-## | No equivale a unidad física |
| Unidad instalada | EQ-UUID propuesto | Serie, ubicación y evidencia verificadas |
| Producto | PROD-ID propuesto | Familia/modelo comercial, no TAG |
| SKU | SKU-ID propuesto | Unidad logística y reglas de inventario |
| Lote | LOT-ID propuesto | Recepción, inspección y trazabilidad |
| Ficha | FT-FL-E##-## | Requisito; revisión y aprobación independientes |
| Documento | INF/PL/BAL/LAB | Código original + revisión |
| Gemelo | GDD-FL, GDD-FL-E##, GDD-FL-E##-## | Referencia a entidades, no duplicación de documentos |
| Transacción | RFQ, oferta, OC, recepción, movimiento | Clave estable, estado e historial |

Cadena trazable: etapa → TAG → ficha → producto/oferta → OC → recepción → SKU/lote → instalación EQ (si procede) → evidencia de operación, BAL/LAB y mantenimiento. Un producto puede satisfacer varios TAG y un TAG puede asociarse a varias unidades; nunca inferir cardinalidad física a partir del inventario.

## 5. Listado maestro de tecnologías digitales

Cada fila es una capacidad propuesta con criterio mínimo de aceptación. No implica licencia, proveedor o sistema instalado. Las fases P0–P3 se definen en §8.

### TEC-GOB — Gobernanza e identidad

Épicas: EP01/EP12. Fase: P0.

| Código | Capacidad | Función | Objeto de información | Aceptación mínima |
|---|---|---|---|---|
| TEC-FL-GOB-01 | Gestión documental DMS | Versiones, revisiones y aprobaciones | Documento y revisión | Publicación bloqueada sin aprobación |
| TEC-FL-GOB-02 | MDM y taxonomía | Registro de tecnología, etapa, TAG, producto, SKU y EQ | Identidad maestra | Rechazar códigos duplicados |
| TEC-FL-GOB-03 | IAM y MFA | Identidad, roles RBAC, atributos ABAC y MFA | Usuario y organización | Prueba negativa de acceso entre organizaciones |
| TEC-FL-GOB-04 | Auditoría y trazabilidad | Eventos de cambios y accesos | Evento inmutable | Reconstruir quién cambió qué y cuándo |

### TEC-MKT — Marketplace B2B

Épicas: EP02/EP03/EP04. Fase: P1.

| Código | Capacidad | Función | Objeto de información | Aceptación mínima |
|---|---|---|---|---|
| TEC-FL-MKT-01 | Catálogo tecnológico | Navegación FL-E01 a FL-E08 y búsqueda | TAG, producto | Filtrar las 39 posiciones sin duplicarlas |
| TEC-FL-MKT-02 | Portal proveedores | Alta, evaluación, homologación y fichas | Proveedor | Impedir publicar oferta no autorizada |
| TEC-FL-MKT-03 | Portal comprador | RFQ, comparación técnica y comercial | RFQ, oferta | Comparar ofertas con misma especificación |
| TEC-FL-MKT-04 | Gestión de compras | Aprobación, orden de compra y seguimiento | OC | Vincular OC a oferta y TAG |
| TEC-FL-MKT-05 | Experiencia pública | Web adaptable, búsqueda y documentos públicos | Catálogo público | No exponer datos privados |
| TEC-FL-MKT-06 | Portal ingeniero | Revisión de equivalencias y desviaciones | Dictamen técnico | Registrar aprobación independiente de compras |

### TEC-ING — Ingeniería y activos

Épicas: EP05. Fase: P1.

| Código | Capacidad | Función | Objeto de información | Aceptación mínima |
|---|---|---|---|---|
| TEC-FL-ING-01 | Registro EAM | Jerarquía de activos y unidades instaladas | EQ-UUID, TAG | Distinguir posición funcional de unidad física |
| TEC-FL-ING-02 | CMMS | Planes, órdenes de trabajo y repuestos | Orden de trabajo | Vincular mantenimiento a unidad verificada |
| TEC-FL-ING-03 | CAD y gestión de planos | Referencias a dibujos y revisiones | PL | Mostrar última revisión aprobada |
| TEC-FL-ING-04 | Gestión de fichas OEM | Especificaciones, manuales y desviaciones | FT | Separar requisito y dato certificado |
| TEC-FL-ING-05 | Gemelo documental | Expedientes GDD y relaciones | GDD | Navegar 48 entidades y sus evidencias |
| TEC-FL-ING-06 | Gestión de infografías | Catálogo visual y publicación | INF | Distinguir título requerido de imagen realizada |

### TEC-MET — Metalurgia y laboratorio

Épicas: EP06/EP07. Fase: P2.

| Código | Capacidad | Función | Objeto de información | Aceptación mínima |
|---|---|---|---|---|
| TEC-FL-MET-01 | Balance metalúrgico | Masa, leyes y reconciliación | BAL | Alertar cierre inconsistente sin modificar datos crudos |
| TEC-FL-MET-02 | LIMS | Registro de muestras y cadena de custodia | LAB, muestra | Trazar muestra a resultado y método |
| TEC-FL-MET-03 | QA/QC | Blancos, duplicados y materiales de referencia | Control de calidad | Bloquear resultado que incumple regla aprobada |
| TEC-FL-MET-04 | Geometalurgia | Dominios y campañas experimentales | Dominio, ensayo | Conservar metadatos de mineral y condiciones |
| TEC-FL-MET-05 | Modelación cinética | Modelos y calibración de flotación | Modelo, versión | Validar contra datos independientes antes de uso |
| TEC-FL-MET-06 | Contabilidad de metal | Lotes y reconciliación de concentrado | Lote, ley | Conciliar masa seca y metal con incertidumbre |

### TEC-WMS — Inventario y logística

Épicas: EP08/EP09/EP10. Fase: P2.

| Código | Capacidad | Función | Objeto de información | Aceptación mínima |
|---|---|---|---|---|
| TEC-FL-WMS-01 | Recepción WMS | OC, recepción e inspección | Recepción | Conciliar cantidades recibidas con OC |
| TEC-FL-WMS-02 | Cuarentena y liberación | Control de calidad de entrada | Lote, estado | Impedir salida de lote bloqueado |
| TEC-FL-WMS-03 | Ubicaciones y existencias | SKU, lote, serie y ubicación | Saldo | Evitar existencias negativas no autorizadas |
| TEC-FL-WMS-04 | Reservas y picking | Reserva y preparación de pedidos | Reserva | No reservar más que saldo disponible |
| TEC-FL-WMS-05 | Despacho y consumo | Entrega, consumo y devolución | Movimiento | Trazar salida a orden o activo |
| TEC-FL-WMS-06 | Conteo cíclico | Inventario físico y ajustes | Conteo | Aprobar diferencias antes de contabilizar |
| TEC-FL-WMS-07 | Reposición | Punto de pedido y criticidad | SKU | Generar propuesta, no compra automática |
| TEC-FL-WMS-08 | Identificación QR/código de barras | Etiquetado y lectura | Identificador | Resolver SKU, lote o EQ sin ambigüedad |

### TEC-DAT — Datos e interoperabilidad

Épicas: EP11/EP12. Fase: P0–P2.

| Código | Capacidad | Función | Objeto de información | Aceptación mínima |
|---|---|---|---|---|
| TEC-FL-DAT-01 | Base relacional | Transacciones y restricciones de integridad | Entidad | Validar claves únicas y referenciales |
| TEC-FL-DAT-02 | Almacenamiento de objetos | Archivos, hashes y permisos | Objeto | Comprobar integridad SHA-256 |
| TEC-FL-DAT-03 | Índice de búsqueda | Metadatos y búsqueda con permisos | Índice | Excluir documentos sin acceso |
| TEC-FL-DAT-04 | API REST/OpenAPI | Contratos de intercambio versionados | API | Pruebas de contrato y autorización |
| TEC-FL-DAT-05 | Outbox y mensajería | Eventos transaccionales y reintentos | Evento | Idempotencia ante entrega repetida |
| TEC-FL-DAT-06 | Integración ERP | Compras, finanzas y conciliación | OC, asiento | Conciliar identificadores y totales |
| TEC-FL-DAT-07 | Integración EAM/LIMS | Intercambio de activos, muestras y resultados | EQ, muestra | Preservar sistema fuente y estado |
| TEC-FL-DAT-08 | BI y analítica | Indicadores, linaje y calidad | KPI | Reproducir cálculo desde fuente |

### TEC-OT — Automatización industrial

Épicas: EP11. Fase: P3.

| Código | Capacidad | Función | Objeto de información | Aceptación mínima |
|---|---|---|---|---|
| TEC-FL-OT-01 | PLC y SCADA | Supervisión y control local | Variable OT | Pruebas de aceptación fuera de producción |
| TEC-FL-OT-02 | Historiador OT | Series temporales y calidad | Señal, timestamp | Exportación de solo lectura hacia IT |
| TEC-FL-OT-03 | Pasarela industrial | Segmentación y normalización de telemetría | Señal mapeada | No permitir comandos desde Marketplace |
| TEC-FL-OT-04 | Instrumentación y metrología | Calibración y unidades | Instrumento | Trazar certificados y vigencia |
| TEC-FL-OT-05 | Simulación de proceso | Modelos contrastados y escenarios | Modelo | Validación experimental independiente |

### TEC-SEG — Seguridad, infraestructura y calidad

Épicas: EP12. Fase: P0–P3.

| Código | Capacidad | Función | Objeto de información | Aceptación mínima |
|---|---|---|---|---|
| TEC-FL-SEG-01 | Segmentación IT/OT | Zonas y conductos, DMZ cuando aplique | Flujo autorizado | Verificar aislamiento y accesos mínimos |
| TEC-FL-SEG-02 | Cifrado y secretos | TLS, cifrado en reposo y rotación | Credencial | No almacenar secretos en código |
| TEC-FL-SEG-03 | Copias y recuperación | Respaldo, restauración y continuidad | Backup | Ensayo de restauración con objetivos aprobados |
| TEC-FL-SEG-04 | CI/CD y entornos | Pruebas y despliegue controlado | Versión | Reversión probada en entorno no productivo |
| TEC-FL-SEG-05 | Observabilidad | Logs, métricas y alertas | Incidente | Detectar fallos y conservar evidencia |
| TEC-FL-SEG-06 | HSE y ambiente | Riesgos, incidentes, agua y relaves | Registro HSE | Validación por responsables competentes |
| TEC-FL-SEG-07 | Pruebas y aceptación | UAT, FAT/SAT cuando proceda y seguridad | Caso de prueba | Evidencia y aceptación firmada |

## 6. Backlog maestro de desarrollo

La lámina INF-ECO-FL-MASTER-001_R00 establece EP01–EP12 y las cifras 36 casos, 36 historias, 108 tareas. El desglose siguiente es una propuesta nueva, no una transcripción de historias preexistentes. Cada caso tiene una historia y tres tareas; todas pendientes.

### EP01 — Gobernanza

| Caso | Historia | Tareas de desarrollo |
|---|---|---|
| CU-EP01-01: Registrar fuente y revisión | HU-EP01-01: Como custodio documental, quiero registrar fuente y revisión para mantener el proceso trazable y autorizado. | TA-EP01-01-01: definir modelo, reglas y contrato API; TA-EP01-01-02: implementar interfaz y permisos; TA-EP01-01-03: probar aceptación, errores y auditoría. |
| CU-EP01-02: Revisar documento técnico | HU-EP01-02: Como custodio documental, quiero revisar documento técnico para mantener el proceso trazable y autorizado. | TA-EP01-02-01: definir modelo, reglas y contrato API; TA-EP01-02-02: implementar interfaz y permisos; TA-EP01-02-03: probar aceptación, errores y auditoría. |
| CU-EP01-03: Publicar versión aprobada | HU-EP01-03: Como custodio documental, quiero publicar versión aprobada para mantener el proceso trazable y autorizado. | TA-EP01-03-01: definir modelo, reglas y contrato API; TA-EP01-03-02: implementar interfaz y permisos; TA-EP01-03-03: probar aceptación, errores y auditoría. |

### EP02 — Catálogo

| Caso | Historia | Tareas de desarrollo |
|---|---|---|
| CU-EP02-01: Consultar catálogo por etapa | HU-EP02-01: Como ingeniero, quiero consultar catálogo por etapa para mantener el proceso trazable y autorizado. | TA-EP02-01-01: definir modelo, reglas y contrato API; TA-EP02-01-02: implementar interfaz y permisos; TA-EP02-01-03: probar aceptación, errores y auditoría. |
| CU-EP02-02: Buscar por TAG y modelo | HU-EP02-02: Como ingeniero, quiero buscar por TAG y modelo para mantener el proceso trazable y autorizado. | TA-EP02-02-01: definir modelo, reglas y contrato API; TA-EP02-02-02: implementar interfaz y permisos; TA-EP02-02-03: probar aceptación, errores y auditoría. |
| CU-EP02-03: Comparar fichas técnicas | HU-EP02-03: Como ingeniero, quiero comparar fichas técnicas para mantener el proceso trazable y autorizado. | TA-EP02-03-01: definir modelo, reglas y contrato API; TA-EP02-03-02: implementar interfaz y permisos; TA-EP02-03-03: probar aceptación, errores y auditoría. |

### EP03 — Proveedores

| Caso | Historia | Tareas de desarrollo |
|---|---|---|
| CU-EP03-01: Registrar proveedor | HU-EP03-01: Como responsable de homologación, quiero registrar proveedor para mantener el proceso trazable y autorizado. | TA-EP03-01-01: definir modelo, reglas y contrato API; TA-EP03-01-02: implementar interfaz y permisos; TA-EP03-01-03: probar aceptación, errores y auditoría. |
| CU-EP03-02: Evaluar documentación OEM | HU-EP03-02: Como responsable de homologación, quiero evaluar documentación OEM para mantener el proceso trazable y autorizado. | TA-EP03-02-01: definir modelo, reglas y contrato API; TA-EP03-02-02: implementar interfaz y permisos; TA-EP03-02-03: probar aceptación, errores y auditoría. |
| CU-EP03-03: Autorizar publicación de oferta | HU-EP03-03: Como responsable de homologación, quiero autorizar publicación de oferta para mantener el proceso trazable y autorizado. | TA-EP03-03-01: definir modelo, reglas y contrato API; TA-EP03-03-02: implementar interfaz y permisos; TA-EP03-03-03: probar aceptación, errores y auditoría. |

### EP04 — Compras

| Caso | Historia | Tareas de desarrollo |
|---|---|---|
| CU-EP04-01: Crear RFQ por TAG | HU-EP04-01: Como comprador, quiero crear RFQ por TAG para mantener el proceso trazable y autorizado. | TA-EP04-01-01: definir modelo, reglas y contrato API; TA-EP04-01-02: implementar interfaz y permisos; TA-EP04-01-03: probar aceptación, errores y auditoría. |
| CU-EP04-02: Comparar ofertas | HU-EP04-02: Como comprador, quiero comparar ofertas para mantener el proceso trazable y autorizado. | TA-EP04-02-01: definir modelo, reglas y contrato API; TA-EP04-02-02: implementar interfaz y permisos; TA-EP04-02-03: probar aceptación, errores y auditoría. |
| CU-EP04-03: Emitir y seguir OC | HU-EP04-03: Como comprador, quiero emitir y seguir OC para mantener el proceso trazable y autorizado. | TA-EP04-03-01: definir modelo, reglas y contrato API; TA-EP04-03-02: implementar interfaz y permisos; TA-EP04-03-03: probar aceptación, errores y auditoría. |

### EP05 — Ingeniería

| Caso | Historia | Tareas de desarrollo |
|---|---|---|
| CU-EP05-01: Consultar gemelo documental | HU-EP05-01: Como ingeniero de planta, quiero consultar gemelo documental para mantener el proceso trazable y autorizado. | TA-EP05-01-01: definir modelo, reglas y contrato API; TA-EP05-01-02: implementar interfaz y permisos; TA-EP05-01-03: probar aceptación, errores y auditoría. |
| CU-EP05-02: Vincular plano y ficha | HU-EP05-02: Como ingeniero de planta, quiero vincular plano y ficha para mantener el proceso trazable y autorizado. | TA-EP05-02-01: definir modelo, reglas y contrato API; TA-EP05-02-02: implementar interfaz y permisos; TA-EP05-02-03: probar aceptación, errores y auditoría. |
| CU-EP05-03: Registrar desviación técnica | HU-EP05-03: Como ingeniero de planta, quiero registrar desviación técnica para mantener el proceso trazable y autorizado. | TA-EP05-03-01: definir modelo, reglas y contrato API; TA-EP05-03-02: implementar interfaz y permisos; TA-EP05-03-03: probar aceptación, errores y auditoría. |

### EP06 — Metalurgia

| Caso | Historia | Tareas de desarrollo |
|---|---|---|
| CU-EP06-01: Registrar corriente y ley | HU-EP06-01: Como metalurgista, quiero registrar corriente y ley para mantener el proceso trazable y autorizado. | TA-EP06-01-01: definir modelo, reglas y contrato API; TA-EP06-01-02: implementar interfaz y permisos; TA-EP06-01-03: probar aceptación, errores y auditoría. |
| CU-EP06-02: Reconciliar balance | HU-EP06-02: Como metalurgista, quiero reconciliar balance para mantener el proceso trazable y autorizado. | TA-EP06-02-01: definir modelo, reglas y contrato API; TA-EP06-02-02: implementar interfaz y permisos; TA-EP06-02-03: probar aceptación, errores y auditoría. |
| CU-EP06-03: Comparar desempeño por dominio | HU-EP06-03: Como metalurgista, quiero comparar desempeño por dominio para mantener el proceso trazable y autorizado. | TA-EP06-03-01: definir modelo, reglas y contrato API; TA-EP06-03-02: implementar interfaz y permisos; TA-EP06-03-03: probar aceptación, errores y auditoría. |

### EP07 — Laboratorio

| Caso | Historia | Tareas de desarrollo |
|---|---|---|
| CU-EP07-01: Registrar muestra | HU-EP07-01: Como laboratorista, quiero registrar muestra para mantener el proceso trazable y autorizado. | TA-EP07-01-01: definir modelo, reglas y contrato API; TA-EP07-01-02: implementar interfaz y permisos; TA-EP07-01-03: probar aceptación, errores y auditoría. |
| CU-EP07-02: Validar control QA/QC | HU-EP07-02: Como laboratorista, quiero validar control QA/QC para mantener el proceso trazable y autorizado. | TA-EP07-02-01: definir modelo, reglas y contrato API; TA-EP07-02-02: implementar interfaz y permisos; TA-EP07-02-03: probar aceptación, errores y auditoría. |
| CU-EP07-03: Liberar resultado autorizado | HU-EP07-03: Como laboratorista, quiero liberar resultado autorizado para mantener el proceso trazable y autorizado. | TA-EP07-03-01: definir modelo, reglas y contrato API; TA-EP07-03-02: implementar interfaz y permisos; TA-EP07-03-03: probar aceptación, errores y auditoría. |

### EP08 — WMS entrada

| Caso | Historia | Tareas de desarrollo |
|---|---|---|
| CU-EP08-01: Recibir contra OC | HU-EP08-01: Como almacenista, quiero recibir contra OC para mantener el proceso trazable y autorizado. | TA-EP08-01-01: definir modelo, reglas y contrato API; TA-EP08-01-02: implementar interfaz y permisos; TA-EP08-01-03: probar aceptación, errores y auditoría. |
| CU-EP08-02: Inspeccionar lote | HU-EP08-02: Como almacenista, quiero inspeccionar lote para mantener el proceso trazable y autorizado. | TA-EP08-02-01: definir modelo, reglas y contrato API; TA-EP08-02-02: implementar interfaz y permisos; TA-EP08-02-03: probar aceptación, errores y auditoría. |
| CU-EP08-03: Liberar o poner en cuarentena | HU-EP08-03: Como almacenista, quiero liberar o poner en cuarentena para mantener el proceso trazable y autorizado. | TA-EP08-03-01: definir modelo, reglas y contrato API; TA-EP08-03-02: implementar interfaz y permisos; TA-EP08-03-03: probar aceptación, errores y auditoría. |

### EP09 — WMS salida

| Caso | Historia | Tareas de desarrollo |
|---|---|---|
| CU-EP09-01: Reservar existencias | HU-EP09-01: Como almacenista, quiero reservar existencias para mantener el proceso trazable y autorizado. | TA-EP09-01-01: definir modelo, reglas y contrato API; TA-EP09-01-02: implementar interfaz y permisos; TA-EP09-01-03: probar aceptación, errores y auditoría. |
| CU-EP09-02: Preparar y despachar | HU-EP09-02: Como almacenista, quiero preparar y despachar para mantener el proceso trazable y autorizado. | TA-EP09-02-01: definir modelo, reglas y contrato API; TA-EP09-02-02: implementar interfaz y permisos; TA-EP09-02-03: probar aceptación, errores y auditoría. |
| CU-EP09-03: Registrar consumo o devolución | HU-EP09-03: Como almacenista, quiero registrar consumo o devolución para mantener el proceso trazable y autorizado. | TA-EP09-03-01: definir modelo, reglas y contrato API; TA-EP09-03-02: implementar interfaz y permisos; TA-EP09-03-03: probar aceptación, errores y auditoría. |

### EP10 — WMS control

| Caso | Historia | Tareas de desarrollo |
|---|---|---|
| CU-EP10-01: Consultar saldo y ubicación | HU-EP10-01: Como supervisor de inventario, quiero consultar saldo y ubicación para mantener el proceso trazable y autorizado. | TA-EP10-01-01: definir modelo, reglas y contrato API; TA-EP10-01-02: implementar interfaz y permisos; TA-EP10-01-03: probar aceptación, errores y auditoría. |
| CU-EP10-02: Ejecutar conteo cíclico | HU-EP10-02: Como supervisor de inventario, quiero ejecutar conteo cíclico para mantener el proceso trazable y autorizado. | TA-EP10-02-01: definir modelo, reglas y contrato API; TA-EP10-02-02: implementar interfaz y permisos; TA-EP10-02-03: probar aceptación, errores y auditoría. |
| CU-EP10-03: Proponer reposición | HU-EP10-03: Como supervisor de inventario, quiero proponer reposición para mantener el proceso trazable y autorizado. | TA-EP10-03-01: definir modelo, reglas y contrato API; TA-EP10-03-02: implementar interfaz y permisos; TA-EP10-03-03: probar aceptación, errores y auditoría. |

### EP11 — Integraciones

| Caso | Historia | Tareas de desarrollo |
|---|---|---|
| CU-EP11-01: Intercambiar orden con ERP | HU-EP11-01: Como administrador TI/OT, quiero intercambiar orden con ERP para mantener el proceso trazable y autorizado. | TA-EP11-01-01: definir modelo, reglas y contrato API; TA-EP11-01-02: implementar interfaz y permisos; TA-EP11-01-03: probar aceptación, errores y auditoría. |
| CU-EP11-02: Sincronizar activos y muestras | HU-EP11-02: Como administrador TI/OT, quiero sincronizar activos y muestras para mantener el proceso trazable y autorizado. | TA-EP11-02-01: definir modelo, reglas y contrato API; TA-EP11-02-02: implementar interfaz y permisos; TA-EP11-02-03: probar aceptación, errores y auditoría. |
| CU-EP11-03: Recibir telemetría segregada | HU-EP11-03: Como administrador TI/OT, quiero recibir telemetría segregada para mantener el proceso trazable y autorizado. | TA-EP11-03-01: definir modelo, reglas y contrato API; TA-EP11-03-02: implementar interfaz y permisos; TA-EP11-03-03: probar aceptación, errores y auditoría. |

### EP12 — Seguridad y analítica

| Caso | Historia | Tareas de desarrollo |
|---|---|---|
| CU-EP12-01: Revisar permisos y accesos | HU-EP12-01: Como auditor, quiero revisar permisos y accesos para mantener el proceso trazable y autorizado. | TA-EP12-01-01: definir modelo, reglas y contrato API; TA-EP12-01-02: implementar interfaz y permisos; TA-EP12-01-03: probar aceptación, errores y auditoría. |
| CU-EP12-02: Consultar indicadores trazables | HU-EP12-02: Como auditor, quiero consultar indicadores trazables para mantener el proceso trazable y autorizado. | TA-EP12-02-01: definir modelo, reglas y contrato API; TA-EP12-02-02: implementar interfaz y permisos; TA-EP12-02-03: probar aceptación, errores y auditoría. |
| CU-EP12-03: Probar restauración y aceptación | HU-EP12-03: Como auditor, quiero probar restauración y aceptación para mantener el proceso trazable y autorizado. | TA-EP12-03-01: definir modelo, reglas y contrato API; TA-EP12-03-02: implementar interfaz y permisos; TA-EP12-03-03: probar aceptación, errores y auditoría. |

## 7. Matriz de aplicación por etapa

Las capacidades GOB, MKT, ING, DAT y SEG son transversales; WMS se aplica a materiales, repuestos y lotes cuando proceda. MET y OT dependen de pruebas, instrumentación y diseño aprobado.

| Etapa | Prioridad de digitalización específica | Variable / evidencia candidata | Validación requerida |
|---|---|---|---|
| FL-E01 | Recepción, pesaje y trazabilidad ROM | Tonelaje, lote, humedad | Calibración y protocolo de muestreo |
| FL-E02 | Disponibilidad, mantenimiento y cribado | Granulometría, energía, alarmas | Instrumentación y límites OEM |
| FL-E03 | Clasificación y control de molienda | P80, densidad, energía | Pruebas de liberación y calibración |
| FL-E04 | Dosificación y acondicionamiento | pH, dosificación, densidad | Ensayos de reactivos y compatibilidad |
| FL-E05 | Balance, cinética y control de flotación | Ley, recuperación, aire, nivel | Ensayos batch/ciclo cerrado y piloto |
| FL-E06 | Concentrado, filtración y despacho | Humedad, masa seca y ley | Muestreo representativo y contrato comercial |
| FL-E07 | Agua y relaves | Caudales, sólidos y calidad de agua | Diseño geotécnico y ambiental competente |
| FL-E08 | Electricidad, control, laboratorio y taller | Energía, disponibilidad y QA/QC | Estudios eléctricos, seguridad y metrología |

## 8. Plan de desarrollo y decisiones tecnológicas

| Fase | Alcance | Dependencia | Puerta de aceptación |
|---|---|---|---|
| P0 | Gobernanza, MDM, identidad, repositorio, auditoría y bases | Dueños de datos y taxonomía aprobados | Códigos únicos, permisos negativos, restauración y linaje |
| P1 | MVP catálogo, proveedores, RFQ, ingeniería y GDD | P0 | Flujo RFQ autorizado y navegación de 39 TAG/48 GDD |
| P2 | Compras, WMS, ERP, balances, LIMS y analítica | P0/P1 e interfaces acordadas | Recepción a consumo trazable, conciliación y QA/QC |
| P3 | Telemetría segregada, modelos y simulación | Diseño OT, instrumentación y datos validados | Pruebas de aislamiento, solo lectura, modelos contrastados |

Las fases indican dependencias, no duración ni presupuesto comprometidos. Usar un monolito modular como punto de partida conceptual y evaluar separación de servicios según carga, seguridad y operación. No elegir versión, proveedor cloud ni licencia sin requisitos y evaluación técnica/económica.

| Capa | Patrón o tecnología candidata | Decisión pendiente |
|---|---|---|
| Cliente | Web adaptable, móvil si se justifica | Framework, accesibilidad y operación offline |
| Backend | Monolito modular, REST/OpenAPI | Lenguaje, framework, SLA y carga |
| Datos | PostgreSQL según lámina, objetos privados, índice | Motor de búsqueda, alojamiento y retención |
| Integración | Outbox, adaptadores, contratos versionados | Broker si se necesita; ERP/EAM/LIMS existentes |
| Identidad | RBAC/ABAC/MFA | Proveedor IAM, federación y segregación |
| OT | Historiador de solo lectura y pasarela industrial | Protocolos, DMZ, señales y aprobación de seguridad |
| Entrega | CI/CD, entornos separados, observabilidad | Infraestructura, RPO/RTO, soporte y licencias |

## 9. Gobernanza y control de calidad

Roles propuestos: custodio documental (versiones), ingeniería (especificaciones), metalurgia y laboratorio (calidad técnica), compras (transacciones), almacén (movimientos), HSE (riesgos), TI/OT (interfaces y seguridad), auditor (evidencias independientes). Separar solicitud, aprobación, recepción y ajuste de inventario. Publicar únicamente datos autorizados. Mantener datos brutos, revisiones y linaje; nunca sobrescribir resultados originales por reconciliados.

| KPI | Definición | Meta inicial propuesta |
|---|---|---|
| Integridad TAG | TAG únicos / TAG esperados | 39/39 en catálogo |
| Cobertura GDD | Entidades documentales enlazadas / 48 | 48/48 |
| Trazabilidad documental | Registros fuente con vínculo válido / 333 | 333/333; no equivale a aprobación |
| Cobertura aceptación | Capacidades con prueba y evidencia / catálogo | 100% del alcance liberado |
| Exactitud inventario | Posiciones conciliadas / posiciones contadas | Definir tras línea base |
| Cierre metalúrgico | Diferencia de entradas y salidas con incertidumbre | Tolerancia aprobada por metalurgia |
| Seguridad | Pruebas de segregación y permisos superadas | Sin fallas críticas abiertas antes de liberar |

Marco candidato heredado: ISO 9001, 14001, 45001, 55001, ISO/IEC 17025, IEC 61511 y 62443, GISTM según aplicabilidad. Verificar edición, jurisdicción, alcance y obligaciones contractuales antes de declarar cumplimiento. Proveedores industriales candidatos de la fuente: Metso, Jinpeng y Xinhai, sujetos a homologación; no se han evaluado cotizaciones ni disponibilidad.

## 10. Fuentes, evidencias y anexos

| Fuente | Uso | SHA-256 de la copia consultada |
|---|---|---|
| EBOOK-FL-MASTER-001-R00.md | Base documental | `585411ec92e8aac9390edf5da312c73d0eda3ae2823c57a59b9359f77390f26e` |
| FL_ACT_R00.md | Base documental | `ead9769ececeeb161619b03b47ab2c34052635ef81da57e1707f01c76165bd3c` |
| FL_TECNOLOGIA_R00.md | Base documental | `0a37e3d0121d31e4f7e9c4c43b7ca96cfe3f7de8825f2d65ae8317db2f89022d` |
| GDD-FL-MASTER-001-R00.md | Base documental | `e55a1041790eb9d081363d4a352e5d7713a018a71f59b9db3cfa46710e1001e0` |
| INF-ECO-FL-MASTER-001_R00.png | Lámina de arquitectura y épicas | `00e49eda8c3af09ad9bcd85d9273ffefba9205e53c417c48786eeea8977bf071` |

Fuentes de origen conservadas en gobernanza; repositorios derivados: [ebook](https://chatgpt.com/library/d/6b20517d096481918c08b509c951a1c0), [activos](https://chatgpt.com/library/d/6b2053d2dba0819186babe50c0ac0b2e), [infografías](https://chatgpt.com/library/d/6b20545b76dc81918c053bd904652569), [gemelos](https://chatgpt.com/library/d/6b2054ed45fc81919021042d824c9bde).

### Inventario de las 27 imágenes Marketplace

Los nombres se extraen del inventario del ebook; solo la lámina maestra fue inspeccionada visualmente en esta revisión.

| Archivo original | Familia por código |
|---|---|
| INF-ECO-FL-ACT-001_R00.png | ACT |
| INF-ECO-FL-BAL-001_R00.png | BAL |
| INF-ECO-FL-CAT-001_R00.png | CAT |
| INF-ECO-FL-CAT-E01-001_R00.png | CAT-E01 |
| INF-ECO-FL-CAT-E02-001_R00.png | CAT-E02 |
| INF-ECO-FL-CAT-E03-001_R00.png | CAT-E03 |
| INF-ECO-FL-CAT-E04-001_R00.png | CAT-E04 |
| INF-ECO-FL-CAT-E05-001_R00.png | CAT-E05 |
| INF-ECO-FL-CAT-E06-001_R00.png | CAT-E06 |
| INF-ECO-FL-CAT-E07-001_R00.png | CAT-E07 |
| INF-ECO-FL-CAT-E08-001_R00.png | CAT-E08 |
| INF-ECO-FL-CIF-001_R00.png | CIF |
| INF-ECO-FL-EPI-001_R00.png | EPI |
| INF-ECO-FL-HOME-PLANTA-001_R00.png | HOME-PLANTA |
| INF-ECO-FL-HOME-PROD-001_R00.png | HOME-PROD |
| INF-ECO-FL-HOME-PROV-001_R00.png | HOME-PROV |
| INF-ECO-FL-HOME-TEC-001_R00.png | HOME-TEC |
| INF-ECO-FL-HOME-WMS-001_R00.png | HOME-WMS |
| INF-ECO-FL-INF-001_R00.png | INF |
| INF-ECO-FL-LAB-001_R00.png | LAB |
| INF-ECO-FL-MASTER-001_R00.png | MASTER |
| INF-ECO-FL-PL-001_R00.png | PL |
| INF-ECO-FL-USR-COM-001_R00.png | USR-COM |
| INF-ECO-FL-USR-ING-001_R00.png | USR-ING |
| INF-ECO-FL-USR-PROV-001_R00.png | USR-PROV |
| INF-ECO-FL-USR-VIS-001_R00.png | USR-VIS |
| INF-ECO-FL-WMS-001_R00.png | WMS |

### Anexo A — Registro tecnológico original (transcripción)

# Tecnología de flotación aurífera | FL | R00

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
- [FL-E01 — Recepción y alimentación](ebook_FL-E01.md) — 4 activos
- [FL-E02 — Trituración y cribado](ebook_FL-E02.md) — 5 activos
- [FL-E03 — Molienda y clasificación](ebook_FL-E03.md) — 5 activos
- [FL-E04 — Acondicionamiento de pulpa](ebook_FL-E04.md) — 4 activos
- [FL-E05 — Flotación rougher–scavenger–cleaner](ebook_FL-E05.md) — 5 activos
- [FL-E06 — Espesamiento, filtrado y despacho de concentrado](ebook_FL-E06.md) — 5 activos
- [FL-E07 — Relaves y agua](ebook_FL-E07.md) — 5 activos
- [FL-E08 — Servicios transversales](ebook_FL-E08.md) — 6 activos

## Registros maestros
- [INF](FL_INF_R00.md): 79 registros
- [PL](FL_PL_R00.md): 150 registros
- [ACT](FL_ACT_R00.md): 39 registros
- [BAL](FL_BAL_R00.md): 40 registros
- [LAB](FL_LAB_R00.md): 25 registros

## Referencias y marco normativo
- [Metso, evaluación de flotación](https://www.metso.com/portfolio/flotation-process-assessment/) y [auditoría de flotación](https://www.metso.com/insights/blog/mining-and-metals/flotation-process-audit-and-bottleneck-identification/): relación molienda, muestreo y desempeño.
- [Diagnosis and Optimization of Gold Ore Flotation Circuit via Linear Circuit Analysis and Mass Balance Simulation](https://www.mdpi.com/2075-163X/11/10/1065): caso publicado de circuito aurífero, no parámetros transferibles.
- [Towards Representative Metallurgical Sampling and Gold Recovery Testwork Programmes](https://www.mdpi.com/2075-163x/8/5/193): representatividad y QA/QC.
- [GISTM](https://globaltailingsreview.org/global-industry-standard/): gestión de relaves.
- Referencias candidatas heredadas: ISO 9001, 14001, 45001, 55001, ISO/IEC 17025, IEC 61511 y 62443 cuando procedan. Verificar edición, jurisdicción y aplicabilidad. Proveedores candidatos heredados: Jinpeng, Xinhai, Metso; fichas y manuales OEM pendientes.


### Anexo B — Registro ACT original (transcripción)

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



### Estado de revisión

R00: consolidación conceptual; taxonomía digital, criterios, fases y backlog detallado propuestos. No se han desplegado sistemas ni validado rendimiento, costes, seguridad OT o ensayos metalúrgicos. Aprobación de propietarios de proceso y responsables técnicos pendiente.
