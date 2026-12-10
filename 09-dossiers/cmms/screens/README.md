# CMMS 2.0 — conjunto de pantallas para el dossier CMMS

**Versión:** 0.5 · 2 de diciembre de 2026  
**Estado:** propuesta visual conceptual, pendiente de revisión funcional; no evidencia de entorno de ejecución.

## Cómo leer este conjunto

El [catálogo de pantallas HTML](cmms-screen-set-v0.1.html) contiene 13 láminas y 20 marcos conceptuales; la [matriz de narrativa por pantalla](narrative-matrix.md) conecta cada superficie con su tarea, decisión, salida, evidencia y madurez. Los [mapas de recorrido E2E-01](scenario-screen-map-e2e-01.md), [E2E-02](scenario-screen-map-e2e-02.md), [E2E-03](scenario-screen-map-e2e-03.md), [E2E-04](scenario-screen-map-e2e-04.md) y [E2E-05](scenario-screen-map-e2e-05.md) explican la correspondencia; las [secuencias visuales E2E-01](scenario-screen-sequence-e2e-01.html), [E2E-02](scenario-screen-sequence-e2e-02.html), [E2E-03](scenario-screen-sequence-e2e-03.html), [E2E-04](scenario-screen-sequence-e2e-04.html) y [E2E-05](scenario-screen-sequence-e2e-05.html) ordenan los pasos del usuario. Hay diez pasos en E2E-01, cuatro en E2E-02 y cinco en E2E-03 y E2E-04; E2E-05 contiene cuatro. Agrupa superficies relacionadas sin convertir cada pestaña, panel o espacio de trabajo en una entrada del menú.


La [secuencia E2E-03](scenario-screen-sequence-e2e-03.html) profundiza en la previsión temporal, el límite de liberación, la materialización idempotente y el evento DueAt. Su política y sus datos son sintéticos; no acredita ejecución de flows ni valida las variantes METER/CONDITION.


La [secuencia E2E-04](scenario-screen-sequence-e2e-04.html) muestra una variante sintética del P-101 con hallazgo y seguimiento correctivo. El caso original E2E-01 permanece sin hallazgos; el mapa E2E-04 explicita los límites locales abiertos.

La secuencia [E2E-05](scenario-screen-sequence-e2e-05.html) prepara la revisión humana de eficacia con feedback sintético P-101; mantiene la revisión OPEN y el plan sin cambios porque faltan baseline, tendencia, umbrales y criterios locales.

Los marcos siguen siendo diseños conceptuales, no capturas de la demo funcional, del prototipo ni del flujo didáctico para el GC. En las láminas del recorrido E2E-01, los datos se han alineado con el [paquete sintético P-101](../scenarios/cases/P101_SYNTHETIC_CASE_PACK_V1.json); WO-2041 es el alias visible de DEMO-WO-P101-2041. El [mapa escenario-pantalla](scenario-screen-map-e2e-01.md) documenta la correspondencia y sus límites; la [secuencia visual](scenario-screen-sequence-e2e-01.html) explica la acción del usuario, el resultado y la limitación en cada paso. Reutiliza marcos conceptuales: no es una captura auténtica ni una navegación implementada. La revisión funcional formal, la comprobación de impresión y las capturas auténticas siguen pendientes. Ya se inspeccionó en navegador de escritorio la portada y los pasos 4, 7 y 10 de E2E-01; se corrigió el pie final.

Toda la interfaz, las etiquetas y las notas del catálogo están redactadas en español de España. Se mantienen los identificadores y estados canónicos cuando deben conservarse literalmente. No se fija una tecnología de implementación.

## Activos visuales existentes: demo, prototipo y flujo didáctico

Estos artefactos se conservan como fuentes independientes. Sus estados y alcances no se deben fusionar con las láminas conceptuales del catálogo de pantallas.

