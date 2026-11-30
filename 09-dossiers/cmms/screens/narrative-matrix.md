# Matriz de narrativa por pantalla — dossier CMMS

**Versión:** 0.1 · 30 de noviembre de 2026  
**Propósito:** convertir el conjunto visual en explicaciones breves, trazables y utilizables al redactar el dossier.  
**Límite:** describe la intención funcional de pantallas objetivo. No afirma que estas pantallas estén implementadas.

## Cómo enlaza la evidencia existente con la experiencia objetivo

| Material de origen | Recorrido / vistas | Relación con el mapa de pantallas objetivo | Etiqueta que debe usar el dossier |
|---|---|---|---|
| AMEF–RCM Experience Center P-101 | 28 etapas agrupadas en cinco bloques | Explica el método que da contexto a AS-02, REL-01 y su handoff conceptual a PMP-02; feedback futuro se conecta con WO-04 y revisión | **Demo funcional y didáctica — caso realista, no decisión corporativa** |
| Prototype 04 — AMEF + RCM | Landing, workspace, AMEF tree, RCM tree, applicability, review/approval, traceability | Aporta evidencia de exploración UX para el análisis de Reliability Engineering; se reparte dentro de REL-01 y no genera nueve destinos de navegación | **Prototipo funcional — datos y reglas simulados** |
| Functional Lab CMMS | Journey, fixtures y contratos; estado documental reporta runtime no completo | Fuente para evolución de workspace/contratos; no es evidencia de pantallas runtime completas | **Diseño/contrato en elaboración** |
| Conjunto CMMS v0.1 | 13 láminas, 20 marcos | Propone la experiencia objetivo de extremo a extremo, incluyendo áreas no cubiertas por el prototipo AMEF–RCM | **Concepto de experiencia objetivo — no implementado** |

### Relación entre los cinco bloques didácticos y la propuesta

| Bloque del recorrido P-101 | Qué entiende el usuario | Pantallas objetivo relacionadas | Handoff que se explica |
|---|---|---|---|
| 1. Comprender el problema (etapas 1–6) | Límites y contexto del activo, funciones, fallos funcionales, modos de fallo y evidencia | AS-02; REL-01 / WS-01 y WS-02 | El contexto del activo y la evidencia alimentan el análisis de ingeniería |
| 2. Evaluar el riesgo (etapas 7–11) | Efectos, consecuencias, perfil de riesgo, controles y excepciones | REL-01 / WS-03 | La valoración es configurable y explicable; no se presupone una matriz universal |
| 3. Tomar la decisión RCM (etapas 12–16) | Preguntas RCM, factibilidad, efectividad, P–F y justificación | REL-01 / WS-04 | La persona valida una recomendación respaldada por evidencia; no hay scoring RCM acumulado |
| 4. Convertir la decisión en un plan (etapas 17–22) | Economía y tarea, intervalo, recursos, alcance y gate del plan | REL-01 / WS-05 a WS-08; PMP-02 | La recomendación se entrega a revisión gobernada del plan; la autoridad de publicación sigue pendiente de cierre |
| 5. Gobernar y mejorar (etapas 23–28) | Trazabilidad, calidad, revisión, versión, efectividad y mejora | REL-01 / WS-07 a WS-09; PMP-02; WO-04 | La evidencia real puede proponer una revisión; no cambia por sí sola una versión publicada |

## Explicación por lámina

