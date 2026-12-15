# Tesis doctoral — Tecnologías de procesamiento para obtención de oro

**Documento maestro | R00 | 10-12-2026 | Prediseño conceptual | 500 t/d**

Anteproyecto de tesis y repositorio técnico, no tesis defendida ni ingeniería aprobada. Autor, universidad, director y yacimiento: pendientes.

## Resumen
Se propone comparar 28 configuraciones y operaciones del catálogo adjunto mediante caracterización mineralógica, ensayos, balances reconciliados, evaluación de activos, riesgos y costo de ciclo de vida. No todas son plantas autónomas: algunas son equipos, etapas o módulos complementarios.

## Pregunta e hipótesis
¿Qué ruta maximiza el valor recuperable con restricciones de agua, energía, seguridad y ambiente para una alimentación de 500 t/d? Hipótesis contrastable: la selección basada en dominios mineralógicos y ensayos supera una selección basada solamente en ley de cabeza. No se presentan resultados experimentales inexistentes.

## Metodología
Muestreo por dominios, mineralogía cuantitativa, granulometría y liberación; ensayos GRG, flotación, pruebas de extracción y refractariedad en laboratorio habilitado; reconciliación de masa, evaluación multicriterio con sensibilidad, CAPEX/OPEX y revisión independiente. Comparar escenarios con una alimentación común y distinguir concentrado de doré.

## Base de cálculo y auditoría de láminas
500 t/d × 5 g/t / 1000 = 2,5 kg Au/d contenido, no producción. A 90% hipotético: 2,25 kg Au/d. Capacidad continua nominal: 20,83 t/h; ajustar por disponibilidad real. F=C+T; Ff=Cc+Tt; R=100 Cc/(Ff). En solución 1, 500×2=1000 g/d, no 1000 kg/d; concentrado 12,5×80=1000 g/d deja sin cierre las colas de 487,5×0,03=14,625 g/d. Solución 2: 7,5×80=600 g/d y 492,5×0,81=398,925 g/d; el concentrado intermedio no debe sumarse como salida independiente sin topología. Solución 5: las recuperaciones de etapa 92%, 98%, 99%, 99,2% multiplicadas dan aproximadamente 88,5%, no 90%. Solución 6: patio histórico con mercurio no equivale a patio de lixiviación moderno; la alternativa sin mercurio es gravimetría. Solución 7: 0,920×0,99=0,9108 kg Au/d; distinguir Au contenido de masa doré. Los volúmenes de tanques y tiempos de residencia de las láminas 3 y 7 requieren reconciliación con caudal volumétrico y densidad; no adoptar directamente. Las leyes de cabeza de las siete láminas varían y no permiten ranking directo.

## Catálogo de capítulos

