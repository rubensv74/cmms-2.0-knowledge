# CMMS 2.0 — conjunto de pantallas para el dossier CNS

**Versión:** 0.1 · 30 de noviembre de 2026  
**Estado:** propuesta visual conceptual, pendiente de revisión funcional; no evidencia de runtime.

## Cómo leer este conjunto

El [screenbook HTML](cmms-screen-set-cns-v0.1.html) contiene 13 láminas y 20 marcos de interfaz representativos. Agrupa pantallas relacionadas para explicar el recorrido sin convertir cada tab, inspector o workspace en una entrada del menú.

Todos los marcos son diseños conceptuales con datos ilustrativos. No son capturas de la demo funcional, del prototipo existente ni del flujo didáctico preparado para el GC. Esos tres materiales necesitan inventarios y evidencias propias antes de incorporarlos al dossier.

Los labels y la interfaz están en inglés, coherentes con la decisión de producto; los pies y notas editoriales están en español. No se fija una tecnología de implementación.

## Cobertura de las láminas

| Lámina | Cobertura | Qué explica | Estado / límite relevante |
|---|---|---|---|
| 01 | OPS-01 Operations Overview | Orientación al trabajo y planes que requieren atención | Propuesta; sin KPIs ni cifras inventadas |
| 02 | AS-01 Asset Register · AS-02 Asset Detail | Búsqueda, jerarquía y contexto del activo | Vistas objetivo; no se afirma implementación |
| 03 | AS-03 Asset Structure · AS-04 Asset History | Relaciones y trazabilidad del activo | Datos y relaciones deben proceder del dominio Asset |
| 04 | REL-01 Reliability Engineering · WS-01…WS-09 | Ruta interna del análisis de ingeniería y decisiones RCM | Un workbench con workspaces internos; sin scoring RCM; wizard AMEF no comprometido |
| 05 | MSL-01 Standards Library · MSL-02 Standard Detail · MSL-03 Job Plan Detail | Consulta de fuentes, revisiones y preparación reutilizable | Contratos con gates documentados; adopción por proyecto pendiente |
| 06 | PMP-01 Project Maintenance Plans | Cobertura, estado y revisiones del plan | Propuesta de vista |
| 07 | PMP-02 Plan Review · PMP-T01 Triggers & Forecast | Revisión humana del plan y explicación de previsiones | Publicación/adopción requiere contrato y gate; forecast de solo lectura |
| 08 | WO-01 Work Orders Control Center | Búsqueda y priorización por origen, estado y contexto | Validación runtime pendiente; se muestran estados canónicos |
| 09 | WO-02 Work Order Detail | Alcance, origen, paquete de ejecución y restricciones | PTW/LOTO permanece como frontera externa |
| 10 | SCH-01 Scheduling Board · SCH-T01 Readiness & Assignment | Backlog, preparación y asignación | Validación operativa local pendiente; la reprogramación no cambia DueAt ni Job Plan |
| 11 | WO-03 Work Execution · WO-T01 Digital Checksheet | Captura de ejecución, lecturas y hallazgos | Checksheet interno de ejecución; no presupone módulo autónomo ni modo offline |
| 12 | WO-04 Technical Closure | Revisión del feedback y cierre técnico | Separado del cierre financiero |
| 13 | INV-01 Spare Parts & Inventory · INV-02 Spare Part Detail | Ilustra una posible consulta y detalle de repuestos | Concepto futuro; contratos de inventario no aprobados |

## Lo que no representa

- No certifica comportamiento, integración o disponibilidad runtime.
- No sustituye la demo funcional, el prototipo o el flujo didáctico del GC.
- No cierra la aprobación del Screen Map V1, las decisiones de roles ni los contratos abiertos.
- No da por aprobada la adopción/publicación del plan ni inventario.
- No convierte los workspaces WS-01…WS-09 en nueve pantallas de navegación.
- No presenta el wizard AMEF como compromiso de producto.

## Fuentes funcionales

- [Screen Map V1 — propuesta de navegación y contratos](../../../07-it-handoff/05-ui/screen-map.md)
- [CMMS Premium Screen Standard V1](../../../06-ui-ux/CMMS_PREMIUM_SCREEN_STANDARD_V1.md)
- [CMMS Page Header Hierarchy V1](../../../06-ui-ux/CMMS_PAGE_HEADER_HIERARCHY_V1.md)
- [Functional Journey — RCM Engineering Route v1.3](../../../02-functional/process-model/functional-journey.md)
- [Preparación del dossier CNS](../README.md)

## Revisión antes de ensamblar

1. Contrastar la estructura con el equipo funcional y resolver las decisiones UX abiertas que afecten al recorrido.
2. Reunir capturas auténticas de la demo y del prototipo, con versión y recorrido observado; mantenerlas separadas de estos conceptos.
3. Revisar con el GC el flujo didáctico y vincular cada paso a su material de origen.
4. Actualizar este set solo contra una fuente funcional revisada; volver a comprobar los pies, etiquetas de madurez y consistencia del dossier.
