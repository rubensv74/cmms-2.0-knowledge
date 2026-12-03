# Lote 04 — Previsión, programación, ejecución y cierre

**IDs del inventario provisional:** APP-08 a APP-11  
**Experiencias canónicas propuestas:** PMP-T01, SCH-01, WO-03 y WO-04  
**Capacidades:** C04 — Triggering; C05 — Planning & Scheduling; C06 — Execution & Feedback; C07 — Technical Closure / Effectiveness handoff  
**Versión:** 0.1 · **Fecha:** 3 de diciembre de 2026  
**Estado:** contratos de diseño y referencias visuales conceptuales basadas en CMMS-E2E-01. No son ejecución integrada, permiso operativo, aprobación local ni evidencia de funcionamiento en Power Apps Studio.

## 1. Objetivo del lote

Seguir una orden preventiva P-101 desde previsión, liberación y vencimiento hasta preparación, programación, ejecución y cierre técnico. La finalidad es separar hechos de dominio que suelen confundirse: ForecastAt / ReleaseAt / DueAt; readiness / lifecycle de WO; ventana programada / actuals; cierre técnico / cierre financiero / eficacia.

**Criterio de éxito:** se sigue una sola WO a través de cuatro experiencias; cada fecha y estado conserva su semántica; la persona entiende que plan, política, asignación, ejecución y cierre son solo narrativos. No se declaran política temporal local, capacidad/calendario operativo, permisos, ejecución real ni eficacia.

## 2. Fuentes, autoridad y separación de fixtures

| Fuente | Uso |
|---|---|
| Screen Map V1 | PMP-T01 interna; SCH-01 principal; WO-03 y WO-04 secundarias; WO-T01 interna de WO-03. |
| CMMS-E2E-01 / P101_SYNTHETIC_CASE_PACK_V1 | Hilo narrativo P-101 con plan, fechas, WO, asignación, feedback y cierre sintéticos. Estado `SYNTHETIC_DEMO_ONLY`. |
| TRG-G01 | Forecast derivado, occurrence persistente, separación de ReleaseAt/DueAt e idempotencia. |
| WM-G03 | Readiness, calendarios/capacidad, ScheduleAssignment y revisiones; no cambiar DueAt ni JobPlanRevision al reprogramar. |
| WM-G02 / WM-G05 | ExecutionPackage por referencia, lifecycle de WO, actuals, findings, feedback y cierre técnico. |
| E2E-03 | Variante distinta de Unidad de demostración B para explicar idempotencia y MaintenanceDueEvent. No se mezcla en estas pantallas P-101. |
| E2E-04 / E2E-05 | Variantes narrativas independientes de P-101: hallazgo correctivo y revisión OPEN. No alteran E2E-01. |

**Separación crítica:** el lote anterior APP-05–07 usa el caso candidato `P101-AMEF-RCM-001` en estado vacío, sin estándar autorizado ni plan. E2E-01 usa el paquete separado `CMMS-DEMO-P101-001`, con plan y WO publicados solo dentro del relato. No combinar sus estados, identificadores, aprobaciones ni datos. La publicación del plan y el cierre de E2E-01 son simulados; `localApprovalStatus = OPEN`.

Los IDs APP-08–11 son candidatos del dossier, no equivalencias definitivas de navegación. La interfaz se presenta en inglés y el contrato de diseño en español.

## 3. Mapeo canónico

| ID provisional | Experiencia canónica | Tipo | Alcance del marco |
|---|---|---|---|
| APP-08 | PMP-T01 — Triggers & Forecast | INTERNA de PMP-01/PMP-02 | Vista temporal de solo lectura; no es módulo independiente ni crea demanda por abrirla. |
| APP-09 | SCH-01 — Backlog & Scheduling Board | PRINCIPAL | Consulta de backlog, readiness y ventana. El concepto usa una sola asignación sintética. |
| APP-10 | WO-03 — Work Execution Workspace | SECUNDARIA; WO-T01 INTERNA | Snapshot del feedback enviado en `EXECUTION_COMPLETE`; no pretende cubrir todo el trabajo del ejecutor en una imagen. |
| APP-11 | WO-04 — Technical Closure | SECUNDARIA bajo WO-02 | Revisión del cierre técnico simulado; no es una pantalla de revisión de eficacia. |

La revisión de eficacia sigue como destino conceptual interno de REL-01/PMP-02 en E2E-05; no se añade una pantalla autónoma ni se concluye eficacia desde WO-04.

