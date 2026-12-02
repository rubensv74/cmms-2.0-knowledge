# Fichas de pantalla para el dossier CMMS 2.0

**Versión:** 0.1 · 1 de diciembre de 2026  
**Estado:** contenido editorial para las 13 láminas conceptuales; pendiente de revisión funcional formal.  
**Propósito:** aportar una explicación homogénea para cada lámina del conjunto de 13 láminas y 20 marcos, siguiendo la lectura usada en el dossier de referencia: tarea, entradas, revisión/acciones, resultado esperado y alcance de la evidencia.

## Cómo usar estas fichas

Estas fichas describen la **experiencia objetivo propuesta**. No son especificaciones aprobadas ni capturas de una aplicación en ejecución. La demo funcional/pedagógica, el Prototipo 04 y el flujo didáctico para el GC son fuentes visuales distintas y deben identificarse por su artefacto y versión, según el [índice de pantallas](README.md) y el [plan de capturas](capture-plan.md).

Las entradas nombran información que la pantalla necesitaría según los contratos disponibles; no afirman que todos esos datos estén hoy disponibles o integrados. Cuando el contrato está abierto, la decisión o el criterio se marca como pendiente. Los datos visibles en las láminas deben ser sintéticos o estar respaldados por la fuente indicada. No añadir métricas, cantidades ni eventos ficticios como si fueran resultados reales.

## Fichas por lámina

### 01 · OPS-01 — Resumen de operaciones

**Tarea:** responsable o planificador se orienta en el trabajo, los planes y las excepciones que requieren atención.

- **Información de entrada:** proyecto y referencias autorizadas a activos, planes y órdenes; estados disponibles en las fuentes que se acuerden.
- **Revisión y acciones:** la persona revisa el contexto y decide qué asunto abrir o priorizar. El sistema organiza la información recibida y facilita la navegación; no calcula indicadores sin fórmula, fuente, periodo y denominador acordados.
- **Resultado esperado:** acceso al registro de activo, plan u orden que requiere revisión.
- **Siguiente paso:** AS-01/AS-02, PMP-01/PMP-02 o WO-01/WO-02, según el asunto.
- **Estado y evidencia:** concepto de experiencia objetivo. No hay captura de runtime ni contrato de indicadores acreditado.
- **Límite y pie sugerido:** «Concepto de experiencia objetivo. Los indicadores y volúmenes se definirán solo cuando exista una fuente y una regla aprobadas».

### 02 · AS-01 / AS-02 — Registro y ficha del activo

**Tarea:** localizar un activo y entender su identidad y contexto antes de iniciar una actividad.

- **Información de entrada:** AssetCode, descripción, ubicación y jerarquía procedentes del dominio de activos; funciones y referencias relacionadas cuando estén disponibles.
- **Revisión y acciones:** la persona filtra, selecciona el activo y comprueba su contexto. El sistema conserva la referencia estable y presenta datos atribuibles a sus fuentes; no convierte la navegación en propiedad de planes u órdenes.
- **Resultado esperado:** contexto del activo preparado para abrir ingeniería, plan o trabajo relacionado.
- **Siguiente paso:** AS-02 desde el registro; desde la ficha, REL-01, PMP-01 o WO-02 mediante referencias estables.
- **Estado y evidencia:** dos marcos conceptuales de una lámina. No acreditan una integración con el maestro de activos.
- **Límite y pie sugerido:** «Vista objetivo. Identidad, ubicación y relaciones deben proceder de fuentes de activos validadas».

### 03 · AS-03 / AS-04 — Estructura e historial del activo

**Tarea:** revisar relaciones del activo y reconstruir antecedentes relevantes.

- **Información de entrada:** relaciones padre/hijo y activos relacionados con fuente; eventos de ingeniería, ejecución, hallazgos y revisiones con sus referencias de origen.
- **Revisión y acciones:** la persona inspecciona la estructura o abre un hecho histórico para consultar su origen. El sistema muestra solo relaciones y eventos registrados; no infiere vínculos ni completa fechas ausentes.
- **Resultado esperado:** estructura comprensible y antecedentes trazables hacia sus objetos fuente.
- **Siguiente paso:** activo relacionado, ficha AS-02 u objeto de origen del evento.
- **Estado y evidencia:** dos marcos conceptuales. Las fuentes y la calidad de datos del historial requieren confirmación.
- **Límite y pie sugerido:** «Vista objetivo. Las relaciones y eventos deben conservar la referencia a su fuente; no se muestran datos históricos no verificados».