| Material | Artefacto disponible | Qué aporta al dossier | Qué no demuestra |
|---|---|---|---|
| **Demo funcional/pedagógica** | [AMEF–RCM Centro de experiencia v3.0](../../../06-ui-ux/html-prototypes/amef-rcm-experience-center/index.html) y [validación documentada](../../../06-ui-ux/html-prototypes/amef-rcm-experience-center/docs/VALIDACION.md) | Recorrido de P-101 en 28 etapas, puntos de control, decisiones, registro, modo presentación y aprendizaje de extremo a extremo | No es una aplicación CMMS productiva ni una instrucción de mantenimiento aprobada. Los valores, escalas, roles y decisiones del ejemplo no son configuración corporativa |
| **Prototipo de detalle** | [Prototipo 04 — AMEF + RCM](../../../06-ui-ux/html-prototypes/prototype-04-amef-rcm/index.html), [inventario de vistas](../../../06-ui-ux/html-prototypes/prototype-04-amef-rcm/docs/INVENTORY.md) y [cierre P04.6](../../../06-ui-ux/html-prototypes/prototype-04-amef-rcm/docs/P04.6_VALIDATION.md) | pantalla de inicio, espacio de trabajo, árbol AMEF, árbol RCM, aplicabilidad, revisión/aprobación y trazabilidad; la documentación reporta 15 pruebas mínimas y cierre de calidad P04.6 | Datos, reglas, autores, aprobaciones y copias versionadas son simulados; no prueba persistencia productiva ni aprobación corporativa |
| **Flujo didáctico para el GC** | [Recorrido guiado P-101](../../../06-ui-ux/html-prototypes/amef-rcm-experience-center/docs/RECORRIDO_GUIADO_P101.md), [guía de reunión gerencial](../../../06-ui-ux/html-prototypes/amef-rcm-experience-center/docs/GUIA_REUNION_GERENCIA.md) y [guías de flujo de negocio](../../../06-ui-ux/html-prototypes/amef-rcm-experience-center/docs/GUIAS_FLUJO_NEGOCIO.md) | Pregunta, acción, decisión, punto de control y salida de cada etapa; material para explicar el método en una reunión | No equivale a una navegación aprobada del producto ni a evidencia de adopción |
| **Laboratorio funcional CMMS** | [README](../../../06-ui-ux/functional-lab/README.md) y [estado de implementación](../../../06-ui-ux/functional-lab/implementation-status.md) | Fuente funcional para evolución de espacios de trabajo y contratos | El estado documental indica que el entorno de ejecución no está completo; no usar sus contratos como capturas ni afirmar validación completa |

### Secuencia visual recomendada para el dossier

1. Abrir con una captura auténtica del Centro de experiencia que sitúe el caso P-101 y explique el recorrido.
2. Mostrar una selección breve de capturas reales de sus cinco bloques para demostrar la lógica didáctica, no para afirmar que son pantallas productivas.
3. Usar las vistas del Prototipo 04 como evidencia de exploración funcional de AMEF–RCM, etiquetadas **PROTOTIPO · DATOS SIMULADOS**.
4. Presentar después las 13 láminas conceptuales de este conjunto como **EXPERIENCIA OBJETIVO PROPUESTA**, separando capacidad respaldada, pendiente y futura.
5. Asociar a cada captura su artefacto, versión, fecha, etapa y comportamiento observado. No sustituir esas capturas con mockups.

La documentación permite preparar el inventario y los enlaces fuente, pero el repositorio no contiene una colección de capturas del demo/prototipo organizada para el dossier. Estas deben extraerse de los artefactos fuente antes de ensamblar la narrativa final.

## Cobertura de las láminas