## 4. APP-08 — Triggers & Forecast (PMP-T01)

**Tarea:** comprender cuándo se proyecta una intervención, cuándo se libera demanda y cuál es su fecha requerida, comprobando si hay una WO vinculada.  
**Arquetipo:** panel temporal interno del plan, de solo lectura.  
**Estado:** política TIME sintética con validación local OPEN; occurrence y WO solo de escenario.

| Dato | Fuente E2E-01 | Presentación y límite |
|---|---|---|
| PlanVersionId | DEMO-PMP-P101-001-V01 | “Scenario only”; no equivale a aprobación real. |
| MaintenanceActivity | DEMO-MA-P101-VIB-001 | Registrar vibración global/espectro y temperatura del rodamiento. |
| Regla | TIME · 21 días · FIXED_SCHEDULE; anchor 01 Oct 2026 | Candidata sintética; `businessPolicyValidation = OPEN`; la UI no recalcula. |
| ForecastAt | 22 Oct 2026, 00:00 | Fecha proyectada; mostrarla no materializa una WO. |
| ReleaseAt | 08 Oct 2026, 00:00 | Límite desde el que puede liberarse/materializarse demanda. |
| DueAt | 22 Oct 2026, 23:59 | Obligación temporal, distinta del release y del horario de programación. |
| WO vinculada | WO-2041, PREVENTIVE; PLANNING al materializarse en ReleaseAt | Navegar a una orden ya representada por el paquete; no crear otra. |

El eje visual ordena ReleaseAt (8 Oct) → ForecastAt (22 Oct, 00:00) → DueAt (22 Oct, 23:59). La secuencia conceptual de dominio sigue siendo forecast derivado → release/occurrence persistente → due/auditoría; el gráfico de fechas se ordena cronológicamente. E2E-01 no aporta un `MaintenanceDueEvent` adicional ni un estado de occurrence, por lo que no se inventan.

- “Open WO-2041” navega en lectura a WO-02/WO-01 preservando la identidad.
- En este paquete no se habilitan filtros de periodo que aparenten resultados, selección METER/CONDITION, reevaluación, reemisión ni creación de WO.
- METER futuro requeriría MeasurementPoint COUNTER, lectura y baseline; CONDITION necesitaría medición, umbrales, reset y control de duplicados.
- “Sin política” no equivale a “sin ocurrencias”; fallo del motor sería ERROR, no EMPTY.
- UI no calcula intervalos, fechas debidas ni next occurrence; autoridad corresponde al dominio Triggering.

## 5. APP-09 — Backlog & Scheduling Board (SCH-01)

**Tarea:** revisar que una demanda liberada está suficientemente preparada y entender su ventana asignada sin alterar la obligación original.  
**Arquetipo:** tablero de órdenes y revisión de readiness.  
**Estado del concepto:** snapshot sintético de WO-2041 en lectura.

- WO-2041, Preventive, lifecycle `RELEASED_TO_EXECUTION`.
- DueAt 22 Oct 2026, 23:59; programación no lo modifica.
- Ventana DEMO-SA-P101-2041-R01: 19 Oct 2026, 09:00–10:30.
- Readiness `READY_FOR_SCENARIO`; no es permiso, PTW ni regla de producción.
- Analizador y termómetro constan disponibles en el escenario; un técnico placeholder; turno diurno ilustrativo; materiales no requeridos en el relato.
- `plannedLaborHours = 1.2 h` y ventana de 1 h 30 min son magnitudes distintas: esfuerzo planificado frente a tiempo transcurrido asignado.
- Calendario, capacidad, cualificación, ventanas locales y reglas de readiness no están validados. PTW/LOTO queda como frontera externa.

| Acción | Comportamiento |
|---|---|
| Abrir WO-2041 | Navega a WO-02 preservando orden y activo. |
| Filtrar backlog | Consulta futura sobre órdenes autorizadas; no altera estados ni DueAt. No se simulan filtros inexistentes. |
| Revisar readiness | Puede abrir SCH-T01 como vista interna de restricciones/checks; no aprueba el trabajo. |
| Reprogramar | Deshabilitada en el snapshot. Modal futuro propuesto solo con actor autorizado: ventana anterior/nueva, target de asignación, motivo requerido e impacto `BEFORE_DUE`, `AFTER_DUE` o `OVERDUE_ALREADY`. Cancelar conserva; guardar crea ScheduleRevision auditable y no cambia DueAt ni JobPlanRevision. |
| Conflicto de capacidad | No mostrar porcentaje ni “sin conflictos”; no hay calendario/capacidad local acreditada. |

