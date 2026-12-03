# Lote 03 — Estándares y plan del proyecto

**Superficies:** APP-05, APP-06 y APP-07  
**Capacidades:** C02 — Maintenance Standards; C03 — Project Plan; gate de revisión asociado a C03/C04  
**Versión:** 0.1 · **Fecha:** 3 de diciembre de 2026  
**Estado:** contratos de diseño y referencias visuales conceptuales. No son pantallas implementadas, una adopción aprobada, una versión de plan, ni un flujo de publicación validado en Power Apps Studio.

## 1. Propósito del lote

Diseñar el tramo que debería permitir consultar una fuente de mantenimiento, considerar su aplicabilidad al activo/proyecto, organizar actividades de plan y someter un borrador a revisión humana. El caso disponible no tiene una fuente estándar autorizada ni actividades elegibles, de modo que este lote define con detalle el estado actual bloqueado y las condiciones futuras que habilitarían cada acción.

**Criterio de éxito del lote:** una persona entiende qué falta, por qué la acción siguiente está bloqueada, qué información habría que incorporar para habilitarla y cómo volver a revisar el contexto. Ninguna referencia visual debe sugerir que se adoptó un estándar, se transfirieron actividades, se creó un borrador, se aprobó o se publicó un plan.

## 2. Autoridad, límites y shell común

### Autoridad de diseño

| Fuente | Uso |
|---|---|
| Contrato C02 | Autoridad inmediata para consulta/adopción de estándares y el estado `NO_STANDARD_FIXTURE`. |
| Contrato C03 | Autoridad inmediata para elegibilidad, constructor del plan, cantidades de resumen, estado vacío y acciones bloqueadas. |
| C01 | Propuesta RCM candidata; no constituye una actividad transferida ni aceptada por C03. |
| C04 | Confirma que no hay política de activación, fechas debidas, liberación ni órdenes que puedan derivarse del estado actual. |
| CMMS Premium Screen Standard V1, Page Header Hierarchy V1 y Component Catalog V1 | Guían shell, jerarquía y patrones; no certifican controles implementados ni geometría aprobada. |

### Datos y capacidades fuera de alcance

- Caso candidato: `P101-AMEF-RCM-001`; activo candidato: `P-101`, bomba centrífuga de agua de refrigeración. Ambos se identifican como sintéticos/de demostración.
- No hay `ProjectId` ni `ProjectCode` confirmado. “Plan del proyecto” identifica la superficie funcional y no demuestra que exista un registro de proyecto.
- APP-05: fixture C02 no contiene estándar autorizado. No mostrar resultados de búsqueda, editoriales, actividades, frecuencia, versión, aplicabilidad decidida ni acción exitosa de adopción.
- APP-06: cero actividades incorporadas; dos rutas de origen sin resolver (C01 y C02); versión del plan no creada.
- APP-07: no hay borrador. “NO EVALUABLE” es un estado derivado del contrato, no un fallo de consulta ni una tarea de revisión en cola.
- Sin permisos productivos, aprobación de roles, firma, revisor asignado, auditoría persistida, API, Flow, SQL, conectores o persistencia. El rol visible “Participante” es una etiqueta conceptual de sesión.
- Sin inventario, costes, PTW/LOTO, calendario, intervalo operativo, `TriggerPolicy`, fechas debidas, reserva de recursos, trabajo vencido ni orden de trabajo.
- La ilustración de bomba es “Ilustración de tipo · no foto verificada”; no es evidencia del activo real.

### Jerarquía visual a preservar

Navegación lateral → identidad de página (título y subtítulo, con imagen hero) → tira de contexto del caso/activo → resumen o gate cuando aporte estado → workspace. La navegación del shell expresa ubicación conceptual, no una matriz de autorización. APP-05/06/07 comparten el mismo lenguaje visual. Modales, drawers, espaciado exacto y tokens continúan propuestos hasta la revisión en la Canvas App de destino.

## 3. APP-05 — Biblioteca y adopción de estándares

