# Mapa escenario-pantalla E2E-05 — revisión de eficacia

**Versión:** 1.0 · 2 de diciembre de 2026  
**Estado:** secuencia conceptual preparada con datos sintéticos de P-101; revisión funcional formal pendiente.  
**Propósito:** mostrar cómo la información de retorno de una orden preventiva se reúne para revisión humana y cómo se evita declarar eficacia o cambiar un plan sin baseline, criterio y autoridad acordados.

## Fuentes de referencia

- [Registro de escenarios CMMS](../scenarios/SCENARIO_REGISTER_V1.md)
- [Caso sintético de revisión E2E-05](../scenarios/cases/E2E05_P101_SYNTHETIC_EFFECTIVENESS_REVIEW_V1.json)
- [Paquete sintético P-101 de origen](../scenarios/cases/P101_SYNTHETIC_CASE_PACK_V1.json)
- [Secuencia visual E2E-05](scenario-screen-sequence-e2e-05.html)
- [Contrato de feedback WM-G05](../../../02-functional/process-model/work-management-execution-feedback-contract-v1.0.md)
- [Mapa de pantallas V1](../../../07-it-handoff/05-ui/screen-map.md)
- [Registro de decisiones CMMS](../../../05-meetings/decisions/DECISION_REGISTER.md)

## Recorrido

| Paso | Pantalla conceptual | Acción de la persona | Salida | Estado |
|---|---|---|---|---|
| 1 | WO-04 → REL-01 | Abrir la revisión pendiente desde una orden técnicamente cerrada y comprobar el origen de la información | Paquete asociado a WO-2041, su cierre técnico y la revisión DEMO-REVIEW-P101-001 | Datos sintéticos de E2E-01; revisión fuente OPEN |
| 2 | REL-01 · Evidencia de ejecución | Reunir estrategia/versión del plan, resultado, horas, lecturas y hallazgos | 75 min transcurridos, 1,25 h de esfuerzo, 15 min de demora del feedback, dos lecturas y ningún hallazgo | Observaciones sintéticas; no hay umbrales gobernados |
| 3 | PMP-02 · Evaluación de evidencia | Comprobar si existen baseline, tendencia, perfil de riesgo validado, umbrales y criterio local | Evaluación de preparación: insuficiente para concluir eficacia | No se calcula KPI, tendencia ni puntuación |
| 4 | Punto de control de revisión · decisión humana | Solicitar referencias y criterios pendientes; mantener la revisión abierta | Estado OPEN, sin conclusión de eficacia y sin mutación del plan publicado | Interacción ilustrativa; no es una decisión histórica ni aprobada |

## Correspondencia con el contrato

WM-G05 respalda la semántica de los datos reales, el tiempo transcurrido, el esfuerzo de mano de obra, el momento de captura del feedback y las fuentes de KPI. DEC-014 indica que el feedback alimenta KPI, efectividad y revisión de planes. Esto no define por sí solo el KPI, los criterios de eficacia, la periodicidad de revisión ni la autoridad local.

- ActualStartAt y ActualFinishAt determinan el tiempo transcurrido de la ejecución.
- LaborActual.ActualHours representa esfuerzo; no debe sustituirse por duración transcurrida.
- FeedbackCapturedAt es distinto de ActualFinishAt; la diferencia de 15 minutos se muestra solo como dato temporal sintético.
- Las lecturas de 4,8 mm/s y 58 °C no llevan umbrales de aceptación aprobados y no se interpretan como alarma, normalidad o mejora.
- No se infiere MTBF/MTTR ni reducción de fallos o costes. El contrato exige semántica válida de fallos para derivar métricas de fiabilidad.

## Límites y decisiones abiertas

- No hay baseline validado, tendencia real ni historial confirmado de fallos/detección.
- No se han acordado criterios locales para declarar eficacia, mantener o cambiar una estrategia, o revisar intervalos.
- No están confirmadas la autoridad responsable, el workflow de revisión ni su periodicidad.
- El resultado ilustrado es **mantener la revisión OPEN y solicitar evidencia**. No representa una decisión registrada en el paquete original.
- El plan publicado no se modifica. Una propuesta posterior debe preservar revisión, autoridad, justificación y nueva versión gobernada.
- La secuencia HTML y este mapa son material documental; no demuestran una pantalla o workflow implementado.

## Criterio para avanzar

Cerrar esta revisión requerirá acordar y documentar, al menos: baseline aplicable, fuentes e historial, indicadores y reglas de cálculo, umbrales/criterios de decisión, autoridad de revisión y tratamiento/versionado de cambios. Hasta entonces, el resultado correcto es **evidencia preparada; eficacia pendiente**.