## 6. APP-10 — Work Execution Workspace (WO-03)

**Tarea:** ejecutar una orden liberada con su ExecutionPackage, registrar datos reales y enviar un resultado verificable.  
**Arquetipo:** workspace secundario de ejecución con checklist interno WO-T01.  
**Estado de la referencia:** el paquete muestra la ejecución ya enviada en `EXECUTION_COMPLETE`; por ello, el marco es de revisión y no un formulario activo.

| Campo | Valor E2E-01 | Regla semántica |
|---|---|---|
| ActualStartAt | 19 Oct 2026, 09:05 | Inicio físico sintético; distinto de ScheduleStart 09:00. |
| ActualFinishAt | 19 Oct 2026, 10:20 | Fin físico; distinto de ScheduleFinish 10:30 y cierre técnico 20 Oct 11:00. |
| Tiempo transcurrido | 75 min | Derivado de inicio/fin reales en el relato. |
| Actual labor | 1.25 h | Esfuerzo; no sustituye duración transcurrida. |
| FeedbackCapturedAt | 19 Oct 2026, 10:35 | Captura; lag sintético de 15 min respecto al fin. |
| Result | `COMPLETED_AS_PLANNED` | Resultado reportado; no configura criterio universal de medición. |
| Measurements | Vibración DE 4.8 mm/s; temperatura DE 58 °C | Observaciones sintéticas sin umbral gobernado; no inferir normalidad, alarma ni mejora. |
| Findings / attachments | Vacíos en el paquete | No hay hallazgos/adjuntos en esta variante; no abrir seguimiento correctivo. |

En ejecución activa, el lifecycle de referencia es `RELEASED_TO_EXECUTION → IN_PROGRESS → EXECUTION_COMPLETE`. La primera hora real aceptada registra inicio físico. El ejecutor captura respuestas obligatorias del Job Plan/Checklist, actuals, lecturas, hallazgos y resultado. Al enviar se validan secuencia temporal, obligatoriedad y evidencia conforme a reglas configuradas. Este paquete no define qué respuestas de medición son obligatorias ni un threshold; no se inventan.

Una captura futura de hallazgo debería recoger descripción, momento, origen y referencia a operación cuando aplique. Si requiere reparación, el scope preventivo no se amplía silenciosamente: el planner decide el vínculo FollowUpWorkOrderLink y la rama correctiva requiere contrato local de diagnóstico/prioridad/autorización. E2E-04 es una variante separada.

Estados de edición, guardado, reintento y adjunto quedan `TO_VALIDATE` para runtime. La imagen actual solo permite navegación “Review technical closure”; no muestra enviar feedback, crear finding, arrancar WO o acción productiva por rol.

## 7. APP-11 — Technical Closure (WO-04)

**Tarea:** validar feedback y registrar cierre técnico, separado de cierre financiero y revisión de eficacia.  
**Arquetipo:** secundaria de WO-02 con lista de validación y trazabilidad.  
**Estado mostrado:** WO-2041 `TECHNICALLY_CLOSED`; DEMO-WOC-P101-2041; 20 Oct 2026, 11:00; decisión `ACCEPTED_IN_SCENARIO_ONLY`.

Comprobaciones: resultado registrado; actual start/finish coherentes; respuestas requeridas completas para el ejemplo; ningún hallazgo pendiente de seguimiento. Se muestran “Validated in scenario”, no firma o autoridad real. Cierre financiero `OUT_OF_SCOPE`.

Cuando una WO real llegue a `EXECUTION_COMPLETE`, WO-04 debe mostrar datos faltantes, resultado, respuestas, actuals, findings y follow-ups. El cierre puede bloquearse por timestamps inválidos, datos obligatorios incompletos o hallazgos de reparación sin vínculo/waiver permitido. Una exención requiere razón y autoridad configurable. Antes de guardar se propone confirmación con validaciones/estado de datos; no está habilitada por el screenshot. Después, correcciones requieren razón y auditoría, no overwrite silencioso.

El cierre técnico aceptado alimenta TriggerState solo con actual finish aceptado conforme a TRG-G01/WM-G05. No significa eficacia, cierre financiero ni cambio de plan. E2E-05 mantiene la revisión `OPEN`, sin baseline ni conclusión, y no tiene pantalla autónoma aquí.

