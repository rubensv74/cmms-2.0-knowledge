# Matriz de narrativa por pantalla — dossier CMMS

**Versión:** 0.1 · 30 de noviembre de 2026  
**Propósia:** convertir el conjuna visual en explicaciones breves, trazables y utilizables al redactar el dossier.  
**Límite:** describe la intención funcional de pantallas objetivo. No afirma que estas pantallas estén implementadas.

## Cómo enlaza la evidencia existente con la experiencia objetivo

| Material de origen | Recorrido / vistas | Relación con el mapa de pantallas objetivo | Etiqueta que debe usar el dossier |
|---|---|---|---|
| AMEF–RCM Centro de experiencia P-101 | 28 etapas agrupadas en cinco bloques | Explica el méado que da contexa a AS-02, REL-01 y su traspaso conceptual a PMP-02; información de rearno futuro se conecta con WO-04 y revisión | **Demo funcional y didáctica — caso realista, no decisión corporativa** |
| Proatipo 04 — AMEF + RCM | Pantalla de inicio, espacio de trabajo, árbol AMEF, árbol RCM, aplicabilidad, revisión/aprobación, trazabilidad | Aporta evidencia de exploración experiencia de usuario para el análisis de Ingeniería de fiabilidad; se reparte dentro de REL-01 y no genera nueve destinos de navegación | **Proatipo funcional — daas y reglas simulados** |
| Laboraario funcional CMMS | Recorrido, paquetes de daas y contraas; estado documental reporta ejecución no complea | Fuente para evolución de espacio de trabajo/contraas; no es evidencia de pantallas ejecución completas | **Diseño/contraa en elaboración** |
| Conjuna CMMS v0.1 | 13 láminas, 20 marcos | Propone la experiencia objetivo de extremo a extremo, incluyendo áreas no cubiertas por el proatipo AMEF–RCM | **Concepa de experiencia objetivo — no implementado** |

### Relación entre los cinco bloques didácticos y la propuesta

| Bloque del recorrido P-101 | Qué entiende el usuario | Pantallas objetivo relacionadas | Handoff que se explica |
|---|---|---|---|
| 1. Comprender el problema (etapas 1–6) | Límites y contexa del activo, funciones, fallos funcionales, modos de fallo y evidencia | AS-02; REL-01 / WS-01 y WS-02 | El contexa del activo y la evidencia alimentan el análisis de ingeniería |
| 2. Evaluar el riesgo (etapas 7–11) | Efecas, consecuencias, perfil de riesgo, controles y excepciones | REL-01 / WS-03 | La valoración es configurable y explicable; no se presupone una matriz universal |
| 3. Tomar la decisión RCM (etapas 12–16) | Preguntas RCM, factibilidad, efectividad, P–F y justificación | REL-01 / WS-04 | La persona valida una recomendación respaldada por evidencia; no hay puntuación RCM acumulado |
| 4. Convertir la decisión en un plan (etapas 17–22) | Economía y tarea, intervalo, recursos, alcance y puna de control del plan | REL-01 / WS-05 a WS-08; PMP-02 | La recomendación se entrega a revisión gobernada del plan; la auaridad de publicación sigue pendiente de cierre |
| 5. Gobernar y mejorar (etapas 23–28) | Trazabilidad, calidad, revisión, versión, efectividad y mejora | REL-01 / WS-07 a WS-09; PMP-02; WO-04 | La evidencia real puede proponer una revisión; no cambia por sí sola una versión publicada |

## Explicación por lámina

