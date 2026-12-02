# Mapa escenario-pantalla E2E-04 — hallazgo con seguimiento correctivo

**Versión:** 1.0 · 2 de diciembre de 2026  
**Estado:** secuencia conceptual preparada sobre WM-G05 y una variante sintética del caso P-101. Revisión funcional formal pendiente.  
**Propósito:** mostrar cómo una observación de ejecución puede abrir una rama correctiva independiente y mantener la trazabilidad hasta el cierre técnico.

## Fuentes de referencia

- [Registro de escenarios CMMS](../scenarios/SCENARIO_REGISTER_V1.md)
- [Variante sintética P-101 con hallazgo](../scenarios/cases/E2E04_P101_SYNTHETIC_FINDING_V1.json)
- [Secuencia visual E2E-04](scenario-screen-sequence-e2e-04.html)
- [Contrato de feedback y calidad del dato WM-G05](../../../02-functional/process-model/work-management-execution-feedback-contract-v1.0.md)
- [Descubrimiento funcional de Work Management](../../../02-functional/process-model/work-management-discovery.md)
- [Decisiones funcionales CMMS](../../../05-meetings/decisions/DECISION_REGISTER.md)
- [Catálogo visual CMMS](cmms-screen-set-v0.1.html)

## Principios respaldados por contrato

- ExecutionFinding registra una observación vinculada a la orden de origen, activo y momento.
- El planner decide explícitamente si un hallazgo requiere una orden correctiva de seguimiento.
- La relación es ExecutionFinding → FollowUpWorkOrderLink → WorkOrder(type=CORRECTIVE).
- La preventiva no amplía silenciosamente su alcance para absorber una reparación nueva.
- Agrupar hallazgos exige una acción explícita y mantener los vínculos a los hallazgos fuente.
- El cierre técnico valida feedback, hallazgos y seguimiento pendiente; las reglas son configurables.
- El ciclo de estados de WO está definido en WM-G05, pero no equivale a aprobación de un flujo operativo local.

## Recorrido visual

| Paso | Pantalla conceptual | Acción | Salida | Naturaleza |
|---|---|---|---|---|
| 1 | WO-03 / WO-T01 | Registrar observación y marcar que requiere seguimiento | ExecutionFinding asociado a la preventiva | Variante sintética; no modifica el paquete original P-101 |
| 2 | Revisión del hallazgo | El planner decide explícitamente crear seguimiento separado | Decisión humana y razón; diagnóstico, prioridad y autorización permanecen abiertos | Interacción propuesta, sin rol local aprobado |
| 3 | WO-01 / WO-02 | Crear la WO tipo CORRECTIVE y relacionarla con el hallazgo | FollowUpWorkOrderLink trazable; la preventiva mantiene su propio scope | La relación y la separación de scope tienen respaldo contractual |
| 4 | WO-02 / WO-03 | Preparar, ejecutar y enviar feedback de la correctiva | Estados y tiempos sintéticos según el ciclo WM-G05 | No se especifica técnica de reparación ni permiso externo |
| 5 | WO-04 | Validar y cerrar técnicamente el ejemplo | WorkOrderClosure y vínculo conservado; coste/finanzas fuera de alcance | Datos didácticos, no cierre operativo real |

## Caso sintético alternativo

El paquete P-101 original usado en E2E-01 tiene findings vacío y cierra sin seguimiento. E2E-04 usa una **variante narrativa independiente** del mismo activo y la misma WO visible: cambia el resultado de ejecución para ilustrar el camino con hallazgo. No debe mezclarse con E2E-01 ni sobrescribir sus datos.

La observación se limita a “acumulación de lubricante” y no atribuye causa, severidad, riesgo o instrucción técnica. El ejemplo deja diagnóstico, prioridad y autorización sin resolver. La creación del vínculo correctivo es una decisión explícita sintética del planner, no una automatización.

## Límites de afirmación y dependencias abiertas

- Diagnóstico/triage, prioridad, requisitos obligatorios de creación, autoridad de autorización y estados de intake requieren definición local.
- Los códigos DEMO_OBSERVATION y DEMO_REQUIRES_FOLLOW_UP del paquete son etiquetas de fixture; no existe un catálogo local aprobado de tipos/estados de hallazgo. El catálogo local de ClosureResultCode y el ciclo de estados del FollowUpWorkOrderLink tampoco están definidos.
- El ciclo general de WorkOrder está respaldado por contrato; preparación/capacidad/calendarios y permisos operativos locales no están validados.
- No se incluyen instrucciones de reparación, materiales, costes, PTW/LOTO ni integración de permisos.
- HTML y datos del caso son prototipos documentales; no demuestran una app, flow o integración ejecutada.

## Siguiente control

Para convertir el recorrido en una secuencia aceptable del workflow local hay que acordar qué campos y decisiones bloquean la creación de la correctiva, quién puede autorizarla, cómo se determina la prioridad y qué evento resuelve el vínculo de seguimiento. Después se podrá revisar el camino completo con Planning, Mantenimiento y Operaciones.