## 8. Permisos, errores y recuperación

- Planner, scheduler, executor y validator son responsabilidades funcionales, no roles de seguridad autorizados.
- Permisos productivos `NOT_DEFINED`; para habilitar runtime faltan actor, acción, scope, autoridad, auditoría y efecto persistente definidos.
- E2E-01 es read-only. Navegar no crea revisión, orden, programación, feedback o cierre.
- Separar `EMPTY`, `NOT_AVAILABLE`, `ERROR`, `STALE` y `BLOCKED`; no sustituir fallo de carga por cero u observación “normal”.
- Mantener WO/contexto al volver. Antes de una edición futura, indicar dirty state, cancelar/continuar y detectar conflicto de revisión. No existe edición persistente en esta demo.
- Error de timestamp bloquea submit/cierre con campo y regla; no corregir automáticamente.
- Las medidas sin umbral son informativas; el color no determina alarma o aceptación.

## 9. Transiciones

| Origen | Acción | Gate | Destino | Efecto |
|---|---|---|---|---|
| PMP-01/PMP-02 | Abrir Triggers & Forecast | Contexto de plan/activo | PMP-T01 / APP-08 | Consulta; no evalúa ni crea demanda. |
| PMP-T01 | Abrir WO-2041 | WO referenciada por el paquete | WO-02 | Navega con la identidad preservada. |
| WO-01 | Revisar preparación | WO liberada y scope | SCH-01/SCH-T01 / APP-09 | Consulta readiness/ventana; no cambia DueAt. |
| SCH-01 | Abrir orden | WO-2041 identificada | WO-02 | No modifica asignación. |
| WO-02 | Abrir ejecución | Estado liberado y permiso futuro | WO-03/WO-T01 / APP-10 | Fixture actual muestra feedback completado. |
| WO-03 | Review technical closure | `EXECUTION_COMPLETE` | WO-04 / APP-11 | Navegación; no envía ni cierra por sí misma. |
| WO-04 | Volver a WO-2041 | Siempre | WO-02 | Conserva contexto; no muta cierre. |
| WO-04 | Ir a eficacia | E2E-05 separado; criterios/autoridad abiertos | REL-01/PMP-02 | Revisión sigue OPEN; sin conclusión/cambio. |

## 10. Criterios de aceptación

1. APP-08 respeta ReleaseAt 08 Oct 00:00, ForecastAt 22 Oct 00:00 y DueAt 22 Oct 23:59, con orden cronológico visible.
2. APP-08 separa forecast derivado, occurrence persistente y WO; no inventa MaintenanceDueEvent.
3. APP-09 muestra una WO, su ventana 19 Oct 09:00–10:30 y DueAt sin cambios; readiness no es autorización.
4. Planned labor 1.2 h, ventana 1 h 30 min, elapsed 75 min y actual labor 1.25 h siguen diferenciados.
5. APP-10 presenta las dos medidas como sintéticas y sin threshold; no hay alarma, diagnóstico ni finding.
6. APP-10 es snapshot `EXECUTION_COMPLETE`, no input live.
7. APP-11 separa cierre técnico, financiero y eficacia; no crea pantalla de eficacia ni cambia plan.
8. E2E-01 no se mezcla con fixture vacía APP-05–07 ni variantes E2E-03/04/05.
9. Rutas conservan identidad; referencias son lectura y no activan acciones de negocio.
10. Fechas, breadcrumbs, etiquetas y tablas son legibles, sin cortes/solapes.
11. La revisión de imagen no acredita permisos, runtime, implementación Canvas, persistencia, conexión de medidas o aprobación local.

## 11. Referencias visuales

- [APP-08 / PMP-T01 · Triggers & Forecast](../assets/APP-08_Triggers_Forecast_v0.1.png)
- [APP-09 / SCH-01 · Backlog & Scheduling Board](../assets/APP-09_Backlog_Scheduling_v0.1.png)
- [APP-10 / WO-03 · Execution feedback](../assets/APP-10_Work_Execution_v0.1.png)
- [APP-11 / WO-04 · Technical Closure](../assets/APP-11_Technical_Closure_v0.1.png)

**Siguiente gate real:** revisar APP-08–11 con Screen Map V1 y confirmar la variante E2E-01 como storyboard. Capturas auténticas del Centro de experiencia/Functional Lab son validación aparte; no hace falta inventar una pantalla de eficacia para completar este tramo.