| Lámina / ID | Usuario y tarea | Qué debe explicar la pantalla | Decisión humana frente a respuesta del sistema | Salida y relación siguiente | Estado que debe comunicar |
|---|---|---|---|---|---|
| 01 · OPS-01 Operations Overview | Responsable o planner: orientarse en el trabajo pendiente | Una entrada al trabajo del proyecto, planes y excepciones que requieren revisión | La persona prioriza; el sistema organiza datos autorizados y navegación | Abrir activo, plan u orden según la referencia | **Propuesta**. No mostrar KPIs, volúmenes o ahorros sin fuente |
| 02 · AS-01 Asset Register | Usuario de mantenimiento: localizar un activo | Búsqueda y jerarquía con identidad estable | La persona selecciona; la vista resuelve contexto y conserva filtros | AS-02 mediante AssetCode | **Vista objetivo** basada en contrato; runtime no acreditado |
| 02 · AS-02 Asset Detail | Ingeniero/planner: entender activo y contexto | Identidad, ubicación, función y referencias relacionadas | El sistema presenta datos del dominio Asset; el usuario elige la acción siguiente | REL-01, PMP-01 o WO-02 usando referencias estables | **Vista objetivo**; no atribuir al activo propiedad de órdenes/planes |
| 03 · AS-03 Asset Structure | Usuario de activos: revisar estructura y relaciones | Relación padre/hijo y activos relacionados según fuente | El usuario inspecciona; no se infieren relaciones por selección | Navegar a activo relacionado o AS-02 | **Vista objetivo**; relaciones deben tener fuente |
| 03 · AS-04 Asset History | Ingeniero/supervisor: reconstruir antecedentes | Eventos, ejecuciones, findings y revisiones trazables | El sistema lista hechos registrados; el usuario interpreta | Abrir el objeto de origen | **Vista objetivo**; no inventar fechas/eventos |
| 04 · REL-01 Reliability Engineering | Reliability Engineer: justificar qué mantenimiento necesita el activo | Workbench con WS-01…WS-09; función/fallo/evidencia → riesgo → árbol RCM → recomendación → revisión | El sistema ordena evidencia y aplica reglas configuradas; la persona confirma análisis y decisión | MaintenanceRecommendation hacia PMP-02 | **Contrato/journey objetivo**. Workspace único con pasos internos; AMEF wizard no comprometido |
| 05 · MSL-01 Standards Library | Ingeniero: descubrir y comparar fuentes | Catálogo versionado por equipo, origen y cobertura | El sistema propone fuentes candidatas; especialista confirma relevancia | MSL-02 o PMP-02 | **Fuente normalizada documentada**; adopción por proyecto pendiente |
| 05 · MSL-02 Standard Detail | Ingeniero: entender una revisión | Contenido, procedencia, versión y cobertura del estándar | El usuario decide aplicabilidad; master publicado es de solo lectura | PMP-02 con decisión/provenance | **Consulta objetivo**; no editar fuente publicada |
| 05 · MSL-03 Job Plan Detail | Planner: consultar preparación reusable | Operaciones, recursos y herramientas de la revisión | El usuario decide referencia; no confundir Job Plan con frecuencia | PMP-02 o paquete de ejecución WO-02 | **Consulta objetivo**; Procedure/Checklist solo si existe artefacto gobernado separado |
| 06 · PMP-01 Project Maintenance Plans | Planner: consultar cobertura y revisiones del proyecto | Planes y estado/versiones con excepciones | La persona abre una revisión; la pantalla no aprueba ni materializa trabajo por consultar | PMP-02 para edición/revisión; PMP-T01 para previsión | **Vista objetivo**; adopción MSL-G03 pendiente |
| 07 · PMP-02 Project Maintenance Plan Review | Especialista y autoridad: preparar y revisar un plan | Fuentes, actividades, intervalos, recursos, overrides, razones y gates | Persona con autoridad aprueba decisiones; sistema compara y valida completitud | Nueva versión gobernada hacia PMP-01 y Triggering | **Concepto UX**; contrato de adopción/publicación y autoridad deben cerrarse |
| 07 · PMP-T01 Triggers & Forecast | Planner: entender por qué y cuándo se prevé trabajo | Policy, State, ForecastOccurrence, MaintenanceOccurrence, ReleaseAt y DueAt | El sistema explica previsión/ocurrencia; visualizar no crea una WO | WO existente o vuelta al plan | **Contrato de lectura**; no crear órdenes por abrir la vista ni materializar vida completa |
| 08 · WO-01 Work Orders Control Center | Planner/supervisor: buscar y priorizar órdenes | Estado canónico, origen y contexto de vencimiento | La persona prioriza; la pantalla no introduce estados nuevos ni crea acción sin contrato | WO-02; relación con SCH-01 | **Contrato target**; gate de runtime pendiente |
| 09 · WO-02 Work Order Detail | Planner/supervisor/ejecutor: entender alcance y preparación | Origen, activo, Job Plan, documentos, materiales, assignment y restricciones | La persona revisa readiness; permisos operativos se gestionan en frontera externa | WO-03 o SCH-01 | **Contrato documentado**; PTW/LOTO no se presenta como integrado |
| 10 · SCH-01 Backlog & Scheduling Board | Planner/scheduler: asignar trabajo a una ventana | Backlog, capacidad/restricciones y asignación con revisión | La persona confirma asignación y resuelve conflictos; no se cambia obligación original | SCH-T01 y WO-02/WO-03 | **Contrato benchmarked**; validación operativa local pendiente |
| 10 · SCH-T01 Readiness & Assignment | Planner: comprobar preparación concreta | Materiales, herramientas, personal, ventana y restricciones | Persona resuelve/justifica bloqueos; sistema presenta evidencia y assessment | ScheduleAssignment / ScheduleRevision | **Vista interna propuesta**; DueAt y Job Plan permanecen sin cambio al reprogramar |
| 11 · WO-03 Work Execution | Ejecutor: realizar trabajo y registrar feedback | Operaciones, actuals, lecturas, adjuntos y findings | El ejecutor registra hechos observados; el sistema mantiene vínculo al package y revisión | WO-04; finding puede abrir proceso correctivo gobernado | **Contrato documentado**; validación operativa local pendiente |
| 11 · WO-T01 Digital Checksheet | Ejecutor: completar pasos/checklist asociados | Respuestas, mediciones y evidencia por operación | La persona registra el resultado; la interfaz preserva contexto de la revisión | Feedback en WO-03 | **Workspace interno propuesto**; sin promesa de offline o módulo de inspección autónoma |
| 12 · WO-04 Technical Closure | Planner/supervisor autorizado: comprobar feedback antes del cierre técnico | Completitud, actuals, findings y follow-up | Persona acepta, devuelve o waiver motivado; el sistema conserva trazabilidad | Triggering feedback, reporting o nueva revisión de ingeniería | **Contrato target**; separado del cierre financiero |
| 13 · INV-01 Spare Parts & Inventory | Almacén/planner: consultar disponibilidad y suministro | Búsqueda de partes, almacén, disponibilidad y reservas | Futuras acciones dependerán de contrato y autoridad de inventario | WO-02/SCH-01 | **Futuro**; ownership y transacciones no aprobados |
| 13 · INV-02 Spare Part Detail | Almacén/planner: entender una parte | Compatibilidad, saldo, reservas y movimientos | El sistema solo mostrará información cuando exista fuente y contrato autorizado | Regreso a INV-01 o WO-02 | **Futuro**; no mostrar cantidades ni integración ficticias |

## Convenciones de narrativa

- Usar **“demuestra”** solo para comportamiento observado durante la demo o el prototipo correspondiente, indicando cuál.
- Usar **“propone”** o **“diseño objetivo”** para las 13 láminas conceptuales.
- Usar **“futuro”** para inventory y toda capacidad sin contrato o decisión aprobada.
- Separar recomendación del sistema y decisión humana en cada paso de ingeniería y gobierno.
- Presentar el Experience Center como recurso para entender método y recorrido, no como prueba de aprobación corporativa.
- No narrar la vista de forecast como generadora de órdenes, ni la programación como cambio de DueAt, ni el cierre técnico como cierre financiero.