### Tarea y criterio de éxito

**Tarea:** consultar una fuente identificada y versionada y decidir, mediante revisión humana, si puede servir de base para el caso.  
**Arquetipo:** biblioteca/consulta con estado vacío explicativo; no catálogo simulado.  
**Éxito:** la persona distingue falta de fuente de un error del sistema y sabe qué datos hacen falta antes de considerar una adopción.

### Composición y contrato de datos

| Región | Contenido en el estado actual | Reglas |
|---|---|---|
| Navegación | APP-05 “Estándares de mantenimiento” activa. | No implica permiso de edición ni consulta a repositorio externo. |
| Identidad | Título “Estándares de mantenimiento”; subtítulo que explica la consulta y decisión humana. Hero de activo ilustrativo. | La imagen se rotula como ilustración no verificada. |
| Contexto | Caso y activo candidatos; demo sintética; sesión local. | No añadir identificador de proyecto. |
| Estado principal | Badge `C02 · SIN FIXTURE DE ESTÁNDAR`; mensaje “No hay una fuente estándar disponible para este caso”. | Estado de datos del fixture, no error técnico, no “sin resultados” de una consulta ejecutada. |
| Búsqueda | Campo visual deshabilitado con explicación “Búsqueda disponible cuando exista una fuente”. | No recibe texto, no ejecuta búsqueda y no muestra filtros activos. |
| Adopción | “Adoptar estándar” deshabilitado; texto junto al control explica que se habilita al incorporar una fuente autorizada. | No existe modal de confirmación de adopción en este estado. No crear snapshot ni actividad. |
| Requisitos de la fuente | Panel informativo: fuente y versión; autoridad de uso; alcance del equipo; actividades y frecuencia si existen; decisión humana y trazabilidad. | Es una lista de requisitos de entrada, no valores presentes. |
| Ayuda / retorno | “Cómo funciona la adopción” abre ayuda conceptual; “Volver al contexto del activo” navega al contexto anterior. | La ayuda se cierra sin modificar estado. La navegación conserva el caso candidato. |
| Nota de gobierno | “La aplicación no adopta estándares automáticamente.” | Mantener visible cerca del cierre del workspace. |

### Contrato funcional futuro (pendiente de datos y decisión)

Cuando exista una fuente aprobada para el fixture, el diseño deberá poder exponer como mínimo su identidad y versión, autoridad o licencia/uso autorizado, ámbito técnico, actividades disponibles y frecuencias si están definidas, procedencia, versión de origen y decisión humana de aplicabilidad. La adopción futura tendría que conservar un snapshot trazable y permitir excepciones justificadas antes de contribuir al plan. Este lote no define el mecanismo de persistencia ni autoriza esa acción.

### Interacciones y estados

| Evento | Comportamiento previsto ahora | Resultado |
|---|---|---|
| Abrir “Cómo funciona la adopción” | Modal informativo con requisitos y responsabilidad humana. | Cerrar devuelve a APP-05 sin cambios. |
| Intentar buscar | Sin interacción: control deshabilitado. | El helper identifica que falta una fuente en el fixture C02. |
| Intentar adoptar | Sin interacción: control deshabilitado. | No se crea adopción, snapshot, actividad ni traspaso a C03. |
| Volver a contexto | Navegación normal. | Regresa a APP-03/ contexto anterior; conserva caso y activo de sesión. |
| Sin fuente / fuente inválida | Estado explicativo local. | Indicar ausencia o invalidez de fixture; no simular error de backend. |

### Permisos y límites

Permisos productivos: `NOT_DEFINED`. La interfaz no determina quién puede publicar fuentes o decidir aplicabilidad. Consulta y ayuda son conceptuales. No se ofrece edición, aprobación, publicación ni eliminación de estándares.

## 4. APP-06 — Constructor del plan del proyecto

### Tarea y criterio de éxito