### 04 · REL-01 — Ingeniería de fiabilidad

**Tarea:** ingeniero/a de fiabilidad justifica qué mantenimiento necesita el activo y por qué.

- **Información de entrada:** contexto y funciones del activo, fallos funcionales, modos y efectos, evidencia, perfil de riesgo configurado y referencias de las reglas RCM aplicables.
- **Revisión y acciones:** la persona completa y revisa el análisis AMEF y el razonamiento RCM. El sistema ordena la evidencia y presenta consecuencias, preguntas, factibilidad, efectividad y recomendación según reglas explícitas; no sustituye la decisión experta por una puntuación acumulada.
- **Resultado esperado:** MaintenanceRecommendation explicable y trazable, lista para revisión en el Plan de Mantenimiento del Proyecto.
- **Siguiente paso:** PMP-02, sujeto al punto de control y autoridad de publicación que se definan.
- **Estado y evidencia:** el Centro de experiencia P-101 aporta una demo didáctica; el Prototipo 04 aporta exploración funcional con datos/reglas simulados. La lámina REL-01 es una propuesta objetivo y reúne etapas internas WS-01…WS-09.
- **Límite y pie sugerido:** «La imagen representa una experiencia objetivo. El Centro de experiencia y el Prototipo 04 son artefactos independientes; sus ejemplos no son políticas aprobadas. El asistente AMEF no constituye un compromiso de producto».

### 05 · MSL-01 / MSL-02 / MSL-03 — Estándares y plan de trabajo

**Tarea:** ingeniero o planificador localiza una fuente reutilizable y revisa su contenido antes de decidir si aporta al plan del proyecto.

- **Información de entrada:** tipo de equipo, familia, fuente, procedencia, versión/revisión, cobertura y contenido normalizado; para MSL-03, operaciones, recursos y herramientas del Job Plan cuando existan.
- **Revisión y acciones:** en MSL-01 la persona explora fuentes candidatas; en MSL-02 comprueba contenido y procedencia; en MSL-03 consulta operaciones y recursos. El sistema muestra revisiones gobernadas; la persona determina aplicabilidad y registra la procedencia. Una fuente maestra publicada es de solo lectura.
- **Resultado esperado:** referencia candidata y decisión de aplicabilidad trazable para revisión del plan.
- **Siguiente paso:** detalle de una fuente MSL-02, consulta MSL-03 o PMP-02.
- **Estado y evidencia:** tres marcos agrupados. La normalización de fuentes tiene evidencia documental; la adopción y el versionado por proyecto siguen sujetos a contratos/gates pendientes.
- **Límite y pie sugerido:** «La consulta de una fuente no implica su adopción en un proyecto. La adaptación y publicación requieren revisión y autoridad definidas».

### 06 · PMP-01 — Planes de mantenimiento aprobados

**Tarea:** planificador consulta cobertura, vigencia y revisiones del plan del proyecto.

- **Información de entrada:** proyecto, activos cubiertos, actividades, estado y versión del Plan de Mantenimiento del Proyecto, con referencias a procedencia y revisión.
- **Revisión y acciones:** la persona identifica excepciones o abre una revisión. El sistema organiza el contenido publicado conforme a la fuente disponible; la mera consulta no aprueba cambios ni genera órdenes.
- **Resultado esperado:** comprensión del alcance/versiones del plan y selección del punto que debe revisarse.
- **Siguiente paso:** PMP-02 para revisar el plan o PMP-T01 para entender previsiones.
- **Estado y evidencia:** concepto de experiencia objetivo. El contrato de adopción/publicación MSL-G03 y su autoridad siguen pendientes.
- **Límite y pie sugerido:** «Vista objetivo. La publicación y adopción por proyecto requieren un contrato y una autoridad aprobados».

### 07 · PMP-02 / PMP-T01 — Revisión del plan y disparadores/previsión

**Tarea:** especialista prepara o revisa el plan; planificador entiende cuándo puede materializarse trabajo y qué evento explica esa previsión.

