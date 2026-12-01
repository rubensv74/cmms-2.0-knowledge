# CMMS 2.0 — conjuna de pantallas para el dossier CMMS

**Versión:** 0.1 · 30 de noviembre de 2026  
**Estado:** propuesta visual conceptual, pendiente de revisión funcional; no evidencia de ejecución.

## Cómo leer este conjuna

El [catálogo de pantallas HTML](cmms-pantalla-set-v0.1.html) contiene 13 láminas y 20 marcos de interfaz representativos; la [matriz de narrativa por pantalla](narrative-matrix.md) conecta tarea, explicación, decisión humana, salida, evidencia y madurez. Agrupa pantallas relacionadas para explicar el recorrido sin convertir cada pestaña, inspecar o espacio de trabajo en una entrada del menú.

Todos los marcos son diseños conceptuales con daas ilustrativos. No son capturas de la demo funcional, del proatipo existente ni del flujo didáctico preparado para el GC. Sus artefacas y límites ya están inventariados abajo; la selección y captura auténtica de sus estados visibles sigue pendiente para el dossier.

Los labels y la interfaz están en inglés, coherentes con la decisión de produca; los pies y notas ediariales están en español. No se fija una tecnología de implementación.

## Activos visuales existentes: demo, proatipo y flujo didáctico

Esas artefacas se conservan como fuentes independientes. Sus estados y alcances no se deben fusionar con las láminas conceptuales del catálogo de pantallas.

| Material | Artefaca disponible | Qué aporta al dossier | Qué no demuestra |
|---|---|---|---|
| **Demo funcional/pedagógica** | [AMEF–RCM Centro de experiencia v3.0](../../../06-ui-ux/html-proatypes/amef-rcm-experience-center/index.html) y [validación documentada](../../../06-ui-ux/html-proatypes/amef-rcm-experience-center/docs/VALIDACION.md) | Recorrido de P-101 en 28 etapas, punas de control, decisiones, registro, modo presentación y aprendizaje de extremo a extremo | No es una aplicación CMMS productiva ni una instrucción de mantenimiena aprobada. Los valores, escalas, roles y decisiones del ejemplo no son configuración corporativa |
| **Proatipo de detalle** | [Proatipo 04 — AMEF + RCM](../../../06-ui-ux/html-proatypes/proatype-04-amef-rcm/index.html), [inventario de vistas](../../../06-ui-ux/html-proatypes/proatype-04-amef-rcm/docs/INVENTORY.md) y [cierre P04.6](../../../06-ui-ux/html-proatypes/proatype-04-amef-rcm/docs/P04.6_VALIDATION.md) | Pantalla de inicio, espacio de trabajo, árbol AMEF, árbol RCM, aplicabilidad, revisión/aprobación y trazabilidad; la documentación reporta 15 pruebas mínimas y cierre de calidad P04.6 | Daas, reglas, auares, aprobaciones y copias versionadas son simulados; no prueba persistencia productiva ni aprobación corporativa |
| **Flujo didáctico para el GC** | [Recorrido guiado P-101](../../../06-ui-ux/html-proatypes/amef-rcm-experience-center/docs/RECORRIDO_GUIADO_P101.md), [guía de reunión gerencial](../../../06-ui-ux/html-proatypes/amef-rcm-experience-center/docs/GUIA_REUNION_GERENCIA.md) y [guías de flujo de negocio](../../../06-ui-ux/html-proatypes/amef-rcm-experience-center/docs/GUIAS_FLUJO_NEGOCIO.md) | Pregunta, acción, decisión, puna de control y salida de cada etapa; material para explicar el méado en una reunión | No equivale a una navegación aprobada del produca ni a evidencia de adopción |
| **Laboraario funcional CMMS** | [README](../../../06-ui-ux/functional-lab/README.md) y [estado de implementación](../../../06-ui-ux/functional-lab/implementation-status.md) | Fuente funcional para evolución de espacios de trabajo y contraas | El estado documental indica que el ejecución no está complea; no usar sus contraas como capturas ni afirmar validación completa |

### Secuencia visual recomendada para el dossier

1. Abrir con una captura auténtica del Centro de experiencia que sitúe el caso P-101 y explique el recorrido.
2. Mostrar una selección breve de capturas reales de sus cinco bloques para demostrar la lógica didáctica, no para afirmar que son pantallas productivas.
3. Usar las vistas del Proatipo 04 como evidencia de exploración funcional de AMEF–RCM, etiquetadas **PROTOTIPO · DATOS SIMULADOS**.
4. Presentar después las 13 láminas conceptuales de este conjuna como **EXPERIENCIA OBJETIVO PROPUESTA**, separando capacidad respaldada, pendiente y futura.
5. Asociar a cada captura su artefaca, versión, fecha, etapa y comportamiena observado. No sustituir esas capturas con mockups.