**Tarea:** revisar actividades candidatas, su procedencia y aplicabilidad antes de formar un plan.  
**Arquetipo:** workspace de construcción con resumen, estado de fuentes y tabla.  
**Éxito en el fixture actual:** la persona comprende que no hay actividad que incorporar, identifica las dos dependencias pendientes y sabe que no existe una versión de plan.

### Composición y contrato de datos

| Región | Contenido en el estado actual | Reglas |
|---|---|---|
| Navegación e identidad | APP-06 bajo “Plan del proyecto”; título “Plan de mantenimiento del proyecto”. | APP-06 no crea por sí mismo un ProjectId. Mantener el shell común. |
| Contexto | Caso P101-AMEF-RCM-001 y activo P-101, ambos sintéticos; sesión local. | No asignar proyecto real. |
| Resumen | “Actividades incorporadas: 0”; “Orígenes por resolver: 2”; “Versión del plan: No creada”. | Valores del contrato C03; no convertirlos en métricas calculadas del backend. |
| C01 | “Propuesta ilustrativa; no transferida al plan”. | El botón/ruta a RCM no inserta ni acepta una actividad. |
| C02 | “Sin fuente autorizada disponible”. | No inventar estándar, versión o actividad para rellenar la tabla. |
| Tabla | Columnas Actividad, Fuente y versión, Aplicabilidad, Estado. Cuerpo vacío con “Sin actividades elegibles”. | Sin filas ficticias, placeholders con apariencia de datos ni frecuencia inventada. |
| Envío | “Enviar a revisión” deshabilitado; razón: se habilita cuando existan actividades trazables y revisadas. | No se crea borrador o solicitud de revisión. |
| Rutas | “Volver a Ingeniería de fiabilidad” y “Consultar estado de estándares”. | Son navegación de consulta; no transfieren datos ni resuelven los orígenes. |
| Gobierno | “No se crea una versión del plan con fuentes pendientes.” | Explica por qué el gate sigue cerrado. |

### Interacciones y transiciones

| Acción | Estado actual | Navegación / efecto |
|---|---|---|
| Volver a Ingeniería de fiabilidad | Permitida como navegación. | Abre APP-04 para inspeccionar la propuesta C01; al volver, APP-06 continúa con cero actividades. |
| Consultar estado de estándares | Permitida como navegación. | Abre APP-05; no adopta nada ni cambia el contador de orígenes. |
| Enviar a revisión | Deshabilitada. | No hay evento de negocio, borrador, notificación ni fila de revisión. |
| Seleccionar una fila o editar aplicabilidad | No disponible; la tabla no contiene filas. | No mostrar controles de fila ni modal de edición sin un objeto fuente real. |
| No elegibilidad / entrada inválida | Estado vacío contractual o explicación de fuente inválida. | No usar pantalla genérica de error de red/consulta. |

### Dependencias para un futuro estado con datos

C01 solo podría alimentar una actividad cuando exista contrato explícito de salida/aceptación y una decisión humana documentada; una ruta de navegación no sustituye ese contrato. C02 necesitaría una fuente autorizada versionada y un mecanismo de adopción trazable. C03 tendría que definir identidad/versión del plan, reglas de elegibilidad, aplicabilidad/excepciones, duplicados, edición, validación y qué constituye una revisión completa antes de habilitar “Enviar a revisión”.

## 5. APP-07 — Revisión y publicación del plan

### Tarea y criterio de éxito

**Tarea:** comprobar preparación, observaciones y versión antes de una futura revisión humana/publicación simulada.  
**Arquetipo:** gate de readiness, separado del constructor.  
**Éxito en el estado actual:** la persona entiende que la revisión no ha comenzado porque no existe borrador, y no confunde el diagrama conceptual con un workflow activo.

### Composición y contrato de estado