- **Información de entrada:** para PMP-02, fuentes/procedencia, actividades, intervalos, recursos, cambios y justificaciones; para PMP-T01, política, estado, ForecastOccurrence, MaintenanceOccurrence, ReleaseAt y DueAt.
- **Revisión y acciones:** en PMP-02 una persona autorizada revisa y decide cambios; el sistema puede comprobar completitud y presentar diferencias. En PMP-T01 la persona inspecciona la explicación temporal; la vista es de lectura y no crea una orden. No se materializan todas las órdenes de la vida útil.
- **Resultado esperado:** propuesta de revisión gobernada o explicación de la siguiente ocurrencia prevista; la creación de una WO sigue la política y el punto de materialización definidos.
- **Siguiente paso:** PMP-01 tras una publicación autorizada; WO existente o PMP-02 según el caso.
- **Estado y evidencia:** dos marcos conceptuales. La semántica del contrato de disparadores está documentada; publicación/adopción local y autoridad de PMP-02 no están cerradas.
- **Límite y pie sugerido:** «La previsión es informativa. Abrir la vista no crea una orden; ocurrencia, liberación, vencimiento y orden son conceptos distintos».

### 08 · WO-01 — Centro de gestión de órdenes de trabajo

**Tarea:** planificador o supervisor busca, filtra y prioriza órdenes según estado, origen y contexto.

- **Información de entrada:** WorkOrder, activo de referencia, origen, estado canónico y fechas/eventos de vencimiento disponibles.
- **Revisión y acciones:** la persona compara el trabajo y decide qué revisar o preparar. El sistema presenta estados y referencias conforme al contrato; no inventa estados ni ejecuta transiciones sin una acción gobernada.
- **Resultado esperado:** selección de una orden para revisar su alcance, preparación o programación.
- **Siguiente paso:** WO-02 y, según preparación, SCH-01.
- **Estado y evidencia:** concepto objetivo alineado con el contrato de ciclo de vida; validación en el entorno de ejecución pendiente.
- **Límite y pie sugerido:** «Vista objetivo. Los estados reflejan el contrato funcional; no se afirma disponibilidad del flujo en un entorno productivo».

### 09 · WO-02 — Detalle de la orden de trabajo

**Tarea:** planificador, supervisor o ejecutor entiende alcance, origen y requisitos antes del trabajo.

- **Información de entrada:** WorkOrder y activo; actividad, Job Plan y revisión; documentación disponible; recursos/restricciones y asignación cuando exista.
- **Revisión y acciones:** la persona verifica que el paquete de trabajo sea suficiente y detecta bloqueos. El sistema mantiene las referencias a los artefactos gobernados. PTW/LOTO y permisos operativos permanecen en una frontera externa salvo decisión e integración futuras.
- **Resultado esperado:** orden entendida y preparada para programación o ejecución, con bloqueos visibles.
- **Siguiente paso:** SCH-01/SCH-T01 o WO-03.
- **Estado y evidencia:** contrato funcional documentado; la lámina es una vista objetivo, no una captura de integración.
- **Límite y pie sugerido:** «El detalle muestra referencias y preparación previstas. No representa una integración con permisos PTW/LOTO».

### 10 · SCH-01 / SCH-T01 — Programación, preparación y asignación

**Tarea:** planificador/programador organiza cartera, evalúa restricciones y propone una ventana/asignación.

- **Información de entrada:** órdenes elegibles, prioridades, duración/recursos cuando estén validados, disponibilidad, restricciones y ventanas candidatas.
- **Revisión y acciones:** la persona revisa conflictos, preparación y bloqueos y confirma o justifica la asignación. El sistema presenta la evidencia de preparación. Reprogramar no cambia DueAt ni el Job Plan.
- **Resultado esperado:** asignación o propuesta de programación trazable y bloqueos que requieren resolución.
- **Siguiente paso:** WO-02 o WO-03 con la programación revisada.
- **Estado y evidencia:** dos marcos objetivo alineados con contratos contrastados; reglas de capacidad, turnos y asignación requieren validación operativa local.
- **Límite y pie sugerido:** «Programar propone cuándo ejecutar. No altera la obligación original, la fecha DueAt ni el plan de trabajo».

### 11 · WO-03 / WO-T01 — Ejecución y hoja de comprobación

**Tarea:** ejecutor realiza el trabajo y registra resultados, mediciones, adjuntos y hallazgos.