| Lámina | Cobertura | Qué explica | Estado / límite relevante |
|---|---|---|---|
| 01 | OPS-01 Resumen de operaciones | Orientación al trabajo y a los planes que requieren atención | Propuesta; sin indicadores clave ni cifras inventadas |
| 02 | AS-01 Registro de activos · AS-02 Ficha del activo | Búsqueda, jerarquía y contexto del activo | Vistas objetivo; no se afirma implementación |
| 03 | AS-03 Estructura del activo · AS-04 Historial del activo | Relaciones y trazabilidad del activo | Los datos y las relaciones deben proceder del dominio de activos |
| 04 | REL-01 Ingeniería de fiabilidad · WS-01…WS-09 | Ruta interna del análisis de ingeniería y decisiones RCM | Un único espacio de trabajo con etapas internas; sin puntuación RCM; el asistente AMEF no constituye un compromiso |
| 05 | MSL-01 Biblioteca de estándares · MSL-02 Detalle del estándar · MSL-03 Detalle del plan de trabajo | Consulta de fuentes, revisiones y preparación reutilizable | Contratos con puntos de control documentados; adopción por proyecto pendiente |
| 06 | PMP-01 Planes de mantenimiento aprobados | Cobertura, estado y revisiones del plan | Propuesta de vista |
| 07 | PMP-02 Revisión del plan · PMP-T01 Disparadores y previsión | Revisión humana del plan y explicación de previsiones | Publicación/adopción requiere contrato y punto de control; previsión de solo lectura |
| 08 | WO-01 Centro de gestión de órdenes de trabajo | Búsqueda y priorización por origen, estado y contexto | Validación entorno de ejecución pendiente; se muestran estados canónicos |
| 09 | WO-02 Detalle de la orden de trabajo | Alcance, origen, paquete de ejecución y restricciones | PTW/LOTO permanece como frontera externa |
| 10 | SCH-01 Tablero de programación · SCH-T01 Preparación y asignación | Backlog, preparación y asignación | Validación operativa local pendiente; la reprogramación no cambia DueAt ni plan de trabajo (Job Plan) |
| 11 | WO-03 Ejecución del trabajo · WO-T01 Hoja de comprobación digital | Captura de ejecución, lecturas y hallazgos | hoja de comprobación interno de ejecución; no presupone módulo autónomo ni modo offline |
| 12 | WO-04 Cierre técnico | Revisión del información de retorno y cierre técnico | Separado del cierre financiero |
| 13 | INV-01 Repuestos e inventario · INV-02 Detalle del repuesto | Ilustra una posible consulta y detalle de repuestos | Concepto futuro; contratos de inventario no aprobados |

## Lo que no representa

- No certifica comportamiento, integración o disponibilidad entorno de ejecución.
- No sustituye la demo funcional, el prototipo o el flujo didáctico del GC.
- No cierra la aprobación del Mapa de pantallas V1, las decisiones de roles ni los contratos abiertos.
- No da por aprobada la adopción/publicación del plan ni inventario.
- No convierte los espacios de trabajo WS-01…WS-09 en nueve pantallas de navegación.
- No presenta el wizard AMEF como compromiso de producto.

## Fuentes funcionales

- [Mapa de pantallas V1 — propuesta de navegación y contratos](../../../07-it-handoff/05-ui/screen-map.md)
- [CMMS Premium Screen Standard V1](../../../06-ui-ux/CMMS_PREMIUM_SCREEN_STANDARD_V1.md)
- [CMMS Page Header Hierarchy V1](../../../06-ui-ux/CMMS_PAGE_HEADER_HIERARCHY_V1.md)
- [Recorrido funcional — ruta de ingeniería RCM v1.3](../../../02-functional/process-model/functional-journey.md)
- [Preparación del dossier CMMS](../README.md)

## Revisión antes de ensamblar

Usar el [plan de capturas auténticas](capture-plan.md) para seleccionar imágenes de demo y prototipo, documentar qué prueban y mantener sus límites.

1. Contrastar la estructura con el equipo funcional y resolver las decisiones UX abiertas que afecten al recorrido.
2. Reunir capturas auténticas de la demo y del prototipo, con versión y recorrido observado; mantenerlas separadas de estos conceptos.
3. Revisar con el GC el flujo didáctico y vincular cada paso a su material de origen.
4. Actualizar este set solo contra una fuente funcional revisada; volver a comprobar los pies, etiquetas de madurez y consistencia del dossier.


## Entrada visual para nuevos lotes del dossier

La [colección CMMS 2.0 de 31 renderizaciones estáticas premium](../../../06-ui-ux/application-screen-blueprints/renderings/cmms-premium-screen-set-v1/README.md) es la fuente de pantallas objetivo para los próximos lotes editoriales. Usa los PNG individuales de `screens/` junto con `manifest.json` y el [encargo de integración B2B](../../../06-ui-ux/application-screen-blueprints/renderings/cmms-premium-screen-set-v1/HANDOFF_TO_B2B_DOSSIER.md). Estas imágenes representan dirección visual propuesta; no son capturas de ejecución ni validan capacidades. Conserva los IDs, procedencias, estados y límites descritos en el inventario; redacta la explicación editorial separadamente en español.