| Región | Contenido en el estado actual | Reglas |
|---|---|---|
| Identidad y contexto | “Revisión y publicación del plan”, caso/activo sintéticos y sesión local. | Mantener APP-07 dentro de navegación “Plan del proyecto”; no marcar “Revisión de eficacia”. |
| Gate principal | “No hay un borrador de plan para revisar”; badge `NO EVALUABLE`; C03 no ha recibido actividades elegibles. | No equivale a una cola de revisión vacía consultada. |
| Etapas | Borrador → Revisión humana → Publicación simulada; pie “Etapas conceptuales · no iniciadas”. | Todos los nodos inactivos; no fechas, asignados, aprobaciones ni progreso. |
| Requisitos | Actividades trazables a C01/C02; aplicabilidad y excepciones justificadas; contenido mínimo definido; versión de borrador creada. | Los tres primeros están pendientes; la versión no está disponible. No simular checks completados. |
| Acciones | “Enviar a revisión” y “Publicar versión” deshabilitados. | No hay aprobación, firma, evento ni publicación. |
| Navegación | “Volver al constructor del plan”; “Ver requisitos” abre ayuda informativa. | Volver conduce a APP-06, que conserva cero actividades; requisitos cierra sin mutar estado. |
| Gobierno | “No se crea una aprobación ni se publica mientras no haya borrador.” | Mantener la limitación explícita. |

### Proceso futuro, no activado

El orden conceptual sería crear borrador versionado → comprobar preparación → revisión humana con autoridad por definir → resolución de observaciones → simulación/publicación con trazabilidad. El contrato de permisos, estados, auditoría, efectos de publicación y versión efectiva debe definirse antes de convertirlo en flujo. En este fixture no se activa ningún paso.

## 6. Mapa de transiciones del lote

| Origen | Acción | Gate | Destino | Efecto sobre datos |
|---|---|---|---|---|
| APP-03 | Consultar estándares | Contexto candidato disponible | APP-05 | Solo navegación; no adopta fuente. |
| APP-05 | Abrir ayuda | Siempre | Overlay informativo | Sin cambio. |
| APP-05 | Adoptar estándar | Bloqueado: C02 sin fixture autorizado | Ninguno | Sin snapshot, actividad ni escritura. |
| APP-05 | Volver al contexto | Siempre | APP-03 / contexto previo | Conserva caso/activo en sesión. |
| APP-04 | Volver al plan | Navegación disponible | APP-06 | C01 no se transfiere. |
| APP-05 | Consultar plan | Navegación disponible | APP-06 | C02 no se adopta. |
| APP-06 | Volver a RCM | Siempre | APP-04 | Cero actividades continúa. |
| APP-06 | Consultar estándares | Siempre | APP-05 | Dos orígenes continúan sin resolver. |
| APP-06 | Enviar a revisión | Bloqueado: cero actividades elegibles | Ninguno | No existe borrador ni solicitud. |
| APP-06 | Abrir revisión | Navegación a gate conceptual, si se expone | APP-07 | Solo presenta `NO EVALUABLE`; no envía. |
| APP-07 | Volver al constructor | Siempre | APP-06 | Mantiene estado contractual vacío. |
| APP-07 | Ver requisitos | Siempre | Overlay informativo | Sin cambio. |
| APP-07 | Publicar | Bloqueado: no existe borrador | Ninguno | No hay versión, aprobación ni efecto persistente. |

La disponibilidad de un enlace de navegación a APP-07 no debe confundirse con “Enviar a revisión”: uno permite ver el estado del gate, el otro sería una transición de negocio y permanece deshabilitado.

## 7. Permisos, accesibilidad y errores

### Permisos

- Matriz de roles productivos: `NOT_DEFINED`.
- “Participante” describe la sesión demostrativa; no permite inferir capacidad de aprobar/publicar.
- Cualquier requisito futuro debe expresar actor, acción, ámbito (caso/activo/plan/estándar), condición y evidencia de autorización.
- Las acciones disabled aquí dependen de datos/estado contractual; no simulan autorización denegada ni sustituyen controles de backend.

### Accesibilidad y responsive