- **Información de entrada:** WorkOrder liberada, operaciones y Job Plan/revisión; documentos y restricciones; campos de resultado y mediciones definidos para la tarea; referencias al activo.
- **Revisión y acciones:** el ejecutor registra lo observado y el resultado real por operación. El sistema conserva la relación con la orden y el paquete/revisión; la hoja de comprobación es un espacio interno de ejecución, no un módulo autónomo asumido. El tratamiento sin conexión no está comprometido.
- **Resultado esperado:** información de retorno asociada a la orden, lista para comprobación y cierre técnico; un hallazgo puede enlazar con trabajo correctivo separado sujeto a proceso gobernado.
- **Siguiente paso:** WO-04; si hay hallazgo, proceso correctivo definido por su contrato y autoridad.
- **Estado y evidencia:** conceptos apoyados por contratos de ejecución/feedback; validación operativa local pendiente. La pantalla no es captura de runtime. E2E-04 usa una variante sintética del P-101 con hallazgo; el paquete original E2E-01 permanece intacto y sin hallazgos.
- **Límite y pie sugerido:** «La pantalla ilustra la captura prevista de resultados. El flujo correctivo está parcialmente abierto y no se presume funcionamiento sin conexión».

### 12 · WO-04 — Cierre técnico

**Tarea:** planificador o supervisor autorizado comprueba la información de retorno antes de cerrar técnicamente la orden.

- **Información de entrada:** datos reales, resultados de operaciones, lecturas, evidencia adjunta, hallazgos, tiempos efectivos y estado de la orden.
- **Revisión y acciones:** la persona autorizada acepta, devuelve o registra una excepción motivada. El sistema comprueba la información exigida y conserva el vínculo temporal y de origen; no confunde cierre técnico con cierre financiero.
- **Resultado esperado:** orden técnicamente cerrada con datos de retorno aceptados, o devuelta con asuntos pendientes.
- **Siguiente paso:** ciclo de disparadores e información de retorno; informes o revisión de ingeniería conforme a criterios aprobados.
- **Estado y evidencia:** contrato de Work Management/feedback documentado y contrastado con referencias; aceptación local, autoridad y criterios de eficacia necesitan validación.
- **Límite y pie sugerido:** «El cierre técnico valida la ejecución y sus datos. No representa cierre financiero ni una decisión automática de eficacia».

### 13 · INV-01 / INV-02 — Repuestos e inventario

**Tarea:** almacén o planificador consulta una pieza candidata y su información antes de valorar su relación con una orden.

- **Información de entrada:** catálogo, identificador, almacén, compatibilidad, saldo, reserva y movimientos solo cuando exista fuente autorizada y contratos definidos.
- **Revisión y acciones:** la persona consulta y comprueba compatibilidad/disponibilidad. El sistema no confirma reserva, titularidad ni transacción sin reglas, fuente y autoridad aprobadas.
- **Resultado esperado:** detalle informativo de una pieza o regreso al resultado de búsqueda; cualquier acción transaccional queda fuera de esta propuesta.
- **Siguiente paso:** INV-01, INV-02 o WO-02 como contexto de consulta.
- **Estado y evidencia:** concepto futuro, no implementado; contratos de inventario no aprobados.
- **Límite y pie sugerido:** «Concepto futuro — no implementado. No acredita existencias, compatibilidad, reservas ni integración con compras».

## Datos y etiquetas en el diseño visual

- Identificar cada lámina como **CONCEPTO DE EXPERIENCIA OBJETIVO**; en INV-01/INV-02 usar **CONCEPTO FUTURO — NO IMPLEMENTADO**.
- Si se muestran cifras o fechas sintéticas, marcarlas como tales dentro del marco y en el pie. El caso P-101 solo debe reutilizarse donde su paquete sintético respalde la continuidad del ejemplo.
- No usar los marcos conceptuales para aparentar capturas del Centro de experiencia, del Prototipo 04 o de una aplicación productiva.
- Para una captura auténtica, registrar por separado artefacto, versión, fecha, estado, acción observada, dato sintético/confidencial y límite de lo que demuestra, de acuerdo con el [plan de capturas](capture-plan.md).
- Una ficha no cierra la revisión funcional, los contratos abiertos, las decisiones de autoridad ni la validación en entorno de ejecución.

## Fuentes funcionales

- [Matriz de narrativa por pantalla](narrative-matrix.md)
- [Índice y límites del conjunto de pantallas](README.md)
- [Mapa funcional por bloques](../diagrams/arquitectura-funcional-cmms-v0.1.md)
- [Registro de escenarios](../scenarios/SCENARIO_REGISTER_V1.md)
- [Matriz de afirmaciones y evidencias](../evidence/matriz-afirmaciones-y-evidencias-v0.1.md)