- [T01 — Lavado aluvial](capitulos/T01.md): Recepción y alimentación → Lavado y deslamado → Concentración en canal → Relaves y agua → Servicios transversales
- [T02 — Jig](capitulos/T02.md): Recepción y alimentación → Trituración y cribado → Concentración por jig → Espesamiento, filtrado y despacho de concentrado → Relaves y agua → Servicios transversales
- [T03 — Mesa vibratoria](capitulos/T03.md): Recepción y alimentación → Molienda y clasificación → Limpieza en mesa vibratoria → Espesamiento, filtrado y despacho de concentrado → Relaves y agua → Servicios transversales
- [T04 — Espirales LL](capitulos/T04.md): Recepción y alimentación → Molienda y clasificación → Concentración en espirales → Espesamiento, filtrado y despacho de concentrado → Relaves y agua → Servicios transversales
- [T05 — Knelson semicontinuo](capitulos/T05.md): Recepción y alimentación → Molienda y clasificación → Concentración Knelson semicontinua → Espesamiento, filtrado y despacho de concentrado → Relaves y agua → Servicios transversales
- [T06 — Knelson CVD](capitulos/T06.md): Recepción y alimentación → Molienda y clasificación → Concentración Knelson CVD → Espesamiento, filtrado y despacho de concentrado → Relaves y agua → Servicios transversales
- [T07 — Wet pan mill](capitulos/T07.md): Recepción y alimentación → Trituración y cribado → Molienda húmeda de ruedas → Relaves y agua → Servicios transversales
- [T08 — Flotación](capitulos/T08.md): Recepción y alimentación → Trituración y cribado → Molienda y clasificación → Acondicionamiento de pulpa → Flotación rougher–scavenger–cleaner → Espesamiento, filtrado y despacho de concentrado → Relaves y agua → Servicios transversales
- [T09 — CIP](capitulos/T09.md): Recepción y alimentación → Trituración y cribado → Molienda y clasificación → Acondicionamiento de pulpa → Lixiviación industrial agitada → Adsorción en carbón posterior a lixiviación → Relaves y agua → Servicios transversales
- [T10 — CIL](capitulos/T10.md): Recepción y alimentación → Trituración y cribado → Molienda y clasificación → Acondicionamiento de pulpa → Lixiviación y adsorción simultáneas → Relaves y agua → Servicios transversales
- [T11 — Pilas + CIC](capitulos/T11.md): Recepción y alimentación → Trituración y cribado → Aglomeración y preparación → Lixiviación en pilas → Gestión de soluciones → Adsorción en columnas → Relaves y agua → Servicios transversales
- [T12 — Bateas + CIC](capitulos/T12.md): Recepción y alimentación → Trituración y cribado → Lixiviación en bateas → Gestión de soluciones → Adsorción en columnas → Relaves y agua → Servicios transversales
- [T13 — Tratamiento intensivo de concentrados](capitulos/T13.md): Tratamiento intensivo de concentrados → Lavado y separación sólido-líquido → Relaves y agua → Servicios transversales
- [T14 — Merrill–Crowe](capitulos/T14.md): Lavado y separación sólido-líquido → Recuperación Merrill–Crowe → Fundición y despacho → Relaves y agua → Servicios transversales
- [T15 — Gravedad + flotación](capitulos/T15.md): Recepción y alimentación → Trituración y cribado → Molienda y clasificación → Concentración Knelson semicontinua → Acondicionamiento de pulpa → Flotación rougher–scavenger–cleaner → Espesamiento, filtrado y despacho de concentrado → Relaves y agua → Servicios transversales
- [T16 — Gravedad + CIP](capitulos/T16.md): Recepción y alimentación → Trituración y cribado → Molienda y clasificación → Concentración Knelson semicontinua → Lixiviación industrial agitada → Adsorción en carbón posterior a lixiviación → Relaves y agua → Servicios transversales
- [T17 — Gravedad + CIL](capitulos/T17.md): Recepción y alimentación → Trituración y cribado → Molienda y clasificación → Concentración Knelson semicontinua → Lixiviación y adsorción simultáneas → Relaves y agua → Servicios transversales
- [T18 — Recuperación final Zadra](capitulos/T18.md): Elución Zadra → Electroobtención → Regeneración de carbón → Fundición y despacho → Servicios transversales
- [T19 — Ore sorting](capitulos/T19.md): Recepción y alimentación → Trituración y cribado → Clasificación por sensores → Servicios transversales
- [T20 — Molienda convencional](capitulos/T20.md): Recepción y alimentación → Trituración y cribado → Molienda y clasificación → Servicios transversales
- [T21 — Falcon](capitulos/T21.md): Recepción y alimentación → Molienda y clasificación → Concentración Falcon → Espesamiento, filtrado y despacho de concentrado → Relaves y agua → Servicios transversales
- [T22 — Lixiviación en patio](capitulos/T22.md): Recepción y alimentación → Trituración y cribado → Lixiviación moderna en patio → Gestión de soluciones → Relaves y agua → Servicios transversales
- [T23 — BIOX](capitulos/T23.md): Biooxidación → Acondicionamiento de residuos de oxidación → Relaves y agua → Servicios transversales
- [T24 — POX](capitulos/T24.md): Oxidación a presión → Acondicionamiento de residuos de oxidación → Relaves y agua → Servicios transversales
- [T25 — Albion](capitulos/T25.md): Molienda ultrafina → Oxidación atmosférica Albion → Acondicionamiento de residuos de oxidación → Relaves y agua → Servicios transversales
- [T26 — Tostación](capitulos/T26.md): Tostación industrial → Acondicionamiento de residuos de oxidación → Relaves y agua → Servicios transversales
- [T27 — PRE + CIL sin espesador de cabeza](capitulos/T27.md): Recepción y alimentación → Trituración y cribado → Molienda y clasificación → Prelixiviación conceptual → Lixiviación y adsorción simultáneas → Relaves y agua → Servicios transversales
- [T28 — Recuperación final AARL](capitulos/T28.md): Elución AARL → Electroobtención → Regeneración de carbón → Fundición y despacho → Servicios transversales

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