- Leer en orden: título → contexto → estado/resumen → fuentes/requisitos → tabla o gate → acción primaria y rutas.
- No codificar estados solo con color. Acompañar `NO_STANDARD_FIXTURE`, no elegible, pendiente, no disponible y no evaluable con texto/icono.
- Mantener foco visible, teclado y etiquetas accesibles; explicar los botones deshabilitados también en texto visible.
- Drawer/modal de ayuda con título, descripción, cierre explícito y foco de retorno. Sin hover como único medio.
- En ancho menor, apilar contexto, indicadores, paneles y acciones; conservar títulos/columnas legibles y evitar clipping/solapamiento. Las reglas exactas de breakpoint quedan por validar en Studio.

### Errores y recuperación

Separar ausencia de fixture (estado conocido) de fallo de carga (error real). Si una futura fuente no puede leerse, mostrar fuente y versión afectadas, mensaje accionable y reintento solo cuando exista una operación de consulta definida. No transformar un error en “sin estándares”. Si cambia el contexto de caso/activo, invalidar cualquier estado dependiente y volver al contexto; en la demo actual no existen snapshots que purgar.

## 8. Estados contractuales y eventos

| Superficie | Estado inicial obligatorio | Lo que no significa |
|---|---|---|
| APP-05 | `NO_STANDARD_FIXTURE` | No es error de red, consulta vacía o decisión de inaplicabilidad. |
| APP-06 | `EMPTY_NO_ELIGIBLE_ACTIVITIES`; 0 actividades, 2 orígenes pendientes, plan no creado. | No es error de consulta ni borrador vacío editable. |
| APP-07 | `NO_DRAFT` / `NO_EVALUABLE` | No es bandeja consultada sin elementos ni workflow comenzado. |

Eventos con posible efecto de negocio no habilitados: `StandardAdopted`, `PlanActivityAdded`, `PlanDraftCreated`, `PlanReviewSubmitted`, `PlanApproved`, `PlanPublished`. La navegación y los overlays informativos no emiten esos eventos.

## 9. Criterios de aceptación del lote

1. APP-05 no presenta estándar, editor, versión, actividad o frecuencia ficticios.
2. Búsqueda y adopción son visualmente deshabilitadas y explican su condición de habilitación.
3. APP-06 representa exactamente cero actividades, dos orígenes por resolver y ninguna versión creada.
4. La propuesta C01 sigue marcada ilustrativa/no transferida; C02 declara ausencia de fuente autorizada.
5. La tabla APP-06 carece de filas inventadas y “Enviar a revisión” está deshabilitado con razón.
6. APP-07 muestra `NO EVALUABLE`, ausencia de borrador y etapas conceptuales no iniciadas.
7. No aparecen revisores, fechas, firmas, aprobación, publicación efectiva o número de versión.
8. APP-05, APP-06 y APP-07 comparten shell y jerarquía; APP-06/07 quedan bajo navegación de plan y resaltan “Plan del proyecto”.
9. Las rutas de vuelta no mutan C01/C02/C03 ni producen adopción, transferencia o versión.
10. Los textos y secuencias mantienen breadcrumbs legibles y no se cortan ni solapan en la revisión estática.
11. La revisión de imagen valida solo legibilidad y composición conceptual. No acredita Canvas/Studio, interacción implementada, accesibilidad de runtime, autorización, persistencia o aprobación funcional.

## 10. Referencias visuales

- [APP-05 · Estándares de mantenimiento](../assets/APP-05_Maintenance_Standards_v0.1.png)
- [APP-06 · Constructor del plan, estado vacío](../assets/APP-06_Project_Plan_Empty_State_v0.3.png)
- [APP-07 · Revisión y publicación, gate no evaluable](../assets/APP-07_Project_Plan_Review_Gate_v0.1.png)

**Siguiente gate real:** revisar las tres referencias y confirmar su dirección funcional/visual. El siguiente lote debe derivarse del mapa de pantallas reconciliado y no asumir todavía APP-08 como pantalla de producción: C04 sigue sin plan publicado-simulado ni política de activación.
