---
title: OroTech Marketplace rector del ecosistema de Flotación Aurífera
codigo: SW-ECO-FL-MASTER-001-R00
revision: R00
fecha: 2026-12-14
tecnologia: FL
origen: T08
capacidad_referencial_t_d_secas: 500
estado: especificacion_conceptual_no_desplegada
idioma: es
---
# OroTech Marketplace — Especificación maestra funcional y tecnológica

## 1. Gobernanza, propósito y límites

**Fuente rectora:** [Tecnología Flotación](https://chatgpt.com/library/d/6b1af98d41308191b4b5d4a87972fd37). **Repositorio:** [Lago de datos](https://chatgpt.com/library/d/6b205176d07c819184f66e5eada81aa6). **Material gráfico:** [software ecosistema Marketplace](https://chatgpt.com/library/d/6b1ff65a90088191960676af7c5c9d80).

OroTech es una plataforma B2B rectora de la información y los flujos empresariales del ecosistema de una planta de oro por tecnología. Esta instancia se limita a FL/T08, con capacidad conceptual de 500 t/d de sólidos secos. Su producto metalúrgico es concentrado Au/Ag, no doré. Gestiona catálogo, proveedores, RFQ, compras, ingeniería, activos, WMS, balances, laboratorio y analítica. No sustituye los sistemas certificados de control de proceso ni las responsabilidades de operadores, ingenieros y autoridades.

Los códigos FL y los registros de origen prevalecen ante discrepancias. Las identificaciones MOT, MOD, DASH, ACTOR y las rutas de software de este documento son propuestas de diseño. No representan sistemas desplegados ni contratos. Las imágenes existentes son evidencia conceptual; su aprobación no está acreditada.

## 2. Índice maestro

1. Gobernanza y límites
2. Índice
3. Línea base y arquitectura
4. Motores del ecosistema
5. Actores, permisos y separación de funciones
6. Módulos funcionales
7. WMS y reglas de inventario
8. Dashboards públicos y privados
9. Mapa del sitio y navegación
10. Flujos de negocio e interoperabilidad
11. Modelo de datos y API
12. Seguridad, calidad y requisitos no funcionales
13. Backlog, fases y aceptación
14. Listado maestro de infografías del ecosistema
15. Gobierno del desarrollo y fuentes
16. Anexos de trazabilidad

## 3. Línea base y arquitectura

| Dimensión | Cantidad | Naturaleza |
| --- | --- | --- |
| Etapas FL | 8 | Gobernanza |
| TAG | 39 | Posiciones funcionales, no unidades instaladas |
| INF | 79 | Títulos registrados |
| PL | 150 | Planos requeridos |
| BAL | 40 | Requerimientos de balance |
| LAB | 25 | Requerimientos de laboratorio |
| Total ACT/INF/PL/BAL/LAB | 333 | Registros, no entregables aprobados |
| GDD | 48 | 1 tecnología + 8 etapas + 39 TAG |
| Proveedores candidatos | 13 | Preselección documental; no homologados |
| Épicas | 12 | Infografía maestra |
| Capacidades digitales | 50 | Propuesta TEC-ECO |
| Infografías Marketplace originales | 27 | Archivos PNG existentes |

```mermaid
flowchart TB
  PUB[Portal público] --> GW[API e identidad]
  PRIV[Portal privado por organización y planta] --> GW
  GW --> MK[Motor Marketplace]
  GW --> WM[Motor WMS]
  GW --> ENG[Motor ingeniería y GDD]
  GW --> MET[Motor metalurgia y LIMS]
  GW --> BI[Motor dashboards y analítica]
  MK --> GOV[Motor gobernanza y datos maestros]
  WM --> GOV
  ENG --> GOV
  MET --> GOV
  BI --> GOV
  GOV --> DB[(Base transaccional y documentos privados)]
  GOV --> EV[Eventos e integración]
  EV --> ERP[ERP / EAM / LIMS]
  OT[PLC / SCADA / historiador] --> RO[Pasarela segregada solo lectura]
  RO --> BI
```

La arquitectura propone un monolito modular inicialmente, API REST documentada, almacenamiento de objetos privado, base relacional y eventos transaccionales. El portal público consume proyecciones publicadas; el privado consulta datos por organización, planta y rol. El dominio OT es independiente y no admite comandos desde el Marketplace. El sistema rector no replica indebidamente los libros contables ni el historiador.

## 4. Motores rectores del ecosistema

Un motor es un conjunto de reglas, estados, datos y servicios reutilizables; no necesariamente un microservicio independiente.

| Código | Motor | Responsabilidad | Objetos principales | Aceptación |
| --- | --- | --- | --- | --- |
| MOT-01 | Marketplace rector | Catálogo, búsqueda, alta de proveedor, RFQ, comparación y OC | Producto, oferta, RFQ, dictamen | Publicación autorizada; RFQ versionada; ofertas segregadas |
| MOT-02 | WMS | Recepción, inspección, ubicación, reserva, picking, entrega, devolución y conteo | SKU, lote, serie, movimiento | Saldo no negativo y reserva concurrente atómica |
| MOT-03 | Dashboards y analítica | Proyecciones públicas aprobadas; KPIs privados por rol y planta | Indicador, período, fuente, permiso | Sin fugas de datos y métricas reproducibles |
| MOT-04 | Gobernanza documental y MDM | Identidades, jerarquía FL, revisión, aprobación, auditoría | Documento, revisión, TAG, organización | No publicar borrador; identidad única |
| MOT-05 | Ingeniería, activos y GDD | Fichas, planos, equivalencias, expedientes y mantenimiento | FT, PL, GDD, EQ, OT de mantenimiento | Diferenciar TAG de unidad física |
| MOT-06 | Metalurgia y laboratorio | Muestras, cadena de custodia, QA/QC, balance y reconciliación | LAB, BAL, resultado, corriente | Datos crudos inalterados; aprobación independiente |
| MOT-07 | Workflow y autorizaciones | Estados, tareas, escalamiento, aprobación y notificaciones | Caso, transición, decisión | Separación de funciones y registro de razón |
| MOT-08 | Integración e interoperabilidad | ERP, EAM, LIMS, datos industriales, eventos e importación | Mensaje, contrato, correlación | Idempotencia, reintento y conciliación |
| MOT-09 | Identidad y seguridad | Autenticación, RBAC/ABAC, MFA, sesión y auditoría | Usuario, rol, atributo, permiso | Denegar por defecto; pruebas multiempresa |

## 5. Actores y control de acceso

Los perfiles básicos heredados de la infografía maestra son visitante, comprador, proveedor, ingeniero, metalurgista, laboratorista, compras, almacén, mantenimiento, HSE, finanzas, custodio documental, auditor y administrador TI. Se añaden dirección de planta y aprobador de calidad como roles funcionales propuestos. Una persona puede tener roles compatibles, pero la separación de funciones se aplica a cada transacción. Registro de cuenta no equivale a homologación.

| Rol | Actor | Acciones autorizables | Restricción |
| --- | --- | --- | --- |
| VIS | Visitante público | Catálogo publicado, información institucional | Sin datos de otras personas ni inventario real |
| COM | Comprador registrado | RFQ, ofertas propias, pedidos propios | Sin ofertas de otros compradores |
| PRO | Proveedor | Perfil, productos, ofertas propias, entregas asignadas | Sin ofertas competidoras ni costos internos |
| ING | Ingeniero de planta | TAG, FT, PL, GDD, evaluación técnica | No adjudica por sí solo |
| MET | Metalurgista | Corrientes, balances, reconciliación | No altera resultados crudos |
| LAB | Laboratorista | Muestras, métodos, resultados, QA/QC | No aprueba su propio resultado si exige doble control |
| CPR | Compras | RFQ, comparación, OC y seguimiento | No recibe físicamente ni autoriza su propio pago |
| ALM | Almacén | Recepción, ubicación, picking, conteo | No libera calidad ni aprueba ajuste propio |
| MNT | Mantenimiento | Unidades, OT, repuestos, reservas | No cambia saldos directamente |
| HSE | Seguridad y ambiente | Riesgos, fichas de seguridad, bloqueos autorizados | Sin permiso general de compras |
| FIN | Finanzas | Costos, presupuestos, conciliación ERP | No modifica movimientos físicos |
| DOC | Custodio documental | Versiones, metadatos, publicación | No sustituye aprobación técnica |
| AUD | Auditor | Lectura autorizada de evidencia y eventos | No modifica registros auditados |
| ADM | Administrador TI | Configuración, roles y soporte | Sin aprobación comercial automática |
| DIR | Dirección de planta | KPI, excepciones, aprobaciones por mandato | Acceso limitado por planta |
| CAL | Calidad/inspector | Inspección y liberación o rechazo | No aprueba sus propios ajustes de inventario |

### 5.1 Matriz de permisos resumida

C = crear; L = leer en su ámbito; V = validar/aprobar si posee delegación; E = ejecutar operación; — = no autorizado. La matriz no sustituye los permisos de objeto. Los visitantes solo consultan publicaciones. Cada consulta y escritura se valida en servidor con organización, planta, propietario, estado, clasificación y rol.

| Rol | Catálogo | RFQ/OC | Ingeniería | WMS | BAL/LAB | Dashboards | Administración/auditoría |
| --- | --- | --- | --- | --- | --- | --- | --- |
| VIS | L | — | — | — | — | — | — |
| COM | L | C/L | L | — | — | — | — |
| PRO | C/L | C/L | L | L | — | — | — |
| ING | L | L/V técnico | C/L/V | L | L | L | — |
| MET | L | — | L | — | C/L/V | L | — |
| LAB | — | — | L | — | C/L | L | — |
| CPR | L | C/L/V | L | L | — | L | — |
| ALM | L | L | L | E/L | — | L | — |
| MNT | L | L | C/L | C/L | — | L | — |
| HSE | L | L | L/V HSE | L/V HSE | L | L | — |
| FIN | L | L/V financiero | L | L | L | L | — |
| DOC | C/L/V publicación | — | C/L | — | L | L | — |
| AUD | L | L | L | L | L | L | L |
| ADM | — | — | — | — | — | L técnico | C/L/E |
| DIR | L | L/V | L | L/V | L/V | L | L |
| CAL | L | L | L | E/V calidad | V calidad | L | — |

## 6. Listado maestro de módulos funcionales

Los módulos siguientes implementan capacidades de los motores. Las rutas son propuestas de navegación, no URL de un sitio existente.

| MOD-FL | Módulo | Motor | Épica | Ruta propuesta | Datos | Aceptación |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | Gobernanza y taxonomía | MOT-04 | EP01 | /app/gobernanza | FL/etapa/TAG, documento y revisión | Unicidad y publicación controlada |
| 02 | Identidad y organizaciones | MOT-09 | EP01/EP12 | /app/admin/identidad | Usuario, organización, rol, planta | Acceso denegado entre organizaciones |
| 03 | Catálogo tecnológico | MOT-01 | EP02 | /tecnologias/flotacion | 8 etapas y 39 TAG | Filtro por etapa y vínculo FT |
| 04 | Catálogo de productos | MOT-01 | EP02 | /productos | Producto, SKU candidato, FT | Separar catálogo de stock |
| 05 | Directorio y homologación | MOT-01 | EP03 | /proveedores | Proveedor, especialidad, evidencia | Estado candidato no equivale a homologado |
| 06 | Portal comprador | MOT-01 | EP04 | /app/comprador | RFQ, pedido, seguimiento | Solo datos propios |
| 07 | Portal proveedor | MOT-01 | EP03/EP04 | /app/proveedor | Oferta, producto, ASN | Aislamiento de ofertas |
| 08 | RFQ y comparación | MOT-01 | EP04 | /app/compras/rfq | Especificación, versión, oferta, dictamen | Comparación misma revisión |
| 09 | Compras y OC | MOT-01 | EP04 | /app/compras/ordenes | OC, autorización, recepción | No emitir sin aprobación |
| 10 | Activos y unidades instaladas | MOT-05 | EP05 | /app/planta/activos | TAG, EQ, serie | Cardinalidad TAG–EQ explícita |
| 11 | Fichas, planos e infografías | MOT-05 | EP05 | /app/ingenieria/documentos | FT, PL, INF | Última revisión aprobada |
| 12 | Gemelos digitales documentales | MOT-05 | EP05 | /app/planta/gemelos | GDD y evidencia | 48 entidades navegables |
| 13 | Mantenimiento y repuestos | MOT-05 | EP05/EP10 | /app/mantenimiento | OT, EQ, reserva | Consumo vinculado a OT |
| 14 | Balances metalúrgicos | MOT-06 | EP06 | /app/metalurgia/balances | BAL, corriente, ley | Control de cierre e incertidumbre |
| 15 | Muestreo y laboratorio | MOT-06 | EP07 | /app/laboratorio | LAB, muestra, ensayo, QA/QC | Cadena de custodia completa |
| 16 | WMS recepción y calidad | MOT-02 | EP08 | /app/wms/entradas | OC, ASN, recepción, inspección | Cuarentena no disponible |
| 17 | WMS ubicaciones y existencias | MOT-02 | EP08/EP10 | /app/wms/inventario | SKU, lote, ubicación | Saldo por dimensión |
| 18 | WMS reservas y picking | MOT-02 | EP09 | /app/wms/salidas | Reserva, picking, entrega | Reserva atómica y control de lote |
| 19 | WMS devoluciones y transferencias | MOT-02 | EP09 | /app/wms/movimientos | Transferencia, devolución | Movimientos compensatorios |
| 20 | WMS conteo y reposición | MOT-02 | EP10 | /app/wms/control | Conteo, ajuste, reposición | Doble control de ajuste |
| 21 | HSE y calidad | MOT-07 | EP05/EP12 | /app/hse-calidad | Riesgo, inspección, bloqueo | No liberar sin evidencia |
| 22 | Finanzas y costos | MOT-08 | EP11 | /app/finanzas | Costo, OC, conciliación | ERP conserva autoridad contable |
| 23 | Dashboards públicos | MOT-03 | EP12 | /indicadores | Publicación, métrica agregada | Sin datos de operación privados |
| 24 | Dashboards privados | MOT-03 | EP12 | /app/dashboard | KPI por rol/planta | Fuente, período y calidad visibles |
| 25 | Integración ERP/EAM/LIMS/OT | MOT-08 | EP11 | /app/integraciones | Evento, mensaje, estado | Idempotencia y sin escritura OT |
| 26 | Workflow, alertas y notificaciones | MOT-07 | EP01/EP12 | /app/tareas | Tarea, aprobación, alerta | No saltar estados |
| 27 | Auditoría y administración | MOT-09 | EP12 | /app/admin/auditoria | Evento, permiso, configuración | Historial y acceso restringidos |

## 7. Motor WMS — Warehouse Management System

### 7.1 Alcance y exclusiones

El WMS administra repuestos, consumibles autorizados, herramientas, equipos menores y componentes recepcionados no instalados. No administra oro, pulpa, concentrado, relaves ni sustancias reguladas; estos requieren sistemas de operación/metalurgia, custodia o gestión especializada. No sustituye ERP (contabilidad y OC) ni EAM (activos instalados y órdenes de trabajo). Un TAG no es SKU; un equipo instalado no es stock disponible.

Jerarquía: organización → planta FL/T08 → almacén → zona → pasillo → rack → nivel → ubicación. Dimensiones: SKU, UOM, lote, serie cuando aplique, vencimiento, condición, criticidad, propietario y ubicación; código QR/GS1 cuando proceda. Las conversiones UOM se aprueban y versionan.

### 7.2 Flujo de entrada, salida y control

```mermaid
flowchart LR
 OC[OC aprobada] --> ASN[Aviso de llegada]
 ASN --> REC[Recepción física]
 REC --> INS[Inspección]
 INS -->|Conforme| LIB[Liberación]
 INS -->|No conforme o pendiente| Q[Cuarentena]
 Q -->|Dictamen autorizado| LIB
 Q --> REJ[Rechazo o devolución]
 LIB --> UBI[Ubicación]
 UBI --> RES[Reserva por OT o solicitud]
 RES --> PICK[Picking y escaneo]
 PICK --> VER[Verificación]
 VER --> ENT[Entrega]
 ENT --> CON[Consumo]
 ENT --> DEV[Devolución e inspección]
 CON --> ERP[Conciliación ERP/EAM]
 DEV --> INS
```

### 7.3 Transacciones WMS

| Código | Transacción | Precondición | Regla | Resultado |
| --- | --- | --- | --- | --- |
| W01 | Recepción | OC aprobada, proveedor, ASN opcional | Registrar cantidad, lote/serie, evidencia y discrepancia | Pendiente inspección |
| W02 | Inspección | Recepción identificada | Clasificar, evidencias, dictamen por calidad | Liberado / cuarentena / rechazado |
| W03 | Ubicación | Stock liberado | Escanear origen y destino; confirmar capacidad/compatibilidad | Ubicado |
| W04 | Reserva | Solicitud u OT válida | Bloquear saldo elegible atómicamente; vencimiento de reserva | Reservado |
| W05 | Picking | Reserva vigente | FIFO/FEFO según política, escaneo y trazabilidad | Preparado |
| W06 | Entrega | Picking verificado | Verificar destinatario y cantidad; emitir movimiento | Entregado |
| W07 | Consumo | Entrega asociada a OT/centro | Confirmar consumo y evento ERP/EAM | Consumido |
| W08 | Devolución | Entrega identificada | Inspección y disposición; no liberar automáticamente | Pendiente inspección |
| W09 | Transferencia | Ubicación origen/destino autorizadas | Movimiento doble con estado tránsito si aplica | Recibido destino |
| W10 | Conteo cíclico | Plan aprobado | Conteo ciego, reconteo y diferencia | Pendiente ajuste |
| W11 | Ajuste | Diferencia justificada | Aprobador independiente; movimiento compensatorio | Contabilizado |
| W12 | Reposición | Demanda, plazo, stock seguridad | Proponer solicitud de compra; sin auto-OC | Solicitud pendiente |

### 7.4 Reglas e invariantes

- Disponible inmediato = cantidad liberada elegible − reservas activas, en el mismo ámbito SKU/lote/ubicación y unidad; cuarentena, rechazo, tránsito y bloqueos no se cuentan como disponible. Físico = suma de estados físicos sin doble conteo. Reservado es subconjunto de liberado, no stock adicional.
- Prohibir existencias negativas. Una transacción de reserva comprueba y bloquea saldo en base de datos; dos solicitudes simultáneas no pueden consumir el mismo stock. Cancelación y expiración liberan reserva con evento auditable.
- Movimientos confirmados no se eliminan: rectificar mediante reversión/compensación autorizada y referencia al original. Registrar usuario, instante, idempotencia, motivo y entidad origen.
- FIFO para inventario elegible sin vencimiento; FEFO cuando aplica vencimiento. Excepciones justificadas y autorizadas; ningún picking de material bloqueado.
- Conteo ciego sin mostrar saldo teórico; reconteo ante discrepancia y ajuste aprobado por actor distinto. Inventario en tránsito no se contabiliza simultáneamente en ambos almacenes.
- Reposición conceptual = demanda esperada durante plazo de suministro + stock de seguridad; parámetros pendientes de validación. No disparar compras automáticas sin control.

Ejemplo sintético de la infografía WMS: 23 unidades físicas, 20 liberadas, 3 en cuarentena, 4 reservadas. Disponible = 20 − 4 = 16. Dos reservas de 10 unidades concurrentes: solo una puede completarse, la otra debe rechazarse o quedar pendiente explícita. El ejemplo no representa stock real.

## 8. Dashboards públicos y privados

### 8.1 Principio rector

El portal público solo muestra catálogo publicado y cifras documentales aprobadas, no existencias operativas, precios negociados, ofertas privadas, leyes de mineral, producción, pérdidas, costos o ubicación sensible. Los dashboards privados se calculan sobre datos de la organización y planta autorizadas. Mostrar fecha de corte, fuente, fórmula, unidad, estado de calidad, filtros, permisos y responsable. Si no hay datos, mostrar «sin datos», nunca cero ficticio. Los objetivos y umbrales se configuran tras aprobación.

| Código | Dashboard | Rol principal | Indicadores/visualizaciones | Fuente | Restricción |
| --- | --- | --- | --- | --- | --- |
| D-PUB-01 | Home institucional | VIS | Tecnología FL/T08, 8 etapas, alcance conceptual | Catálogo publicado | Sin datos de operación |
| D-PUB-02 | Catálogo y productos | VIS | 39 posiciones, productos publicados, familias | MDM/DMS | No presentar TAG como stock |
| D-PUB-03 | Proveedores públicos | VIS | Perfiles publicados, especialidad, estado autorizado | Marketplace | No publicar cotizaciones ni homologación no acreditada |
| D-PUB-04 | Biblioteca y ecosistema | VIS | INF publicadas, recursos, cifras documentales | DMS | No exponer planos restringidos |
| D-PRI-01 | Comprador | COM | RFQ propias, estado pedidos, entregas | Marketplace | Propietario/organización |
| D-PRI-02 | Proveedor | PRO | Ofertas propias, solicitudes asignadas, entregas | Marketplace | No ofertas competidoras |
| D-PRI-03 | Dirección | DIR | Producción, recuperación, disponibilidad, costos, alertas | ERP/EAM/BAL | Datos aprobados, planta |
| D-PRI-04 | Ingeniería | ING | Cobertura FT/PL/INF, revisiones, brechas, GDD | DMS/EAM | Solo documentos autorizados |
| D-PRI-05 | Metalurgia | MET | Masa, ley, recuperación, cierre, consumo específico | BAL/LIMS | No confundir modelo y medido |
| D-PRI-06 | Laboratorio | LAB/CAL | Muestras, tiempo respuesta, QA/QC, rechazos | LIMS | Datos crudos y liberados diferenciados |
| D-PRI-07 | Compras | CPR | RFQ, ofertas, OC, tiempos y excepciones | Marketplace/ERP | Comercial restringido |
| D-PRI-08 | WMS entrada | ALM/CAL | Recepciones, cuarentena, liberaciones, tiempo ubicación | WMS | Almacén y planta |
| D-PRI-09 | WMS salida | ALM/MNT | Reservas, picking, entregas, stockout | WMS/EAM | Almacén y solicitudes asignadas |
| D-PRI-10 | WMS control | ALM/DIR | Exactitud, rotación, obsolescencia, ajustes | WMS/ERP | Costos solo FIN/DIR autorizados |
| D-PRI-11 | Mantenimiento | MNT | OT, disponibilidad, repuestos críticos, MTTR | EAM/WMS | Unidades verificadas |
| D-PRI-12 | HSE y calidad | HSE/CAL | Hallazgos, inspecciones, bloqueos | HSE/WMS | Datos personales minimizados |
| D-PRI-13 | Finanzas | FIN | Compromisos, costos, conciliación | ERP | Acceso financiero |
| D-PRI-14 | Gobernanza y auditoría | DOC/AUD | Revisiones, aprobaciones, accesos, trazabilidad | DMS/auditoría | Auditoría solo lectura |
| D-PRI-15 | Administración TI | ADM | Integraciones, incidentes, disponibilidad, colas | Observabilidad | Sin acceso empresarial por defecto |

### 8.2 Diccionario inicial de KPI

Todas las métricas tienen período, corte y versión. Denominador cero = no calculable. Las cifras documentales se actualizan por revisión aprobada. Los KPI operacionales necesitan datos reales y criterios de inclusión validados.

| KPI | Indicador | Fórmula | Unidad | Fuente | Condición |
| --- | --- | --- | --- | --- | --- |
| K01 | Cobertura documental | N.º documentos aprobados / N.º requeridos × 100 | % | DMS | Por familia y etapa |
| K02 | Cobertura proveedores | TAG con al menos un candidato / TAG totales ×100 | % | MDM/MKT | Candidato ≠ homologado |
| K03 | Conversión RFQ | RFQ adjudicadas / RFQ cerradas ×100 | % | MKT | Cohorte de cierre |
| K04 | Tiempo RFQ | Fecha decisión − fecha emisión | h/d | MKT | Mediana y percentiles |
| K05 | Exactitud inventario | Posiciones contadas conformes / posiciones contadas ×100 | % | WMS | Tolerancia aprobada |
| K06 | Fill rate | Líneas atendidas completas / líneas solicitadas ×100 | % | WMS | Por período y demanda válida |
| K07 | Stockouts | Número de líneas no atendidas por falta de saldo | n | WMS | Distinguir pendiente/cancelada |
| K08 | OTIF | Entregas completas y a tiempo / entregas comprometidas ×100 | % | WMS/ERP | Fecha prometida congelada |
| K09 | Rotación | Costo de consumos / inventario promedio valorizado | veces/período | ERP/WMS | Misma base de valoración |
| K10 | Obsolescencia | Valor stock sin movimiento según umbral / valor stock total ×100 | % | ERP/WMS | Umbral aprobado |
| K11 | Recepción–ubicación | Fecha ubicación − fecha recepción | h | WMS | Separar demora calidad |
| K12 | Picking | Fecha verificación − fecha inicio picking | min | WMS | Por orden |
| K13 | Recuperación Au | 100 × masa conc. seca × ley conc. / (masa alim. seca × ley alim.) | % | BAL/LIMS | Misma ventana, inventarios reconciliados |
| K14 | Cierre masa | 100 × (entradas − salidas − variación inventario) / entradas | % | BAL | Signo y base seca |
| K15 | Consumo específico energía | kWh / t seca procesada | kWh/t | Historiador/BAL | Medición calibrada |
| K16 | Agua fresca específica | m³ agua fresca / t seca procesada | m³/t | BAL | Frontera definida |
| K17 | Tiempo laboratorio | Fecha liberación − recepción muestra | h | LIMS | Separar reproceso |
| K18 | QA/QC conforme | Controles conformes / controles evaluados ×100 | % | LIMS | Regla y lote analítico |
| K19 | Disponibilidad | Tiempo disponible / tiempo requerido ×100 | % | EAM | Definición de parada aprobada |
| K20 | MTTR | Tiempo total reparación / número reparaciones cerradas | h | EAM | Unidad y ventana |

## 9. Mapa del sitio

### 9.1 Navegación pública y privada

```text
OroTech Marketplace
├── /                         Inicio público
├── /tecnologias              Catálogo tecnológico
│   └── /flotacion            FL/T08
│       └── /etapas/{etapa}   FL-E01 … FL-E08
│           └── /activos/{tag} (vista pública aprobada)
├── /productos                Familias y modelos publicados
│   └── /{id}                 Ficha comercial pública
├── /proveedores              Directorio público
│   └── /{id}                 Perfil publicado
├── /indicadores              Cifras documentales
├── /biblioteca               Infografías y documentos publicados
├── /ayuda                    Soporte, políticas, privacidad
├── /registro                 Alta comprador/proveedor
├── /login                    Autenticación
└── /app                      Área autenticada; selector de organización/planta
    ├── /dashboard            Vista por rol
    ├── /comprador            RFQ propias / pedidos / entregas
    ├── /proveedor            Perfil / productos / ofertas / ASN
    ├── /compras              RFQ / comparación / órdenes / homologación
    ├── /planta               Etapas / activos / gemelos
    ├── /ingenieria           Fichas / planos / infografías / revisiones
    ├── /metalurgia           Balances / corrientes / reconciliación
    ├── /laboratorio          Muestras / resultados / QA-QC
    ├── /mantenimiento       OT / repuestos / historial
    ├── /wms                 Inicio WMS
    │   ├── /entradas        ASN / recepción / inspección
    │   ├── /inventario      Existencias / lotes / ubicaciones
    │   ├── /salidas         Reserva / picking / entrega
    │   ├── /movimientos     Transferencia / devolución
    │   └── /control         Conteo / ajustes / reposición
    ├── /hse-calidad          Riesgos / inspecciones / bloqueos
    ├── /finanzas            Compromisos / conciliación
    ├── /gobernanza          MDM / documentos / aprobaciones
    ├── /tareas              Bandeja de trabajo y notificaciones
    ├── /integraciones       Estado de mensajes y conciliación
    └── /admin               Identidad / permisos / auditoría
```

### 9.2 Pantallas y criterios de experiencia

- Home: buscador por palabra, familia, TAG o SKU autorizado; navegación Tecnologías, Productos, Proveedores, Mi planta, WMS. Mi planta y WMS redirigen a login y validan permiso; no son vistas operativas públicas.
- Catálogo FL: tarjetas por etapa, denominación, número de posiciones, evidencia publicada; no precios, stock ni certificaciones inventados. Detalle TAG enlaza FT/INF/PL solo según publicación.
- RFQ: asistente de selección de TAG/FT, cantidad y unidad solicitadas, condiciones, adjuntos privados, revisión y aprobación; destinatarios autorizados; comparador técnico/comercial con criterios consistentes.
- Portal privado: selector organización/planta, breadcrumbs, búsqueda autorizada, filtros por etapa/estado, exportación autorizada y registro de acceso. Menús adaptados a rol, no como sustituto de autorización en servidor.
- WMS móvil: escaneo, confirmación servidor, mensajes de error claros; no declarar movimiento exitoso antes del acuse persistido. Si se admite trabajo sin conexión, cola firmada, control de duplicados y resolución de conflictos previa a confirmación.

## 10. Flujos de negocio e interoperabilidad

### 10.1 Cadena de trazabilidad integral

```mermaid
flowchart LR
 E[Etapa FL] --> T[TAG]
 T --> FT[Ficha técnica revisionada]
 FT --> R[RFQ]
 R --> OF[Oferta privada]
 OF --> DT[Dictamen técnico y comercial]
 DT --> OC[OC autorizada ERP]
 OC --> REC[Recepción WMS]
 REC --> SKU[SKU lote serie]
 SKU --> ENT[Entrega a OT o instalación]
 ENT --> EQ[Unidad EQ verificada si aplica]
 EQ --> GDD[Gemelo documental]
 GDD --> EVI[Evidencia documental BAL LAB mantenimiento]
```

### 10.2 Estados principales

| Objeto | Estados propuestos | Regla de transición |
| --- | --- | --- |
| Proveedor | Borrador → candidato → evaluado → homologado / rechazado / suspendido | Homologación por evidencia, alcance y vigencia; no automática |
| Producto | Borrador → revisión → publicado → retirado | Publicación autorizada; historial conservado |
| RFQ | Borrador → revisión → emitida → ofertas recibidas → evaluación → adjudicada / desierta / cancelada | Congelar especificación emitida; cambios por nueva revisión |
| Oferta | Borrador → presentada → en evaluación → aceptada / rechazada / vencida | Solo proveedor propietario modifica borrador; mantener versión presentada |
| OC | Propuesta → aprobación → emitida ERP → parcial → recibida → cerrada / cancelada | Aprobaciones técnicas y financieras según delegación |
| Documento | Borrador → revisión → aprobado → publicado / obsoleto | No sustituir versión histórica |
| Muestra | Planificada → tomada → recibida → analizada → QA/QC → liberada / retenida | Cadena de custodia y método versionado |
| Balance | Borrador → calculado → revisado → reconciliado → aprobado | Conservar mediciones crudas y ajustes separados |
| GDD | Conceptual → ingeniería validada → conectado → simulación validada | No avanzar sin evidencia de madurez |

### 10.3 Integraciones y sistema de registro autoritativo

| Sistema | Autoridad | Intercambio | Control |
| --- | --- | --- | --- |
| OroTech MDM/DMS | Taxonomía FL, TAG, documentos y publicación | ID, revisión, clasificación | Aprobación y hash |
| Marketplace | RFQ, oferta y evaluación | RFQ, dictamen, solicitud OC | Segregación de ofertas |
| ERP | OC formal, contabilidad, pagos, valoración | OC, recepción, conciliación | Idempotencia y control financiero |
| WMS | Existencia física de almacén y movimientos | SKU, lote, serie, movimiento | No saldo negativo |
| EAM/CMMS | Unidades instaladas y OT | EQ, OT, reserva/consumo | Vínculo TAG–EQ |
| LIMS | Muestras, métodos y resultados liberados | LAB, ensayo, QA/QC | Integridad de resultado |
| BAL | Cálculo y reconciliación metalúrgica | Corrientes, período, resultado | Incertidumbre y revisión |
| Historiador OT | Mediciones industriales | Agregados de lectura autorizada | Pasarela segregada sin comando |
| BI | Proyecciones, no registros maestros | KPI, fecha corte, versión | Permisos y linaje |

## 11. Modelo de datos lógico y API

### 11.1 Entidades y relaciones

| Entidad | Clave propuesta | Relaciones y atributos esenciales |
| --- | --- | --- |
| Organización | ORG-ID | Plantas, miembros, políticas |
| Planta | PLANT-ID | ORG-ID, tecnología FL, estado, capacidad referencial |
| Tecnología | FL | Origen T08; etapas |
| Etapa | FL-E## | Tecnología, nombre, posición |
| TAG | FL-E##-## | Etapa, función, FT, GDD |
| EQ | EQ-UUID | TAG, serial, OEM, estado, ubicación; solo unidad verificada |
| Documento | DOC-ID + revisión | Código FT/INF/PL/BAL/LAB, clasificación, hash, aprobación |
| Proveedor | SUP-ID | Organización, especialidad, candidatos y evaluaciones |
| Producto | PROD-ID | OEM, modelo, especificación, estado publicación |
| Asociación TAG-producto | MAP-ID | TAG, PROD, equivalencia, evidencia y dictamen |
| SKU | SKU-ID | Producto, UOM, lote/serie, criticidad, vencimiento |
| RFQ | RFQ-ID + revisión | Comprador, líneas TAG/FT, vencimiento, estado |
| Oferta | OFR-ID + revisión | RFQ, proveedor, precio privado, condiciones, documentos |
| Orden compra | PO-ID | ERP-ID, oferta, líneas, cantidad, moneda y estado |
| Recepción | REC-ID | PO, ASN, líneas, inspección |
| Lote/serie | LOT-ID / SERIAL-ID | SKU, recepción, condición |
| Ubicación | LOC-ID | Almacén, jerarquía, restricciones |
| Movimiento | MOV-ID | SKU/lote/serie, origen, destino, cantidad, estado, idempotencia |
| Reserva | RES-ID | SKU, lote, OT, cantidad, vencimiento |
| Orden de trabajo | WO-ID | EAM-ID, EQ, repuestos |
| Muestra | SMP-ID | LAB, corriente, punto, cadena de custodia |
| Resultado | RESLAB-ID | Muestra, método, unidad, QA/QC, versión |
| Balance | BAL-ID + período + revisión | BAL de origen, entradas, salidas, incertidumbre |
| Gemelo | GDD-ID | Tecnología/etapa/TAG, documentos y enlaces EQ |
| Indicador | KPI-ID + período | Fórmula, fuente, valor, calidad y permiso |
| Auditoría | EVT-ID | Actor, entidad, operación, instante, correlación, razón |

La integridad referencial impide documentos sin entidad válida. Toda entidad empresarial contiene ámbito de organización/planta. Identificadores externos se mapean sin reutilizar TAG. Un producto puede satisfacer varios TAG, una posición puede tener varias unidades EQ y un SKU puede corresponder a varios lotes. No inferir unidades instaladas a partir de TAG.

### 11.2 Contratos API iniciales (rutas propuestas, no servicios activos)

| Método / endpoint | Uso | Control |
| --- | --- | --- |
| GET /api/v1/public/technologies/FL/stages | Etapas publicadas | Proyección pública |
| GET /api/v1/public/products | Búsqueda y filtros | Solo campos públicos |
| GET /api/v1/plants/{id}/tags | Inventario TAG | ABAC planta |
| GET /api/v1/gdd/{id} | Expediente autorizado | Permiso por evidencia |
| POST /api/v1/rfqs | Crear borrador | Comprador autorizado, idempotencia |
| POST /api/v1/rfqs/{id}/submit | Emitir revisión aprobada | Validar workflow y versión |
| POST /api/v1/offers | Presentar oferta | Proveedor invitado |
| POST /api/v1/purchase-orders | Proponer OC | Aprobación y ERP |
| POST /api/v1/wms/receipts | Registrar recepción | OC válida, idempotencia |
| POST /api/v1/wms/inspections | Dictamen de calidad | Rol independiente |
| POST /api/v1/wms/reservations | Reserva | Bloqueo transaccional |
| POST /api/v1/wms/movements | Movimiento confirmado | Permiso, saldo y trazabilidad |
| POST /api/v1/wms/counts | Conteo ciego | Alcance y doble control |
| POST /api/v1/lab/samples | Muestra | Cadena de custodia |
| POST /api/v1/balances/{id}/reconcile | Reconciliación | Versión, datos crudos intactos |
| GET /api/v1/dashboards/{id} | KPI autorizado | Período, origen, calidad |
| POST /api/v1/integrations/events | Recepción de evento firmado | Idempotencia y correlación |

Convenciones: validación de esquema y unidad, paginación, errores estructurados, control de versión optimista, clave idempotente en escrituras transaccionales y autorización a nivel de objeto. Los eventos incluyen event_id, tipo, versión de esquema, tenant, instante UTC, correlación, entidad y clasificación; el patrón outbox evita perder eventos ante fallos. Reintentos limitados, cola de errores y conciliación manual. No incluir secretos ni datos sensibles innecesarios en payload/logs.

## 12. Seguridad, calidad y requisitos no funcionales

- RBAC + ABAC, MFA para perfiles privilegiados y operaciones sensibles, mínimo privilegio, denegación por defecto, expiración de sesiones y revocación; pruebas de acceso cruzado entre organizaciones.
- Separación de funciones: quien registra recepción no aprueba ajuste propio; quien ofrece no adjudica; quien crea ficha no publica sin aprobación. Delegaciones acotadas y auditadas.
- Cifrado en tránsito y reposo, secretos en gestor dedicado, enlaces privados con expiración, control de descarga, escaneo de adjuntos, saneamiento de entradas, auditoría protegida contra alteración y minimización de datos personales.
- IT/OT segregados, pasarela solo lectura, sin credenciales PLC en aplicación ni rutas de comando. Telemetría no validada identificada como tal. Seguridad funcional industrial independiente.
- Backups cifrados, restauración ensayada, RPO/RTO y retención definidos con propietarios. Los objetivos de disponibilidad, latencia, capacidad, tiempo de recuperación y soporte requieren definición contractual; no se declaran cumplidos.
- Accesibilidad y navegación por teclado, etiquetas y contraste; idioma español, zona horaria explícita, unidades y moneda; pruebas funcionales, concurrencia, seguridad, recuperación y accesibilidad.
- Protección de información comercial: oferta privada visible solo a actores autorizados; publicar proyecciones sanitizadas; auditoría de exportación. Sin datos operacionales ni costos sensibles en dashboards públicos.

## 13. Backlog, fases de implementación y aceptación

La infografía maestra establece 12 épicas, 36 casos de uso, 36 historias y 108 tareas. Se incorpora el backlog desarrollado en TEC-ECO como línea base propuesta; cada historia requiere modelo/API, interfaz/permisos y pruebas/auditoría. No es compromiso contractual ni software ejecutado.

### 13.1 Backlog heredado de TEC-ECO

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

### 13.2 Fases y puertas de aceptación

| Fase | Entregable | Pruebas de salida |
| --- | --- | --- |
| P0 | MDM, identidad, DMS, auditoría | 39 TAG únicos, 8 etapas, acceso cruzado denegado, publicación aprobada |
| P1 | Marketplace, RFQ, proveedores, ingeniería y GDD | RFQ versionada, ofertas aisladas, 48 GDD navegables, catálogo público saneado |
| P2 | Compras/ERP, WMS, BAL/LAB, dashboards | Concurrencia reserva, cuarentena, reversión, QA/QC, KPI reproducible y conciliación |
| P3 | Integraciones industriales y simulación | Pasarela solo lectura, datos calibrados, pruebas de recuperación, validación técnica independiente |

### 13.3 Casos críticos de aceptación

| Prueba | Escenario | Resultado exigido |
| --- | --- | --- |
| T01 | Visitante solicita URL privada de FT | 403/404 sin fuga de existencia o contenido |
| T02 | Proveedor A solicita oferta B | Denegación y auditoría |
| T03 | Dos reservas de 10 con 16 disponibles | Una confirmada, otra rechazada/pendiente; saldo 6 |
| T04 | Picking de lote en cuarentena | Bloqueado |
| T05 | Reenvío de recepción con misma clave | Una recepción; sin duplicación de stock |
| T06 | Corrección de movimiento confirmado | Compensación registrada, original intacto |
| T07 | Resultado LAB no conforme | No liberado hasta procedimiento válido |
| T08 | Balance con cierre inconsistente | Alerta, datos crudos inalterados |
| T09 | Publicación de plano borrador | Bloqueada |
| T10 | Dashboard público consulta costos | Campos no incluidos en proyección |
| T11 | Mensaje ERP temporalmente fallido | Reintento y conciliación, sin duplicado |
| T12 | Solicitud de comando OT | No existe ruta de ejecución |
| T13 | Restauración de backup | Integridad verificada contra criterios aprobados |
| T14 | Cambio de rol durante sesión | Permiso revocado según política y auditado |

## 14. Listado maestro de infografías del ecosistema

### 14.1 Inventario existente — 27 PNG de gobernanza

Los nombres se conservan exactamente. Se verificó el contenido visual de las láminas MASTER y WMS; para las demás la asignación temática deriva del nombre y del inventario fuente. La presencia de archivo no acredita aprobación. Ubicación original: [software ecosistema Marketplace](https://chatgpt.com/library/d/6b1ff65a90088191960676af7c5c9d80). Las cinco imágenes consultadas directamente se identifican en el registro de fuentes. No se crean nuevas imágenes en esta revisión; se define su listado y alcance de producción.

| N.º | Archivo original | Tema | Estado |
| --- | --- | --- | --- |
| 1 | INF-ECO-FL-ACT-001_R00.png | Activos físicos | Existente; aprobación pendiente de verificar |
| 2 | INF-ECO-FL-BAL-001_R00.png | Balances metalúrgicos | Existente; aprobación pendiente de verificar |
| 3 | INF-ECO-FL-CAT-001_R00.png | Catálogo tecnológico | Existente; aprobación pendiente de verificar |
| 4 | INF-ECO-FL-CAT-E01-001_R00.png | Catálogo por etapa FL-E01 | Existente; aprobación pendiente de verificar |
| 5 | INF-ECO-FL-CAT-E02-001_R00.png | Catálogo por etapa FL-E02 | Existente; aprobación pendiente de verificar |
| 6 | INF-ECO-FL-CAT-E03-001_R00.png | Catálogo por etapa FL-E03 | Existente; aprobación pendiente de verificar |
| 7 | INF-ECO-FL-CAT-E04-001_R00.png | Catálogo por etapa FL-E04 | Existente; aprobación pendiente de verificar |
| 8 | INF-ECO-FL-CAT-E05-001_R00.png | Catálogo por etapa FL-E05 | Existente; aprobación pendiente de verificar |
| 9 | INF-ECO-FL-CAT-E06-001_R00.png | Catálogo por etapa FL-E06 | Existente; aprobación pendiente de verificar |
| 10 | INF-ECO-FL-CAT-E07-001_R00.png | Catálogo por etapa FL-E07 | Existente; aprobación pendiente de verificar |
| 11 | INF-ECO-FL-CAT-E08-001_R00.png | Catálogo por etapa FL-E08 | Existente; aprobación pendiente de verificar |
| 12 | INF-ECO-FL-CIF-001_R00.png | Cifras del ecosistema | Existente; aprobación pendiente de verificar |
| 13 | INF-ECO-FL-EPI-001_R00.png | Épicas, historias y tareas | Existente; aprobación pendiente de verificar |
| 14 | INF-ECO-FL-HOME-PLANTA-001_R00.png | Home gestión de planta | Existente; aprobación pendiente de verificar |
| 15 | INF-ECO-FL-HOME-PROD-001_R00.png | Home productos | Existente; aprobación pendiente de verificar |
| 16 | INF-ECO-FL-HOME-PROV-001_R00.png | Home proveedores | Existente; aprobación pendiente de verificar |
| 17 | INF-ECO-FL-HOME-TEC-001_R00.png | Home tecnologías | Existente; aprobación pendiente de verificar |
| 18 | INF-ECO-FL-HOME-WMS-001_R00.png | Home WMS | Existente; aprobación pendiente de verificar |
| 19 | INF-ECO-FL-INF-001_R00.png | Infografías técnicas | Existente; aprobación pendiente de verificar |
| 20 | INF-ECO-FL-LAB-001_R00.png | Muestreo y laboratorio | Existente; aprobación pendiente de verificar |
| 21 | INF-ECO-FL-MASTER-001_R00.png | Arquitectura maestra | Existente; aprobación pendiente de verificar |
| 22 | INF-ECO-FL-PL-001_R00.png | Planos | Existente; aprobación pendiente de verificar |
| 23 | INF-ECO-FL-USR-COM-001_R00.png | Perfil comprador | Existente; aprobación pendiente de verificar |
| 24 | INF-ECO-FL-USR-ING-001_R00.png | Perfil ingeniero | Existente; aprobación pendiente de verificar |
| 25 | INF-ECO-FL-USR-PROV-001_R00.png | Perfil proveedor | Existente; aprobación pendiente de verificar |
| 26 | INF-ECO-FL-USR-VIS-001_R00.png | Perfil visitante | Existente; aprobación pendiente de verificar |
| 27 | INF-ECO-FL-WMS-001_R00.png | Motor WMS | Existente; aprobación pendiente de verificar |

### 14.2 Listado propuesto de nuevas infografías de software

Este backlog gráfico complementa las 27 imágenes existentes, no las sustituye. Los códigos NEW son propuestos para evitar colisiones. Cada lámina deberá incluir título, código, revisión, fuente, fecha, alcance, leyenda, estado conceptual, propietario y datos no sensibles; publicar solo tras aprobación. Las láminas de dashboard mostrarán datos ficticios claramente rotulados o marcadores sin datos.

| Código INF-ECO-FL-NEW | Lámina requerida | Referencia | Contenido mínimo | Estado |
| --- | --- | --- | --- | --- |
| INF-ECO-FL-NEW-01-R00 | Mapa integral de los nueve motores | MOT-01…09 | Relaciones, dependencias y fronteras | Pendiente de diseño |
| INF-ECO-FL-NEW-02-R00 | Mapa del sitio público y privado | MOD-01…27 | Árbol de navegación, autenticación | Pendiente de diseño |
| INF-ECO-FL-NEW-03-R00 | Actores y permisos | ACTOR | 16 roles, alcance y separación | Pendiente de diseño |
| INF-ECO-FL-NEW-04-R00 | Ciclo RFQ–oferta–OC | MOT-01 | Estados, responsables y autorizaciones | Pendiente de diseño |
| INF-ECO-FL-NEW-05-R00 | Homologación de proveedores | MOD-05 | Candidato, evaluación, vigencia | Pendiente de diseño |
| INF-ECO-FL-NEW-06-R00 | Catálogo TAG–producto–SKU–EQ | MOD-03/04/10 | Identidades y cardinalidad | Pendiente de diseño |
| INF-ECO-FL-NEW-07-R00 | WMS entrada | MOD-16 | OC, ASN, recepción, inspección | Pendiente de diseño |
| INF-ECO-FL-NEW-08-R00 | WMS ubicación e inventario | MOD-17 | Jerarquía, lote, serie, saldo | Pendiente de diseño |
| INF-ECO-FL-NEW-09-R00 | WMS salida | MOD-18/19 | Reserva, picking, entrega, devolución | Pendiente de diseño |
| INF-ECO-FL-NEW-10-R00 | WMS control y reposición | MOD-20 | Conteo, ajuste y reposición | Pendiente de diseño |
| INF-ECO-FL-NEW-11-R00 | Dashboard público | D-PUB-01…04 | Cifras publicables y límites | Pendiente de diseño |
| INF-ECO-FL-NEW-12-R00 | Dashboard comprador y proveedor | D-PRI-01/02 | RFQ y pedidos propios | Pendiente de diseño |
| INF-ECO-FL-NEW-13-R00 | Dashboard dirección y finanzas | D-PRI-03/13 | KPI restringidos | Pendiente de diseño |
| INF-ECO-FL-NEW-14-R00 | Dashboard ingeniería y mantenimiento | D-PRI-04/11 | Cobertura documental y OT | Pendiente de diseño |
| INF-ECO-FL-NEW-15-R00 | Dashboard metalurgia y laboratorio | D-PRI-05/06 | BAL, LAB, calidad y corte | Pendiente de diseño |
| INF-ECO-FL-NEW-16-R00 | Dashboard compras | D-PRI-07 | RFQ, OC y excepciones | Pendiente de diseño |
| INF-ECO-FL-NEW-17-R00 | Dashboard WMS | D-PRI-08/09/10 | Entrada, salida, control | Pendiente de diseño |
| INF-ECO-FL-NEW-18-R00 | Dashboard HSE, gobernanza y TI | D-PRI-12/14/15 | Alertas y auditoría | Pendiente de diseño |
| INF-ECO-FL-NEW-19-R00 | Modelo de datos lógico | MOT-04/08 | Entidades y claves | Pendiente de diseño |
| INF-ECO-FL-NEW-20-R00 | Integración ERP/EAM/LIMS/OT | MOT-08 | Autoridad y pasarela solo lectura | Pendiente de diseño |
| INF-ECO-FL-NEW-21-R00 | Gobernanza y ciclo documental | MOT-04 | Revisión, aprobación, publicación | Pendiente de diseño |
| INF-ECO-FL-NEW-22-R00 | Ciberseguridad y segregación | MOT-09 | RBAC/ABAC, MFA, IT/OT | Pendiente de diseño |
| INF-ECO-FL-NEW-23-R00 | Backlog y roadmap P0–P3 | EP01…12 | Dependencias y aceptación | Pendiente de diseño |
| INF-ECO-FL-NEW-24-R00 | Trazabilidad extremo a extremo | MOT-01…08 | TAG a EQ y evidencia | Pendiente de diseño |

Balance del catálogo gráfico: 27 archivos existentes + 24 nuevos requerimientos = 51 entradas del inventario ampliado del ecosistema. Los 79 títulos técnicos INF de ingeniería constituyen otro registro; no se suman como imágenes realizadas. Las 24 nuevas láminas no han sido generadas.

## 15. Gobierno de desarrollo, fuentes y decisiones

### 15.1 Control de cambios

Propietario funcional propuesto: dirección de planta; custodio: gestión documental; responsables de validación: ingeniería, compras, almacén, calidad, metalurgia, laboratorio, TI y HSE según alcance. Cada cambio registra solicitud, impacto, evidencia, revisión, responsable, aprobación y fecha efectiva. Se conserva R00 como línea base. La aprobación de un documento no equivale a autorización de implementación ni compra.

### 15.2 Fuentes consultadas

Las fuentes se recuperaron del Lago de datos y la carpeta de gobernanza. Las huellas SHA-256 corresponden a los bytes consultados, no a certificación de origen. No se ha hecho investigación web externa ni evaluación contractual de proveedores tecnológicos, pues la especificación está regida por el material interno.

| Archivo consultado | SHA-256 |
| --- | --- |
| BAL-LAB-FL-MASTER-001-R00.md | 2d6f71d35fd7991feb93a09170685a6652dcadff6937d55160cf9879154be08f |
| GDD-FL-MASTER-001-R00.md | e55a1041790eb9d081363d4a352e5d7713a018a71f59b9db3cfa46710e1001e0 |
| INF-ECO-FL-EPI-001_R00.png | f3c41bfbe505d45e940a3b26256d4030d4e55d5d97cae3277e55e0a9da7de0cf |
| INF-ECO-FL-HOME-PLANTA-001_R00.png | 22b85632a42934449315f1403b12877b5d629d9378782db49bd8998ca8870b4b |
| INF-ECO-FL-HOME-WMS-001_R00.png | 8941fb16e15aee7d155a787fdc99903f561775653a09415f2228055f3e2456d6 |
| INF-ECO-FL-MASTER-001_R00.png | 00e49eda8c3af09ad9bcd85d9273ffefba9205e53c417c48786eeea8977bf071 |
| INF-ECO-FL-WMS-001_R00.png | 509c75f32987b90468751bf84dd0c46b910099f95c4137c23336c2d88c7605bd |
| INF-FL-MASTER-001-R00.md | 913d5e9952e03cef39db3728b20193c4f1638f6d6317610fe415ffc09eda3521 |
| PROV-FL-MASTER-001-R00.md | 4396902a77a321130254f588fb0c244152accf439662a606e1dfb23298f769e6 |
| TEC-ECO-FL-MASTER-001-R00.md | a4d3e975e6492ad622b3d3947c2df9228cea92649b84f608fe45c6a9ab636243 |

### 15.3 Repositorios de referencia

- [Tecnologías del ecosistema](https://chatgpt.com/library/d/6b2055e6c78881918db10b32c80743d3)
- [Gemelos digitales documentales](https://chatgpt.com/library/d/6b2054ed45fc81919021042d824c9bde)
- [Activos físicos](https://chatgpt.com/library/d/6b2053d2dba0819186babe50c0ac0b2e)
- [Infografías](https://chatgpt.com/library/d/6b20545b76dc81918c053bd904652569)
- [Planos](https://chatgpt.com/library/d/6b2056d8e4f88191a0aab1a159a012c9)
- [Fichas técnicas](https://chatgpt.com/library/d/6b20576bc46c819180608f92f99dd02e)
- [BAL/LAB](https://chatgpt.com/library/d/6b2057ebe45881919ed3d6fbe74b4cbb)
- [Proveedores](https://chatgpt.com/library/d/6b2058aa8d7c8191b56763dd6119f523)

### 15.4 Decisiones y brechas

Se propone separar nueve motores lógicos y 27 módulos, 16 roles, 19 dashboards y 24 nuevas láminas. No se fija marca de software, proveedor cloud, versión, licencia, presupuesto, cronograma contractual, moneda, pasarela de pago o arquitectura final sin evaluación. No se ha desarrollado código ejecutable, pantallas funcionales, infraestructura, integración OT ni datos operacionales. Deben acordarse autoridad ERP, políticas de publicación, clasificación de datos, SLA, requisitos legales locales, pruebas con usuarios y criterios de aceptación final. Las 13 empresas proveedoras son candidatas, no homologadas.

## 16. Anexos de trazabilidad

### 16.1 Inventario industrial original consolidado

#### Tecnología y etapas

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

### 16.2 Catálogo de 50 capacidades digitales heredado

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

### 16.3 Validación documental

Se validó la existencia de 27 nombres únicos de infografías del Marketplace en el inventario fuente. Se mantuvo la distribución de 8 etapas y 39 TAG. Las nueve familias de motor, 27 módulos, 16 roles, cuatro dashboards públicos y 15 privados, 20 KPI, 12 transacciones WMS y 24 láminas propuestas se han enumerado explícitamente. No se han validado en un entorno de software. Las tablas de permisos son requerimientos de diseño, no políticas desplegadas. La revisión técnica y la aprobación de la gobernanza permanecen pendientes.

**Fin del documento — SW-ECO-FL-MASTER-001-R00.**
