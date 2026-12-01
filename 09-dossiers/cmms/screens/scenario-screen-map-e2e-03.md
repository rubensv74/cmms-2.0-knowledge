# Mapa escenario-pantalla E2E-03 — demanda temporal y materialización idempotente

**Versión:** 1.0 · 1 de diciembre de 2026  
**Estado:** secuencia conceptual preparada; basada en TRG-G01 y un paquete sintético. Revisión funcional formal pendiente.  
**Propósito:** explicar el tramo desde la previsión temporal hasta la creación de una única orden de trabajo, separando la ocurrencia persistente del evento DueAt.

## Fuentes de referencia

- [Registro de escenarios CMMS](../scenarios/SCENARIO_REGISTER_V1.md)
- [Caso sintético E2E-03](../scenarios/cases/E2E03_TIME_SYNTHETIC_CASE_PACK_V1.json)
- [Secuencia visual E2E-03](scenario-screen-sequence-e2e-03.html)
- [Contrato de disparadores y supervisión por condición TRG-G01](../../../02-functional/process-model/triggering-condition-monitoring-contract-v0.1.md)
- [Registro del gate TRG-G01](../../../00-governance/audits/2026-10-08-trg-g01.md)
- [Catálogo visual CMMS](cmms-screen-set-v0.1.html)

## Recorrido

| Paso | Pantalla conceptual | Acción | Salida | Regla ilustrada |
|---|---|---|---|---|
| 1 | PMP-02 | Revisar el elemento de plan y su política temporal | Actividad vinculada a activo, política R01 y anclaje | La recurrencia pertenece a Triggering, no al Job Plan ni a WorkOrder |
| 2 | PMP-T01 | Consultar la previsión | ForecastOccurrence derivada; no crea demanda operativa | Previsión y ocurrencia persistente son objetos distintos |
| 3 | Triggering · ocurrencias | Evaluar al alcanzar ReleaseAt | Una MaintenanceOccurrence queda RELEASED, asociada al episodio y revisión | La ocurrencia es la demanda persistente entre Triggering y Work Management |
| 4 | WO-01 / WO-02 | Materializar y repetir la evaluación | Una orden preventiva conserva origen, revisión, ReleaseAt y DueAt; el reintento devuelve los mismos registros | Idempotencia por elemento de plan + versión de política + episodio |
| 5 | WO-02 / auditoría | Alcanzar DueAt | Un MaintenanceDueEvent append-only documenta el límite; no se crea otra orden | DueEvent es evidencia temporal, no el objeto primario de trabajo |

## Hechos del contrato y datos del ejemplo

TRG-G01 establece que una orden puede materializarse antes de DueAt; que la previsión es derivada; que MaintenanceOccurrence es la demanda persistente; y que el límite DueAt se registra mediante MaintenanceDueEvent. También exige evitar más de una ocurrencia abierta para el mismo elemento de plan, versión de política y episodio salvo una regla explícita de reemisión.

Los valores del recorrido (30 días, fechas, identificadores, B-204 y WO-3204) son completamente sintéticos. Se eligieron para explicar el contrato y no son una política local aprobada.

## Alcance no cubierto

- La secuencia desarrolla la rama TIME, no las ramas METER o CONDITION.
- METER requiere fuente de lectura, tipo COUNTER, baseline y delta validados localmente.
- CONDITION requiere fuente de medición, umbrales, reinicio/clear y reglas contra duplicados validados.
- No se representa calendario/capacidad de programación, ejecución ni cierre técnico.
- El HTML no demuestra ejecución de flows, persistencia o integración.

## Lectura del usuario

El usuario puede consultar cuándo se prevé la tarea sin generar una orden. Al alcanzar la ventana de liberación, el sistema conserva una ocurrencia y permite entregar la demanda a Work Management. Un reintento no duplica el trabajo, y el vencimiento posterior añade evidencia de auditoría sin fabricar una segunda orden.

## Siguiente control

Para elevar esta secuencia de explicación contractual a evidencia local se requieren pruebas runtime de evaluación y materialización idempotente, incluida respuesta a reintentos, errores funcionales y errores de conector. El gate técnico vigente para flows sigue siendo PA-G01-RUNTIME-MIN; este trabajo documental no lo sustituye.
