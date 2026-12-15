---
codigo: MKT-FL-MOD-MASTER-001-R00
revision: R00
fecha: 2026-12-15
tecnologia: FL/T08
estado: especificacion_propuesta
documento_padre: SW-ECO-FL-MASTER-001-R00
---
# OroTech Marketplace rector — especificación de 15 módulos funcionales

## 1. Alcance y gobernanza

Instancia de Flotación aurífera, 500 t/d de sólidos secos de referencia, ocho etapas, 39 TAG funcionales, 48 gemelos documentales y 333 registros ACT/INF/PL/BAL/LAB. No implica equipos instalados ni operación real. Los 15 módulos son una capa de experiencia y negocio sobre los 27 módulos internos y nueve motores de la especificación rectora; no los sustituyen ni renumeran. Los códigos MKT-FL-M01–M15 se proponen en esta revisión.

[Gobernanza](https://chatgpt.com/library/d/6b1af98d41308191b4b5d4a87972fd37) · [Lago de datos](https://chatgpt.com/library/d/6b205176d07c819184f66e5eada81aa6) · [Software rector](https://chatgpt.com/library/d/6b2059ac36dc8191b1c3d0756979ab68)

## 2. Índice y matriz de correspondencia

| Código | Módulo | Rutas propuestas | MOD-FL de origen | Épica |
|---|---|---|---|---|
| MKT-FL-M01 | Home y landing | `/` | 03,04,05,23 | EP02/EP03 |
| MKT-FL-M02 | Catálogo de servicios y productos | `/productos; /servicios` | 03,04,05,07 | EP02/EP03 |
| MKT-FL-M03 | Búsqueda / filtros / comparador | `/buscar; /comparar` | 03,04,08 | EP02/EP04 |
| MKT-FL-M04 | Fichas públicas | `/productos/{slug}; /servicios/{slug}; /tecnologias/flotacion/{etapa}/{tag}` | 03,04,11 | EP02/EP05 |
| MKT-FL-M05 | Carrito multivendedor | `/app/carrito` | 06,09,17 | EP04/EP10 |
| MKT-FL-M06 | RFQ / cotización | `/app/compras/rfq; /app/proveedor/rfq` | 06,07,08,26 | EP04/EP05 |
| MKT-FL-M07 | Checkout y órdenes | `/app/checkout; /app/compras/ordenes` | 09,22,25,26 | EP04/EP11 |
| MKT-FL-M08 | Seguimiento y notificaciones | `/app/seguimiento; /app/notificaciones` | 09,16,25,26 | EP04/EP08/EP11 |
| MKT-FL-M09 | Perfiles públicos | `/proveedores/{slug}; /organizaciones/{slug}` | 05,07,01 | EP03/EP01 |
| MKT-FL-M10 | Dashboards privados | `/app/dashboard` | 06,07,23,24,25 | EP05–EP12 |
| MKT-FL-M11 | Mensajería y soporte | `/app/mensajes; /app/soporte` | 06,07,26,27 | EP04/EP12 |
| MKT-FL-M12 | Gestión de contenidos y noticias | `/noticias; /app/admin/contenidos` | 01,11,23,27 | EP01/EP02 |
| MKT-FL-M13 | Reputación / reseñas | `/productos/{slug}/resenas; /app/resenas` | 05,06,07,27 | EP03/EP04 |
| MKT-FL-M14 | Administración de organizaciones y usuarios | `/app/admin/organizaciones; /app/admin/usuarios` | 01,02,27 | EP01/EP12 |
| MKT-FL-M15 | Reportes y panel ejecutivo | `/app/reportes; /app/direccion` | 22,24,25,27 | EP11/EP12 |

## 3. Desarrollo funcional por módulo

### MKT-FL-M01 — Home y landing

**Objetivo:** Presentar la propuesta de valor por tecnología y orientar a cada actor hacia su flujo.

**Ruta propuesta:** `/`. **Actores:** VIS, COM, PRO. **Trazabilidad:** MOD-FL 03,04,05,23; EP02/EP03.

**Pantallas y funciones:** Hero FL/T08; menú; buscador; tarjetas de ocho etapas; CTA explorar, cotizar y registrarse; acceso Mi planta; biblioteca; noticias aprobadas.

**Entidades:** Contenido publicado, tecnología, etapa, métricas documentales, campaña.

**Flujo:** Custodio prepara → responsable revisa → publicación programada → retirada o sustitución.

**Reglas de negocio y control:** No exponer stock, costos, leyes de operación ni documentos privados; los CTA privados exigen autenticación.

**CA-M01-01 — aceptación:** Visitante abre FL y navega a sus ocho etapas; un borrador no aparece ni por URL directa.

**Indicadores:** Visitas únicas; clics CTA / sesiones elegibles; solicitudes iniciadas.

**Historia US-M01-01:** Como actor autorizado (VIS, COM, PRO), necesito presentar la propuesta de valor por tecnología y orientar a cada actor hacia su flujo para completar el proceso con evidencia y permisos verificables.

**Tareas propuestas:** TK-M01-01 diseñar pantallas y estados; TK-M01-02 implementar dominio/API y permisos; TK-M01-03 integrar fuentes y eventos; TK-M01-04 pruebas funcionales, aislamiento y auditoría.

### MKT-FL-M02 — Catálogo de servicios y productos

**Objetivo:** Relacionar bienes y servicios industriales con etapa, TAG y especificaciones.

**Ruta propuesta:** `/productos; /servicios`. **Actores:** VIS, COM, PRO, DOC. **Trazabilidad:** MOD-FL 03,04,05,07; EP02/EP03.

**Pantallas y funciones:** Árbol tecnológico; productos; servicios EPC/EPCM, laboratorio, mantenimiento; alta proveedor; revisión; detalle de variantes.

**Entidades:** Producto, servicio, proveedor, categoría, TAG, FT revisión, unidad, modalidad de venta.

**Flujo:** Proveedor crea borrador → revisión técnica/comercial → publicación → suspensión.

**Reglas de negocio y control:** Separar TAG funcional, SKU comercial y unidad EQ instalada; un servicio no requiere SKU físico; no afirmar compatibilidad sin evidencia.

**CA-M02-01 — aceptación:** Producto publicado aparece filtrado por etapa y TAG; un candidato no aparece como homologado.

**Indicadores:** Cobertura TAG con publicaciones; publicaciones vigentes; fichas completas.

**Historia US-M02-01:** Como actor autorizado (VIS, COM, PRO, DOC), necesito relacionar bienes y servicios industriales con etapa, TAG y especificaciones para completar el proceso con evidencia y permisos verificables.

**Tareas propuestas:** TK-M02-01 diseñar pantallas y estados; TK-M02-02 implementar dominio/API y permisos; TK-M02-03 integrar fuentes y eventos; TK-M02-04 pruebas funcionales, aislamiento y auditoría.

### MKT-FL-M03 — Búsqueda / filtros / comparador

**Objetivo:** Encontrar alternativas comparables sin perder contexto de ingeniería.

**Ruta propuesta:** `/buscar; /comparar`. **Actores:** VIS, COM, ING, CPR. **Trazabilidad:** MOD-FL 03,04,08; EP02/EP04.

**Pantallas y funciones:** Búsqueda por texto, TAG, FT, categoría, proveedor, región declarada; filtros facetados; comparación de hasta cuatro alternativas (propuesta).

**Entidades:** Índice de búsqueda, atributos tipados, unidad SI, revisión FT, evidencia, precio visible autorizado.

**Flujo:** Consulta → filtros → selección → matriz normalizada → exportación autorizada o RFQ.

**Reglas de negocio y control:** No indexar datos privados en índice público; distinguir no informado de cero; comparar igual base técnica y moneda; no mezclar ofertas confidenciales.

**CA-M03-01 — aceptación:** Consulta FL-E05 devuelve candidatos publicados; un documento revocado deja de ser accesible; atributo ausente se marca N/D.

**Indicadores:** Búsquedas sin resultado; uso de filtros; comparaciones a RFQ.

**Historia US-M03-01:** Como actor autorizado (VIS, COM, ING, CPR), necesito encontrar alternativas comparables sin perder contexto de ingeniería para completar el proceso con evidencia y permisos verificables.

**Tareas propuestas:** TK-M03-01 diseñar pantallas y estados; TK-M03-02 implementar dominio/API y permisos; TK-M03-03 integrar fuentes y eventos; TK-M03-04 pruebas funcionales, aislamiento y auditoría.

### MKT-FL-M04 — Fichas públicas

**Objetivo:** Ofrecer detalle técnico comercial auditable y publicable.

**Ruta propuesta:** `/productos/{slug}; /servicios/{slug}; /tecnologias/flotacion/{etapa}/{tag}`. **Actores:** VIS, COM, PRO, DOC. **Trazabilidad:** MOD-FL 03,04,11; EP02/EP05.

**Pantallas y funciones:** Galería, descripción, fabricante declarado, alcance, atributos, ficha resumida, compatibilidad, condiciones, CTA cotizar/comprar.

**Entidades:** Publicación, revisión, adjunto público, atributos, certificación verificada, referencias.

**Flujo:** Seleccionar versión aprobada → redactar datos sensibles → publicar proyección → revisar vigencia.

**Reglas de negocio y control:** No publicar FT/GA internos sin aprobación; precios opcionales con moneda, impuestos y vigencia; certificaciones no verificadas claramente señaladas.

**CA-M04-01 — aceptación:** La ficha pública muestra revisión publicada; URL de adjunto privado devuelve denegación; dato faltante no se inventa.

**Indicadores:** Fichas vigentes; campos completos; clics RFQ por ficha.

**Historia US-M04-01:** Como actor autorizado (VIS, COM, PRO, DOC), necesito ofrecer detalle técnico comercial auditable y publicable para completar el proceso con evidencia y permisos verificables.

**Tareas propuestas:** TK-M04-01 diseñar pantallas y estados; TK-M04-02 implementar dominio/API y permisos; TK-M04-03 integrar fuentes y eventos; TK-M04-04 pruebas funcionales, aislamiento y auditoría.

### MKT-FL-M05 — Carrito multivendedor

**Objetivo:** Agrupar necesidades de compra y dividirlas por vendedor y modalidad.

**Ruta propuesta:** `/app/carrito`. **Actores:** COM, CPR. **Trazabilidad:** MOD-FL 06,09,17; EP04/EP10.

**Pantallas y funciones:** Carrito por organización/planta; edición de cantidades; agrupación proveedor; líneas de compra directa o RFQ; estimaciones y avisos.

**Entidades:** Cart, CartLine, SellerGroup, precio snapshot, moneda, cantidad, unidad, FT, centro de costo.

**Flujo:** Añadir → validar publicación y cantidad → agrupar → derivar RFQ o checkout → confirmar.

**Reglas de negocio y control:** Carrito no reserva inventario WMS; precio estimado no es compromiso; sin precio firme obliga RFQ; no mezclar monedas en total sin tipo de cambio documentado.

**CA-M05-01 — aceptación:** Dos vendedores generan dos grupos; cambio de precio requiere reconfirmación; línea suspendida impide continuar.

**Indicadores:** Carritos activos; abandono por cohorte; líneas redirigidas a RFQ.

**Historia US-M05-01:** Como actor autorizado (COM, CPR), necesito agrupar necesidades de compra y dividirlas por vendedor y modalidad para completar el proceso con evidencia y permisos verificables.

**Tareas propuestas:** TK-M05-01 diseñar pantallas y estados; TK-M05-02 implementar dominio/API y permisos; TK-M05-03 integrar fuentes y eventos; TK-M05-04 pruebas funcionales, aislamiento y auditoría.

### MKT-FL-M06 — RFQ / cotización

**Objetivo:** Solicitar y evaluar ofertas técnicas/comerciales comparables.

**Ruta propuesta:** `/app/compras/rfq; /app/proveedor/rfq`. **Actores:** COM, CPR, ING, PRO, FIN, DIR. **Trazabilidad:** MOD-FL 06,07,08,26; EP04/EP05.

**Pantallas y funciones:** Asistente RFQ; selección TAG/FT; cantidades; adjuntos privados; invitados; ofertas versionadas; dictamen; adjudicación parcial o total.

**Entidades:** RFQ, línea, invitación, oferta, revisión, criterio, evaluación, decisión.

**Flujo:** Borrador → revisión → emitida → ofertas → evaluación → adjudicada/desierta/cancelada.

**Reglas de negocio y control:** Congelar FT y criterios al emitir; ofertas aisladas por proveedor; cambios por adenda; registrar conflicto de interés; aprobación técnica y financiera separadas.

**CA-M06-01 — aceptación:** Proveedor A no lee oferta B; una oferta vencida no se adjudica sin renovación; adjudicación parcial no excede demanda.

**Indicadores:** Conversión RFQ; tiempo de decisión; ofertas válidas por RFQ.

**Historia US-M06-01:** Como actor autorizado (COM, CPR, ING, PRO, FIN, DIR), necesito solicitar y evaluar ofertas técnicas/comerciales comparables para completar el proceso con evidencia y permisos verificables.

**Tareas propuestas:** TK-M06-01 diseñar pantallas y estados; TK-M06-02 implementar dominio/API y permisos; TK-M06-03 integrar fuentes y eventos; TK-M06-04 pruebas funcionales, aislamiento y auditoría.

### MKT-FL-M07 — Checkout y órdenes

**Objetivo:** Convertir selección aprobada en órdenes trazables por vendedor.

**Ruta propuesta:** `/app/checkout; /app/compras/ordenes`. **Actores:** COM, CPR, FIN, DIR, PRO. **Trazabilidad:** MOD-FL 09,22,25,26; EP04/EP11.

**Pantallas y funciones:** Resumen por grupo, dirección autorizada, condiciones de entrega, impuestos, presupuesto, aprobación, OC, cancelaciones.

**Entidades:** Checkout, snapshot, solicitud OC, OC ERP, líneas, aprobación, condición de pago, entrega.

**Flujo:** Validación → aprobación → solicitud ERP → acuse OC → envío proveedor → recepción parcial/total → cierre.

**Reglas de negocio y control:** Idempotencia por intento; ERP autoridad de OC y contabilidad; no capturar tarjetas ni fondos en MVP; fallo de ERP conserva pendiente sin afirmar emisión.

**CA-M07-01 — aceptación:** Reintento no duplica OC; falta presupuesto bloquea; dos vendedores generan solicitudes separadas y estados independientes.

**Indicadores:** Órdenes emitidas; fallos de integración; tiempo aprobación–OC.

**Historia US-M07-01:** Como actor autorizado (COM, CPR, FIN, DIR, PRO), necesito convertir selección aprobada en órdenes trazables por vendedor para completar el proceso con evidencia y permisos verificables.

**Tareas propuestas:** TK-M07-01 diseñar pantallas y estados; TK-M07-02 implementar dominio/API y permisos; TK-M07-03 integrar fuentes y eventos; TK-M07-04 pruebas funcionales, aislamiento y auditoría.

### MKT-FL-M08 — Seguimiento y notificaciones

**Objetivo:** Mostrar el estado verificable de cada pedido y entrega.

**Ruta propuesta:** `/app/seguimiento; /app/notificaciones`. **Actores:** COM, PRO, CPR, ALM, CAL. **Trazabilidad:** MOD-FL 09,16,25,26; EP04/EP08/EP11.

**Pantallas y funciones:** Timeline, ASN, entregas parciales, incidencias, alertas, preferencias, centro de notificaciones.

**Entidades:** Evento, OC, ASN, recepción, inspección, estado, destinatario, acuse.

**Flujo:** OC emitida → confirmada → despacho → recepción → cuarentena/liberación → cierre.

**Reglas de negocio y control:** Separar declaración de proveedor de recepción confirmada; notificaciones sin adjuntos sensibles; deduplicación, reintentos y registro de entrega.

**CA-M08-01 — aceptación:** ASN no incrementa stock; recepción parcial no cierra OC; evento duplicado no duplica aviso ni movimiento.

**Indicadores:** OTIF; tiempo recepción–liberación; eventos sin acuse.

**Historia US-M08-01:** Como actor autorizado (COM, PRO, CPR, ALM, CAL), necesito mostrar el estado verificable de cada pedido y entrega para completar el proceso con evidencia y permisos verificables.

**Tareas propuestas:** TK-M08-01 diseñar pantallas y estados; TK-M08-02 implementar dominio/API y permisos; TK-M08-03 integrar fuentes y eventos; TK-M08-04 pruebas funcionales, aislamiento y auditoría.

### MKT-FL-M09 — Perfiles públicos

**Objetivo:** Presentar identidad comercial y capacidades verificables con alcance limitado.

**Ruta propuesta:** `/proveedores/{slug}; /organizaciones/{slug}`. **Actores:** VIS, PRO, DOC, CPR. **Trazabilidad:** MOD-FL 05,07,01; EP03/EP01.

**Pantallas y funciones:** Perfil, logotipo autorizado, especialidades, catálogo, regiones atendidas declaradas, contacto mediante formulario, insignias de verificación.

**Entidades:** Organización, publicación, alcance de homologación, consentimiento, evidencia, vigencia.

**Flujo:** Borrador → revisión de identidad → aprobación editorial → publicación → suspensión.

**Reglas de negocio y control:** No publicar información personal ni precios privados; distinguir identidad verificada, candidato y homologación por alcance/vigencia.

**CA-M09-01 — aceptación:** Perfil suspendido deja de admitir nuevos contactos comerciales; homologación vencida no se muestra vigente.

**Indicadores:** Perfiles publicados; evidencias vigentes; contactos válidos.

**Historia US-M09-01:** Como actor autorizado (VIS, PRO, DOC, CPR), necesito presentar identidad comercial y capacidades verificables con alcance limitado para completar el proceso con evidencia y permisos verificables.

**Tareas propuestas:** TK-M09-01 diseñar pantallas y estados; TK-M09-02 implementar dominio/API y permisos; TK-M09-03 integrar fuentes y eventos; TK-M09-04 pruebas funcionales, aislamiento y auditoría.

### MKT-FL-M10 — Dashboards privados

**Objetivo:** Dar a cada actor una vista contextual de su actividad y planta autorizada.

**Ruta propuesta:** `/app/dashboard`. **Actores:** COM, PRO, DIR, ING, MET, LAB, CPR, ALM, MNT, HSE, FIN, DOC, AUD, ADM, CAL. **Trazabilidad:** MOD-FL 06,07,23,24,25; EP05–EP12.

**Pantallas y funciones:** Selector organización/planta, período, KPI, tareas, alertas, drill-down, exportación autorizada.

**Entidades:** KPI, dimensión, fuente, fecha corte, calidad, permiso, alerta.

**Flujo:** Identidad → contexto autorizado → consulta agregada → detalle permitido → exportación auditada.

**Reglas de negocio y control:** No sustituir datos ausentes por cero; no mostrar otras plantas ni ofertas ajenas; OT lectura segregada; KPI con fórmula y fecha.

**CA-M10-01 — aceptación:** Comprador ve solo pedidos propios; auditor puede leer evidencia autorizada sin modificar; denominador cero muestra N/D.

**Indicadores:** Uso por perfil; frescura de KPI; tareas vencidas.

**Historia US-M10-01:** Como actor autorizado (COM, PRO, DIR, ING, MET, LAB, CPR, ALM, MNT, HSE, FIN, DOC, AUD, ADM, CAL), necesito dar a cada actor una vista contextual de su actividad y planta autorizada para completar el proceso con evidencia y permisos verificables.

**Tareas propuestas:** TK-M10-01 diseñar pantallas y estados; TK-M10-02 implementar dominio/API y permisos; TK-M10-03 integrar fuentes y eventos; TK-M10-04 pruebas funcionales, aislamiento y auditoría.

### MKT-FL-M11 — Mensajería y soporte

**Objetivo:** Centralizar comunicaciones vinculadas a transacciones y atención.

**Ruta propuesta:** `/app/mensajes; /app/soporte`. **Actores:** COM, PRO, CPR, ADM, DOC. **Trazabilidad:** MOD-FL 06,07,26,27; EP04/EP12.

**Pantallas y funciones:** Bandeja, hilos RFQ/OC, adjuntos, tickets, categorías, SLA propuesto, escalamiento.

**Entidades:** Conversación, participante, mensaje, adjunto, ticket, prioridad, estado.

**Flujo:** Abrir hilo/ticket → asignar → responder → resolver → cerrar/reabrir.

**Reglas de negocio y control:** Participantes explícitos; análisis de adjuntos; no compartir ofertas competidoras; aclaración que cambia RFQ requiere adenda formal.

**CA-M11-01 — aceptación:** Usuario ajeno al hilo recibe denegación; adjunto en cuarentena no se descarga; cierre registra resolución.

**Indicadores:** Tiempo primera respuesta; tickets pendientes; resolución por categoría.

**Historia US-M11-01:** Como actor autorizado (COM, PRO, CPR, ADM, DOC), necesito centralizar comunicaciones vinculadas a transacciones y atención para completar el proceso con evidencia y permisos verificables.

**Tareas propuestas:** TK-M11-01 diseñar pantallas y estados; TK-M11-02 implementar dominio/API y permisos; TK-M11-03 integrar fuentes y eventos; TK-M11-04 pruebas funcionales, aislamiento y auditoría.

### MKT-FL-M12 — Gestión de contenidos y noticias

**Objetivo:** Administrar contenido institucional, formación y biblioteca pública.

**Ruta propuesta:** `/noticias; /app/admin/contenidos`. **Actores:** VIS, DOC, ADM. **Trazabilidad:** MOD-FL 01,11,23,27; EP01/EP02.

**Pantallas y funciones:** Editor, categorías, biblioteca INF, vista previa, calendario, versiones, traducciones opcionales.

**Entidades:** Contenido, autor, versión, clasificación, medios, aprobación, publicación.

**Flujo:** Borrador → revisión editorial/técnica → programado → publicado → archivado.

**Reglas de negocio y control:** Sanitizar HTML; derechos de imagen y atribución; publicación no modifica original de gobernanza; retirar sin perder historial.

**CA-M12-01 — aceptación:** Noticia programada no aparece antes de fecha; rollback crea nueva revisión; archivo privado no se incluye.

**Indicadores:** Publicaciones vigentes; contenido vencido; errores editoriales.

**Historia US-M12-01:** Como actor autorizado (VIS, DOC, ADM), necesito administrar contenido institucional, formación y biblioteca pública para completar el proceso con evidencia y permisos verificables.

**Tareas propuestas:** TK-M12-01 diseñar pantallas y estados; TK-M12-02 implementar dominio/API y permisos; TK-M12-03 integrar fuentes y eventos; TK-M12-04 pruebas funcionales, aislamiento y auditoría.

### MKT-FL-M13 — Reputación / reseñas

**Objetivo:** Registrar experiencia comercial verificable sin confundirla con aprobación técnica.

**Ruta propuesta:** `/productos/{slug}/resenas; /app/resenas`. **Actores:** COM, PRO, CPR, DOC. **Trazabilidad:** MOD-FL 05,06,07,27; EP03/EP04.

**Pantallas y funciones:** Valoración, comentario, vínculo transacción, moderación, respuesta proveedor, denuncia y apelación.

**Entidades:** Review, orden elegible, autor, escala, moderación, respuesta, historial.

**Flujo:** Entrega elegible → reseña → moderación → publicación/rechazo → apelación.

**Reglas de negocio y control:** Una reseña por línea/autor elegible (propuesta); no divulgar precios/planos/confidenciales; proveedor no elimina críticas; detectar conflicto e incentivos.

**CA-M13-01 — aceptación:** Reseña sin transacción no recibe sello verificado; proveedor no puede editar reseña ajena; media indica n y período.

**Indicadores:** Reseñas verificadas; denuncias; tiempo de moderación.

**Historia US-M13-01:** Como actor autorizado (COM, PRO, CPR, DOC), necesito registrar experiencia comercial verificable sin confundirla con aprobación técnica para completar el proceso con evidencia y permisos verificables.

**Tareas propuestas:** TK-M13-01 diseñar pantallas y estados; TK-M13-02 implementar dominio/API y permisos; TK-M13-03 integrar fuentes y eventos; TK-M13-04 pruebas funcionales, aislamiento y auditoría.

### MKT-FL-M14 — Administración de organizaciones y usuarios

**Objetivo:** Gestionar identidad, pertenencias, permisos y delegaciones.

**Ruta propuesta:** `/app/admin/organizaciones; /app/admin/usuarios`. **Actores:** ADM, DIR, DOC, AUD. **Trazabilidad:** MOD-FL 01,02,27; EP01/EP12.

**Pantallas y funciones:** Alta organización, invitaciones, plantas, roles, matriz permisos, MFA, revocación, auditoría.

**Entidades:** Organization, User, Membership, Role, Policy, Delegation, AuditEvent.

**Flujo:** Invitación → verificación → asignación rol → aprobación → activación → revocación.

**Reglas de negocio y control:** RBAC + ABAC por organización/planta/objeto; mínimo privilegio; no autoaprobación; revocación de sesiones; administrador TI no adjudica por rol técnico.

**CA-M14-01 — aceptación:** Usuario de A no accede a B por ID; rol revocado pierde acceso; asignación privilegiada queda auditada.

**Indicadores:** Cuentas privilegiadas; revisiones de acceso; revocaciones pendientes.

**Historia US-M14-01:** Como actor autorizado (ADM, DIR, DOC, AUD), necesito gestionar identidad, pertenencias, permisos y delegaciones para completar el proceso con evidencia y permisos verificables.

**Tareas propuestas:** TK-M14-01 diseñar pantallas y estados; TK-M14-02 implementar dominio/API y permisos; TK-M14-03 integrar fuentes y eventos; TK-M14-04 pruebas funcionales, aislamiento y auditoría.

### MKT-FL-M15 — Reportes y panel ejecutivo

**Objetivo:** Consolidar desempeño comercial, industrial y documental para decisión.

**Ruta propuesta:** `/app/reportes; /app/direccion`. **Actores:** DIR, FIN, AUD, ING, CPR. **Trazabilidad:** MOD-FL 22,24,25,27; EP11/EP12.

**Pantallas y funciones:** Resumen ejecutivo, tendencias, excepciones, comparativos por etapa/planta autorizada, exportación y programación.

**Entidades:** KPI snapshot, reporte, corte, dimensión, origen, calidad, autorización.

**Flujo:** Elegir período → validar fuentes → calcular → revisar → publicar privado/exportar → conservar versión.

**Reglas de negocio y control:** ERP autoridad financiera; WMS autoridad física; LIMS resultados liberados; no mezclar períodos; exportación con clasificación; no reportar datos sintéticos como reales.

**CA-M15-01 — aceptación:** Reporte reconcilia totales con fuentes; no calcula KPI con denominador cero; exportación oculta dimensiones no autorizadas.

**Indicadores:** Cobertura documental; recuperación Au validada; OTIF; costos y desviaciones.

**Historia US-M15-01:** Como actor autorizado (DIR, FIN, AUD, ING, CPR), necesito consolidar desempeño comercial, industrial y documental para decisión para completar el proceso con evidencia y permisos verificables.

**Tareas propuestas:** TK-M15-01 diseñar pantallas y estados; TK-M15-02 implementar dominio/API y permisos; TK-M15-03 integrar fuentes y eventos; TK-M15-04 pruebas funcionales, aislamiento y auditoría.

## 4. Flujo rector multivendedor

```mermaid
flowchart TD
 H[Home y búsqueda] --> F[Ficha pública]
 F --> C[Carrito multivendedor]
 C --> Q{Precio firme y compra permitida?}
 Q -->|No| R[RFQ por vendedor y especificación]
 Q -->|Sí| A[Checkout]
 R --> D[Dictamen y adjudicación]
 D --> A
 A --> V[Aprobaciones técnicas y financieras]
 V --> ERP[OC formal ERP por vendedor]
 ERP --> ASN[Confirmación y aviso despacho]
 ASN --> WMS[Recepción WMS y calidad]
 WMS --> INV[Inventario liberado]
 INV --> OT[Entrega a mantenimiento o instalación]
 OT --> GDD[EQ y GDD documental]
 WMS --> BI[Dashboard y reportes]
 ERP --> BI
```

### 4.1 Invariantes de compra

La solicitud original puede agrupar varios vendedores; cada OC tiene un proveedor legal, moneda y condiciones propias. La adjudicación puede ser parcial por línea; la suma adjudicada no supera la cantidad autorizada. El importe incluye precio × cantidad, descuentos, impuestos y transporte aplicables con precisión decimal y reglas ERP. No sumar monedas distintas sin conversión autorizada. Una orden no se considera emitida hasta acuse persistido del ERP. No se procesa pago directo en R00. El WMS no recibe servicios como existencias físicas: el conformado de servicio se documenta por acta y ERP.

### 4.2 Estados y excepciones

| Objeto | Estados | Excepción y recuperación |
|---|---|---|
| Carrito | Abierto → validado → convertido / abandonado | Revalidar vigencia, precio y cantidades |
| RFQ | Borrador → revisión → emitida → evaluación → adjudicada / desierta / cancelada | Adenda versionada, notificar invitados |
| Checkout | Borrador → aprobación → pendiente ERP → confirmado / rechazado | Reintentar con misma clave idempotente |
| OC | Emitida → confirmada → parcial → recibida → cerrada / cancelada | Discrepancias y devoluciones auditadas |
| Recepción | Registrada → inspección → liberada / rechazada | Cuarentena no disponible |
| Ticket | Abierto → asignado → resuelto → cerrado / reabierto | Escalar sin modificar evidencia original |
| Reseña | Borrador → moderación → publicada / rechazada | Apelación con historial |

## 5. Contratos API iniciales

Rutas candidatas, no endpoints desplegados. Todas las escrituras validan identidad, ámbito, revisión y estado; las operaciones transaccionales usan idempotencia y control de concurrencia. Los errores distinguen 400 validación, 401 identidad, 403 permiso, 404 recurso no visible, 409 conflicto y 503 dependencia temporal.

| Método y ruta | Función | Evento o resultado |
|---|---|---|
| `GET /api/public/catalog` | Consultar proyección aprobada | Listado paginado |
| `GET /api/public/search` | Buscar y filtrar | Facetas autorizadas |
| `POST /api/compare` | Comparar referencias | Matriz normalizada |
| `POST /api/carts/{id}/lines` | Añadir línea | CartLineAdded |
| `POST /api/rfqs/{id}/issue` | Emitir RFQ | RfqIssued |
| `POST /api/rfqs/{id}/offers` | Presentar oferta propia | OfferSubmitted |
| `POST /api/rfqs/{id}/awards` | Registrar adjudicación | AwardApproved |
| `POST /api/checkouts` | Solicitar OC | PurchaseRequested |
| `POST /api/integrations/erp/ack` | Registrar acuse autenticado | PurchaseOrderIssued |
| `GET /api/orders/{id}/timeline` | Seguimiento autorizado | Eventos por orden |
| `POST /api/wms/receipts` | Recepción física | ReceiptRegistered |
| `POST /api/messages` | Mensaje en hilo autorizado | MessageCreated |
| `POST /api/reviews` | Reseña elegible | ReviewSubmitted |
| `POST /api/content/{id}/publish` | Publicación autorizada | ContentPublished |
| `POST /api/memberships` | Asignar pertenencia aprobada | MembershipChanged |
| `GET /api/dashboard/{role}` | Consultar KPI autorizados | Snapshot |
| `POST /api/reports` | Generar reporte autorizado | ReportGenerated |

## 6. Datos, seguridad y WMS

Entidades núcleo: Organization → Membership → User; Technology → Stage → TAG → FTRevision; Supplier → Listing → Variant; Cart → CartLine → SellerGroup; RFQ → RFQLine → OfferRevision → Award; Checkout → PurchaseRequest → ERPOrder → ASN → Receipt → Inspection → InventoryMovement; EquipmentUnit → GDD; Thread → Message; Review → Moderation; Content → Publication; KPI → Snapshot. Toda entidad privada contiene ámbito de organización, planta cuando corresponda y trazabilidad de creación/cambio.

WMS conserva el saldo físico por almacén, ubicación, SKU, lote, serie y estado. Reserva atómica sobre saldo liberado; disponible = liberado − reservado. No se incrementa saldo por carrito, oferta, OC ni ASN. Recepción y liberación son eventos distintos. No se permiten ajustes directos: movimientos compensatorios aprobados. ERP mantiene valoración y pagos; EAM unidades instaladas y órdenes de trabajo; LIMS muestras y ensayos; OT solo lectura mediante pasarela segregada.

Seguridad: autenticación MFA para roles privilegiados, autorización servidor por objeto, cifrado en tránsito y reposo, enlaces de descarga de vigencia limitada, auditoría de cambios, backups con pruebas de restauración, análisis de archivos, límites de solicitudes, protección CSRF según sesión y sanitización de entradas. Objetivos cuantitativos de rendimiento, RPO/RTO y retención deben acordarse antes de producción.

## 7. Mapa del sitio

```text
/
├── tecnologias/flotacion/{etapa}/{tag}
├── productos/{slug}
├── servicios/{slug}
├── buscar → comparar
├── proveedores/{slug}
├── noticias → biblioteca → indicadores
├── registro → login
└── app/ (autenticado)
    ├── dashboard → comprador / proveedor / dirección / perfiles internos
    ├── carrito → checkout
    ├── compras → rfq → ordenes
    ├── seguimiento → notificaciones
    ├── mensajes → soporte → resenas
    ├── planta → ingeniería → GDD → metalurgia → laboratorio
    ├── wms → entradas / inventario / salidas / movimientos / control
    ├── reportes → direccion
    └── admin → organizaciones / usuarios / contenidos / auditoria
```

## 8. Fases y criterios de liberación

| Fase | Módulos | Puerta de aceptación |
|---|---|---|
| P0 | M14, M12 | Aislamiento de organizaciones, roles y publicación controlada |
| P1 | M01–M04, M09 | Catálogo navegable, datos publicados verificables y búsqueda segura |
| P2 | M05–M08, M11 | RFQ y órdenes multivendedor, reintentos sin duplicados, acuse ERP y recepción WMS |
| P3 | M10, M13, M15 | KPI con linaje, reseñas verificadas, reportes reconciliados y exportación autorizada |

15 historias y 60 tareas propuestas complementan el backlog de 12 épicas, 36 historias y 108 tareas del rector; no sumar sin deduplicación. Pruebas transversales: acceso entre organizaciones, revocación, concurrencia de reservas, reintentos ERP, oferta vencida, cambios de revisión, datos no disponibles y recuperación de respaldos.

## 9. Listado de infografías de módulos

| Código propuesto | Lámina requerida | Estado |
|---|---|---|
| INF-MKT-FL-M01-R00 | Home y landing: pantalla, actores, flujo, datos y controles | Requerida; no elaborada |
| INF-MKT-FL-M02-R00 | Catálogo de servicios y productos: pantalla, actores, flujo, datos y controles | Requerida; no elaborada |
| INF-MKT-FL-M03-R00 | Búsqueda / filtros / comparador: pantalla, actores, flujo, datos y controles | Requerida; no elaborada |
| INF-MKT-FL-M04-R00 | Fichas públicas: pantalla, actores, flujo, datos y controles | Requerida; no elaborada |
| INF-MKT-FL-M05-R00 | Carrito multivendedor: pantalla, actores, flujo, datos y controles | Requerida; no elaborada |
| INF-MKT-FL-M06-R00 | RFQ / cotización: pantalla, actores, flujo, datos y controles | Requerida; no elaborada |
| INF-MKT-FL-M07-R00 | Checkout y órdenes: pantalla, actores, flujo, datos y controles | Requerida; no elaborada |
| INF-MKT-FL-M08-R00 | Seguimiento y notificaciones: pantalla, actores, flujo, datos y controles | Requerida; no elaborada |
| INF-MKT-FL-M09-R00 | Perfiles públicos: pantalla, actores, flujo, datos y controles | Requerida; no elaborada |
| INF-MKT-FL-M10-R00 | Dashboards privados: pantalla, actores, flujo, datos y controles | Requerida; no elaborada |
| INF-MKT-FL-M11-R00 | Mensajería y soporte: pantalla, actores, flujo, datos y controles | Requerida; no elaborada |
| INF-MKT-FL-M12-R00 | Gestión de contenidos y noticias: pantalla, actores, flujo, datos y controles | Requerida; no elaborada |
| INF-MKT-FL-M13-R00 | Reputación / reseñas: pantalla, actores, flujo, datos y controles | Requerida; no elaborada |
| INF-MKT-FL-M14-R00 | Administración de organizaciones y usuarios: pantalla, actores, flujo, datos y controles | Requerida; no elaborada |
| INF-MKT-FL-M15-R00 | Reportes y panel ejecutivo: pantalla, actores, flujo, datos y controles | Requerida; no elaborada |

Cruzar estas 15 láminas con las 27 imágenes existentes y las 24 propuestas del rector antes de ampliar el inventario; varias pueden ser ampliaciones de láminas existentes.

## 10. Fuentes, decisiones y validación

Los siguientes archivos se recuperaron de la gobernanza/Lago de datos. Los enlaces de navegación se encuentran en las fuentes originales.

| Archivo | SHA-256 |
|---|---|
| FT-FL-MASTER-001-R00.md | `d9d379ca5ec4e9505181cc0003775d64141e3c8bc19756eedbc5e9cb62c55e79` |
| PROV-FL-MASTER-001-R00.md | `4396902a77a321130254f588fb0c244152accf439662a606e1dfb23298f769e6` |
| SW-ECO-FL-MASTER-001-R00.md | `22a1a3b1e62e2f09c53c8cdfa4e3141aac44cd4d5775d52278ceeed72a174532` |

La especificación añade explícitamente carrito multivendedor, checkout, mensajería, CMS y reputación como capacidades de experiencia; requieren aprobación de producto, integración comercial y diseño detallado. Se propone compra directa solo cuando las condiciones sean firmes y autorizadas, con ruta RFQ para los demás casos. No se han desplegado servicios ni verificado transacciones, tarifas, impuestos, reglas jurisdiccionales o disponibilidad real. Los códigos, estados y rutas nuevos son candidatos R00.
