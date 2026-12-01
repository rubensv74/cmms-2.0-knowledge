# Matriz de narrativa por pantalla — dossier CMMS

**Versión:** 0.2 · 1 de diciembre de 2026  
**Propósito:** convertir el conjunto visual en explicaciones breves, trazables y utilizables al redactar el dossier.  
**Límite:** describe la intención funcional de pantallas objetivo. No afirma que estas pantallas estén implementadas.

Para la explicación editorial completa de cada lámina —tarea, entradas, revisión/acciones, resultado esperado, evidencia y límites— consultar las [fichas de pantalla del dossier](fichas-pantalla-v0.1.md). Esta matriz conserva el mapeo funcional entre los marcos individuales, las decisiones humanas, las salidas y la madurez.

## Cómo enlaza la evidencia existente con la experiencia objetivo

Para la secuencia E2E-01, los identificadores y valores de pantalla siguen el [paquete sintético P-101](../scenarios/cases/P101_SYNTHETIC_CASE_PACK_V1.json). El [mapa escenario-pantalla](scenario-screen-map-e2e-01.md) detalla la correspondencia, los alias y los límites; la [secuencia visual E2E-01](scenario-screen-sequence-e2e-01.html) muestra los diez pasos y las acciones del usuario.

| Material de origen | Recorrido / vistas | Relación con el mapa de pantallas objetivo | Etiqueta que debe usar el dossier |
|---|---|---|---|
| AMEF–RCM Centro de experiencia P-101 | 28 etapas agrupadas en cinco bloques | Explica el método que da contexto a AS-02, REL-01 y su traspaso conceptual a PMP-02; información de retorno futuro se conecta con WO-04 y revisión | **Demo funcional y didáctica — caso realista, no decisión corporativa** |
| Prototipo 04 — AMEF + RCM | pantalla de inicio, espacio de trabajo, árbol AMEF, árbol RCM, aplicabilidad, revisión/aprobación, trazabilidad | Aporta evidencia de exploración UX para el análisis de Ingeniería de fiabilidad; se reparte dentro de REL-01 y no genera nueve destinos de navegación | **Prototipo funcional — datos y reglas simulados** |
| Laboratorio funcional CMMS | recorrido, paquetes de datos y contratos; estado documental reporta entorno de ejecución no completo | Fuente para evolución de espacio de trabajo/contratos; no es evidencia de pantallas entorno de ejecución completas | **Diseño/contrato en elaboración** |
| Conjunto CMMS v0.1 | 13 láminas, 20 marcos | Propone la experiencia objetivo de extremo a extremo, incluyendo áreas no cubiertas por el prototipo AMEF–RCM | **Concepto de experiencia objetivo — no implementado** |

### Relación entre los cinco bloques didácticos y la propuesta

| Bloque del recorrido P-101 | Qué entiende el usuario | Pantallas objetivo relacionadas | Traspaso que se explica |
|---|---|---|---|
| 1. Comprender el problema (etapas 1–6) | Límites y contexto del activo, funciones, fallos funcionales, modos de fallo y evidencia | AS-02; REL-01 / WS-01 y WS-02 | El contexto del activo y la evidencia alimentan el análisis de ingeniería |
| 2. Evaluar el riesgo (etapas 7–11) | Efectos, consecuencias, perfil de riesgo, controles y excepciones | REL-01 / WS-03 | La valoración es configurable y explicable; no se presupone una matriz universal |
| 3. Tomar la decisión RCM (etapas 12–16) | Preguntas RCM, factibilidad, efectividad, P–F y justificación | REL-01 / WS-04 | La persona valida una recomendación respaldada por evidencia; no se acumula una puntuación RCM |
| 4. Convertir la decisión en un plan (etapas 17–22) | Economía y tarea, intervalo, recursos, alcance y punto de control del plan | REL-01 / WS-05 a WS-08; PMP-02 | La recomendación se entrega a revisión gobernada del plan; la autoridad de publicación sigue pendiente de cierre |
| 5. Gobernar y mejorar (etapas 23–28) | Trazabilidad, calidad, revisión, versión, efectividad y mejora | REL-01 / WS-07 a WS-09; PMP-02; WO-04 | La evidencia real puede proponer una revisión; no cambia por sí sola una versión publicada |

## Explicación por lámina