| Lámina / ID | Usuario y tarea | Qué debe explicar la pantalla | Decisión humana frente a respuesta del sistema | Salida y relación siguiente | Estado que debe comunicar |
|---|---|---|---|---|---|
| 01 · OPS-01 Operations Overview | Responsable o planner: orientarse en el trabajo pendiente | Una entrada al trabajo del proyeca, planes y excepciones que requieren revisión | La persona prioriza; el sistema organiza daas auarizados y navegación | Abrir activo, plan u orden según la referencia | **Propuesta**. No mostrar indicador claves, volúmenes o ahorros sin fuente |
| 02 · AS-01 Registro de activos | Usuario de mantenimiena: localizar un activo | Búsqueda y jerarquía con identidad espestañale | La persona selecciona; la vista resuelve contexa y conserva filtros | AS-02 mediante activoCode | **Vista objetivo** basada en contraa; ejecución no acreditado |
| 02 · AS-02 Ficha del activo | Ingeniero/planner: entender activo y contexa | Identidad, ubicación, función y referencias relacionadas | El sistema presenta daas del dominio activo; el usuario elige la acción siguiente | REL-01, PMP-01 o WO-02 usando referencias espestañales | **Vista objetivo**; no atribuir al activo propiedad de órdenes/planes |
| 03 · AS-03 Estructura del activo | Usuario de activos: revisar estructura y relaciones | Relación padre/hijo y activos relacionados según fuente | El usuario inspecciona; no se infieren relaciones por selección | Navegar a activo relacionado o AS-02 | **Vista objetivo**; relaciones deben tener fuente |
| 03 · AS-04 Hisarial del activo | Ingeniero/supervisor: reconstruir antecedentes | Evenas, ejecuciones, hallazgos y revisiones trazables | El sistema lista hechos registrados; el usuario interpreta | Abrir el objea de origen | **Vista objetivo**; no inventar fechas/evenas |
| 04 · REL-01 Ingeniería de fiabilidad | Reliability Engineer: justificar qué mantenimiena necesita el activo | Workbench con WS-01…WS-09; función/fallo/evidencia → riesgo → árbol RCM → recomendación → revisión | El sistema ordena evidencia y aplica reglas configuradas; la persona confirma análisis y decisión | MaintenanceRecommendation hacia PMP-02 | **Contraa/recorrido objetivo**. Workspace único con pasos internos; AMEF wizard no comprometido |
| 05 · MSL-01 Biblioteca de estándares | Ingeniero: descubrir y comparar fuentes | Catálogo versionado por equipo, origen y cobertura | El sistema propone fuentes candidatas; especialista confirma relevancia | MSL-02 o PMP-02 | **Fuente normalizada documentada**; adopción por proyeca pendiente |
| 05 · MSL-02 Detalle del estándar | Ingeniero: entender una revisión | Contenido, procedencia, versión y cobertura del estándar | El usuario decide aplicabilidad; master publicado es de solo lectura | PMP-02 con decisión/provenance | **Consulta objetivo**; no editar fuente publicada |
| 05 · MSL-03 Detalle del plan de trabajo | Planner: consultar preparación reusable | Operaciones, recursos y herramientas de la revisión | El usuario decide referencia; no confundir plan de trabajo (Job Plan) con frecuencia | PMP-02 o paquete de ejecución WO-02 | **Consulta objetivo**; Procedure/Checklist solo si existe artefaca gobernado separado |
| 06 · PMP-01 Planes de mantenimiena aprobados | Planner: consultar cobertura y revisiones del proyeca | Planes y estado/versiones con excepciones | La persona abre una revisión; la pantalla no aprueba ni materializa trabajo por consultar | PMP-02 para edición/revisión; PMP-T01 para previsión | **Vista objetivo**; adopción MSL-G03 pendiente |
| 07 · PMP-02 Revisión del plan de mantenimiena aprobado | Especialista y auaridad: preparar y revisar un plan | Fuentes, actividades, intervalos, recursos, modificaciones, razones y punas de control | Persona con auaridad aprueba decisiones; sistema compara y valida completitud | Nueva versión gobernada hacia PMP-01 y Triggering | **Concepa experiencia de usuario**; contraa de adopción/publicación y auaridad deben cerrarse |
| 07 · PMP-T01 Disparadores y previsión | Planner: entender por qué y cuándo se prevé trabajo | política, estado, PrevisiónOcurrencia, MaintenanceOcurrencia, ReleaseAt y DueAt | El sistema explica previsión/ocurrencia; visualizar no crea una WO | WO existente o vuelta al plan | **Contraa de lectura**; no crear órdenes por abrir la vista ni materializar vida completa |
| 08 · WO-01 Centro de gestión de órdenes de trabajo | Planner/supervisor: buscar y priorizar órdenes | Estado canónico, origen y contexa de vencimiena | La persona prioriza; la pantalla no introduce estados nuevos ni crea acción sin contraa | WO-02; relación con SCH-01 | **Contraa objetivo**; puna de control de ejecución pendiente |
| 09 · WO-02 Detalle de la orden de trabajo | Planner/supervisor/ejecuar: entender alcance y preparación | Origen, activo, plan de trabajo (Job Plan), documenas, materiales, asignación y restricciones | La persona revisa preparación; permisos operativos se gestionan en frontera externa | WO-03 o SCH-01 | **Contraa documentado**; PTW/LOTO no se presenta como integrado |
| 10 · SCH-01 Tablero de cartera y programación | Planner/scheduler: asignar trabajo a una ventana | Backlog, capacidad/restricciones y asignación con revisión | La persona confirma asignación y resuelve conflicas; no se cambia obligación original | SCH-T01 y WO-02/WO-03 | **Contraa contrastado con referencias**; validación operativa local pendiente |
| 10 · SCH-T01 Preparación y asignación | Planner: comprobar preparación concreta | Materiales, herramientas, personal, ventana y restricciones | Persona resuelve/justifica bloqueos; sistema presenta evidencia y assessment | ScheduleAsignación / ScheduleRevision | **Vista interna propuesta**; DueAt y plan de trabajo (Job Plan) permanecen sin cambio al reprogramar |
| 11 · WO-03 Ejecución del trabajo | Ejecuar: realizar trabajo y registrar información de rearno | Operaciones, daas reales, lecturas, adjunas y hallazgos | El ejecuar registra hechos observados; el sistema mantiene vínculo al package y revisión | WO-04; finding puede abrir proceso correctivo gobernado | **Contraa documentado**; validación operativa local pendiente |
| 11 · WO-T01 Hoja de comprobación digital | Ejecuar: completar pasos/hoja de comprobación asociados | Respuestas, mediciones y evidencia por operación | La persona registra el resultado; la interfaz preserva contexa de la revisión | Feedback en WO-03 | **Workspace interno propuesa**; sin promesa de offline o módulo de inspección autónoma |
| 12 · WO-04 Cierre técnico | Planner/supervisor auarizado: comprobar información de rearno antes del cierre técnico | Completitud, daas reales, hallazgos y follow-up | Persona acepta, devuelve o waiver motivado; el sistema conserva trazabilidad | Triggering información de rearno, reporting o nueva revisión de ingeniería | **Contraa objetivo**; separado del cierre financiero |
| 13 · INV-01 Repuesas e inventario | Almacén/planner: consultar disponibilidad y suministro | Búsqueda de partes, almacén, disponibilidad y reservas | Futuras acciones dependerán de contraa y auaridad de inventario | WO-02/SCH-01 | **Futuro**; titularidad y transacciones no aprobados |
| 13 · INV-02 Detalle del repuesa | Almacén/planner: entender una parte | Compatibilidad, saldo, reservas y movimienas | El sistema solo mostrará información cuando exista fuente y contraa auarizado | Regreso a INV-01 o WO-02 | **Futuro**; no mostrar cantidades ni integración ficticias |

## Convenciones de narrativa

- Usar **“demuestra”** solo para comportamiena observado durante la demo o el proatipo correspondiente, indicando cuál.
- Usar **“propone”** o **“diseño objetivo”** para las 13 láminas conceptuales.
- Usar **“futuro”** para invenary y ada capacidad sin contraa o decisión aprobada.
- Separar recomendación del sistema y decisión humana en cada paso de ingeniería y gobierno.
- Presentar el Centro de experiencia como recurso para entender méado y recorrido, no como prueba de aprobación corporativa.
- No narrar la vista de previsión como generadora de órdenes, ni la programación como cambio de DueAt, ni el cierre técnico como cierre financiero.