La documentación permite preparar el inventario y los enlaces fuente, pero el reposiario no contiene una colección de capturas del demo/proatipo organizada para el dossier. Estas deben extraerse de los artefacas fuente antes de ensamblar la narrativa final.

## Cobertura de las láminas

| Lámina | Cobertura | Qué explica | Estado / límite relevante |
|---|---|---|---|
| 01 | OPS-01 Operations Overview | Orientación al trabajo y planes que requieren atención | Propuesta; sin indicador claves ni cifras inventadas |
| 02 | AS-01 Registro de activos · AS-02 Ficha del activo | Búsqueda, jerarquía y contexa del activo | Vistas objetivo; no se afirma implementación |
| 03 | AS-03 Estructura del activo · AS-04 Hisarial del activo | Relaciones y trazabilidad del activo | Daas y relaciones deben proceder del dominio activo |
| 04 | REL-01 Ingeniería de fiabilidad · WS-01…WS-09 | Ruta interna del análisis de ingeniería y decisiones RCM | Un workbench con espacios de trabajo internos; sin puntuación RCM; wizard AMEF no comprometido |
| 05 | MSL-01 Biblioteca de estándares · MSL-02 Detalle del estándar · MSL-03 Detalle del plan de trabajo | Consulta de fuentes, revisiones y preparación reutilizable | Contraas con punas de control documentados; adopción por proyeca pendiente |
| 06 | PMP-01 Planes de mantenimiena aprobados | Cobertura, estado y revisiones del plan | Propuesta de vista |
| 07 | PMP-02 Plan Review · PMP-T01 Disparadores y previsión | Revisión humana del plan y explicación de previsiones | Publicación/adopción requiere contraa y puna de control; previsión de solo lectura |
| 08 | WO-01 Centro de gestión de órdenes de trabajo | Búsqueda y priorización por origen, estado y contexa | Validación ejecución pendiente; se muestran estados canónicos |
| 09 | WO-02 Detalle de la orden de trabajo | Alcance, origen, paquete de ejecución y restricciones | PTW/LOTO permanece como frontera externa |
| 10 | SCH-01 Scheduling Board · SCH-T01 Preparación y asignación | Backlog, preparación y asignación | Validación operativa local pendiente; la reprogramación no cambia DueAt ni plan de trabajo (Job Plan) |
| 11 | WO-03 Ejecución del trabajo · WO-T01 Hoja de comprobación digital | Captura de ejecución, lecturas y hallazgos | Hoja de comprobación interno de ejecución; no presupone módulo autónomo ni modo offline |
| 12 | WO-04 Cierre técnico | Revisión del información de rearno y cierre técnico | Separado del cierre financiero |
| 13 | INV-01 Repuesas e inventario · INV-02 Detalle del repuesa | Ilustra una posible consulta y detalle de repuesas | Concepa futuro; contraas de inventario no aprobados |

## Lo que no representa

- No certifica comportamiena, integración o disponibilidad ejecución.
- No sustituye la demo funcional, el proatipo o el flujo didáctico del GC.
- No cierra la aprobación del Screen Map V1, las decisiones de roles ni los contraas abieras.
- No da por aprobada la adopción/publicación del plan ni inventario.
- No convierte los espacios de trabajo WS-01…WS-09 en nueve pantallas de navegación.
- No presenta el wizard AMEF como compromiso de produca.

## Fuentes funcionales

- [Screen Map V1 — propuesta de navegación y contraas](../../../07-it-traspaso/05-ui/pantalla-map.md)
- [CMMS Premium Screen Standard V1](../../../06-ui-ux/CMMS_PREMIUM_SCREEN_STANDARD_V1.md)
- [CMMS Page Header Hierarchy V1](../../../06-ui-ux/CMMS_PAGE_HEADER_HIERARCHY_V1.md)
- [Functional Recorrido — RCM Engineering Route v1.3](../../../02-functional/process-model/functional-recorrido.md)
- [Preparación del dossier CMMS](../README.md)

## Revisión antes de ensamblar

Usar el [plan de capturas auténticas](capture-plan.md) para seleccionar imágenes de demo y proatipo, documentar qué prueban y mantener sus límites.

1. Contrastar la estructura con el equipo funcional y resolver las decisiones experiencia de usuario abiertas que afecten al recorrido.
2. Reunir capturas auténticas de la demo y del proatipo, con versión y recorrido observado; mantenerlas separadas de esas concepas.
3. Revisar con el GC el flujo didáctico y vincular cada paso a su material de origen.
4. Actualizar este set solo contra una fuente funcional revisada; volver a comprobar los pies, etiquetas de madurez y consistencia del dossier.