| Lámina / ID | Usuario y tarea | Qué debe explicar la pantalla | Decisión humana frente a respuesta del sistema | Salida y relación siguiente | Estado que debe comunicar |
|---|---|---|---|---|---|
| 01 · OPS-01 Resumen de operaciones | Responsable o planificador: orientarse en el trabajo pendiente | Una entrada al trabajo del proyecto, planes y excepciones que requieren revisión | La persona prioriza; el sistema organiza datos autorizados y navegación | Abrir activo, plan u orden según la referencia | **Propuesta**. No mostrar indicadores clave, volúmenes ni ahorros sin fuente |
| 02 · AS-01 Registro de activos | Usuario de mantenimiento: localizar un activo | Búsqueda y jerarquía con identidad estable | La persona selecciona; la vista resuelve contexto y conserva filtros | AS-02 mediante AssetCode | **Vista objetivo** basada en contrato; entorno de ejecución no acreditado |
| 02 · AS-02 Ficha del activo | Ingeniero/planificador: entender activo y contexto | Identidad, ubicación, función y referencias relacionadas | El sistema presenta datos del dominio de activos; el usuario elige la acción siguiente | REL-01, PMP-01 o WO-02 usando referencias estables | **Vista objetivo**; no atribuir al activo propiedad de órdenes/planes |
| 03 · AS-03 Estructura del activo | Usuario de activos: revisar estructura y relaciones | Relación padre/hijo y activos relacionados según fuente | El usuario inspecciona; no se infieren relaciones por selección | Navegar a activo relacionado o AS-02 | **Vista objetivo**; relaciones deben tener fuente |
| 03 · AS-04 Historial del activo | Ingeniero/supervisor: reconstruir antecedentes | Eventos, ejecuciones, hallazgos y revisiones trazables | El sistema lista hechos registrados; el usuario interpreta | Abrir el objeto de origen | **Vista objetivo**; no inventar fechas/eventos |
| 04 · REL-01 Ingeniería de fiabilidad | Ingeniero/a de fiabilidad: justificar qué mantenimiento necesita el activo | Espacio de trabajo único con las etapas WS-01…WS-09; función/fallo/evidencia → riesgo → árbol RCM → recomendación → revisión | El sistema ordena evidencia y aplica reglas configuradas; la persona confirma análisis y decisión | recomendación de mantenimiento (MaintenanceRecommendation) hacia PMP-02 | **Contrato/recorrido objetivo**. Espacio de trabajo único con etapas internas; el asistente AMEF no constituye un compromiso |
| 05 · MSL-01 Biblioteca de estándares | Ingeniero: descubrir y comparar fuentes | Catálogo versionado por equipo, origen y cobertura | El sistema propone fuentes candidatas; especialista confirma relevancia | MSL-02 o PMP-02 | **Fuente normalizada documentada**; adopción por proyecto pendiente |
| 05 · MSL-02 Detalle del estándar | Ingeniero: entender una revisión | Contenido, procedencia, versión y cobertura del estándar | El usuario decide aplicabilidad; la versión maestra publicada es de solo lectura | PMP-02 con decisión/procedencia | **Consulta objetivo**; no editar fuente publicada |
| 05 · MSL-03 Detalle del plan de trabajo | Planificador: consultar preparación reutilizable | Operaciones, recursos y herramientas de la revisión | El usuario decide referencia; no confundir plan de trabajo (Job Plan) con frecuencia | PMP-02 o paquete de ejecución WO-02 | **Consulta objetivo**; procedimiento/lista de comprobación solo si existe un artefacto gobernado independiente |
| 06 · PMP-01 Planes de mantenimiento aprobados | Planificador: consultar cobertura y revisiones del proyecto | Planes y estado/versiones con excepciones | La persona abre una revisión; la pantalla no aprueba ni materializa trabajo por consultar | PMP-02 para edición/revisión; PMP-T01 para previsión | **Vista objetivo**; adopción MSL-G03 pendiente |
| 07 · PMP-02 Revisión del plan de mantenimiento aprobado | Especialista y autoridad: preparar y revisar un plan | Fuentes, actividades, intervalos, recursos, modificaciones, razones y puntos de control | Persona con autoridad aprueba decisiones; sistema compara y valida completitud | Nueva versión gobernada hacia PMP-01 y el módulo de disparadores | **Concepto UX**; contrato de adopción/publicación y autoridad deben cerrarse |
| 07 · PMP-T01 Disparadores y previsión | Planificador: entender por qué y cuándo se prevé trabajo | política, estado, ForecastOccurrence, MaintenanceOccurrence, ReleaseAt y DueAt | El sistema explica previsión/ocurrencia; visualizar no crea una WO | WO existente o vuelta al plan | **Contrato de lectura**; no crear órdenes por abrir la vista ni materializar vida completa |
| 08 · WO-01 Centro de gestión de órdenes de trabajo | Planificador/supervisor: buscar y priorizar órdenes | Estado canónico, origen y contexto de vencimiento | La persona prioriza; la pantalla no introduce estados nuevos ni crea acción sin contrato | WO-02; relación con SCH-01 | **Contrato objetivo**; punto de control de entorno de ejecución pendiente |
| 09 · WO-02 Detalle de la orden de trabajo | Planificador/supervisor/ejecutor: entender alcance y preparación | Origen, activo, plan de trabajo (Job Plan), documentos, materiales, asignación y restricciones | La persona revisa preparación; permisos operativos se gestionan en frontera externa | WO-03 o SCH-01 | **Contrato documentado**; PTW/LOTO no se presenta como integrado |
| 10 · SCH-01 Tablero de cartera y programación | Planificador/programador: asignar trabajo a una ventana | Backlog, capacidad/restricciones y asignación con revisión | La persona confirma asignación y resuelve conflictos; no se cambia obligación original | SCH-T01 y WO-02/WO-03 | **Contrato contrastado con referencias**; validación operativa local pendiente |
| 10 · SCH-T01 Preparación y asignación | Planificador: comprobar preparación concreta | Materiales, herramientas, personal, ventana y restricciones | Persona resuelve/justifica bloqueos; sistema presenta las evidencias y la evaluación | asignación / revisión de la programación | **Vista interna propuesta**; DueAt y plan de trabajo (Job Plan) permanecen sin cambio al reprogramar |
| 11 · WO-03 Ejecución del trabajo | Ejecutor: realizar trabajo y registrar información de retorno | Operaciones, datos reales, lecturas, adjuntos y hallazgos | El ejecutor registra hechos observados; el sistema mantiene vínculo al paquete de ejecución y a su revisión | WO-04; un hallazgo puede iniciar un proceso correctivo gobernado | **Contrato documentado**; validación operativa local pendiente |
| 11 · WO-T01 Hoja de comprobación digital | Ejecutor: completar pasos/hoja de comprobación asociados | Respuestas, mediciones y evidencia por operación | La persona registra el resultado; la interfaz preserva contexto de la revisión | información de retorno en WO-03 | **Espacio de trabajo interno propuesto**; sin promesa de funcionamiento sin conexión o módulo de inspección autónoma |
| 12 · WO-04 Cierre técnico | Planificador/supervisor autorizado: comprobar información de retorno antes del cierre técnico | Completitud, datos reales, hallazgos y seguimiento | La persona acepta, devuelve o registra una excepción motivada; el sistema conserva trazabilidad | módulo de disparadores, información de retorno, informes o nueva revisión de ingeniería | **Contrato objetivo**; separado del cierre financiero |
| 13 · INV-01 Repuestos e inventario | Almacén/planificador: consultar disponibilidad y suministro | Búsqueda de partes, almacén, disponibilidad y reservas | Futuras acciones dependerán de contrato y autoridad de inventario | WO-02/SCH-01 | **Futuro**; titularidad y transacciones no aprobados |
| 13 · INV-02 Detalle del repuesto | Almacén/planificador: entender una parte | Compatibilidad, saldo, reservas y movimientos | El sistema solo mostrará información cuando exista fuente y contrato autorizado | Regreso a INV-01 o WO-02 | **Futuro**; no mostrar cantidades ni integración ficticias |

## Convenciones de narrativa

- Usar **“demuestra”** solo para comportamiento observado durante la demo o el prototipo correspondiente, indicando cuál.
- Usar **“propone”** o **“diseño objetivo”** para las 13 láminas conceptuales.
- Usar **“futuro”** para inventario y cualquier capacidad sin contrato o decisión aprobada.
- Separar recomendación del sistema y decisión humana en cada paso de ingeniería y gobierno.
- Presentar el Centro de experiencia como recurso para entender método y recorrido, no como prueba de aprobación corporativa.
- No narrar la vista de previsión como generadora de órdenes, ni la programación como cambio de DueAt, ni el cierre técnico como cierre financiero.
