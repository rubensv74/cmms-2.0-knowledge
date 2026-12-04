# Lote 01 — Descubrimiento y contexto del activo

**Versión:** 1.0  
**Estado:** dossier conceptual; aprobación visual y validación en Power Apps Studio pendientes.  
**Experiencias:** OPS-01, AS-01, AS-02. **Cobertura:** 12 páginas, cuatro por experiencia.  
**Interfaz:** inglés. **Narrativa:** español.

## Design Authority Map

Fuentes: Screen Map V1; CMMS Premium Screen Standard V1; CMMS Page Header Hierarchy V1; CMMS Brand Tokens; CMMS Component Catalog V1; Asset Premium Components V1; PULSE Component Catalog; AS-01/AS-02 read contracts; fixture p101-asset-detail.v1.json v1.0.0.

Tokens: navy #001B2A, blue #2563EB, surface #F1F5F9, slate #64748B, green #10B981; Montserrat como tipografía de diseño. El HTML declara fallback Arial cuando Montserrat no está instalada; la sustitución puede alterar saltos y alturas y debe revisarse en el render final. Gradiente de marca reservado a usos puntuales.

Evidencia de biblioteca: cmp_SidebarNav figura ACTIVE en PULSE. cmp_PageHeaderPro, cmp_DataTableProV2, cmp_ActionToolbarPro y cmp_KpiCardPro están PDS_CANDIDATE. La integración CMMS requiere adaptación de contrato y QA en cada consumidor. Las piezas Asset Experience descritas más abajo son contratos/candidatos CMMS, no componentes físicamente validados.

La geometría exacta del shell es TO_VALIDATE. No hay contrato de read model ni KPIs definidos para OPS-01; no se dibujan contadores. El Global Context Bar solicitado no existe como componente CMMS validado; se registra como gap compartido. La ilustración P-101 procede de la colección técnica de AssetPlan: representa el tipo de equipo, no una foto ni un modelo navegable.

## Shell y gramática compartidos

- Sidebar con destinos principales; Inventario y otras áreas futuras no se muestran activas.
- Global Context Bar independiente del Page Header; presenta el proyecto/scope global y utilidades globales.
- Page Header con título, subtítulo orientado a tarea, breadcrumb y utilidades secundarias.
- Context Strip para el objeto específico de la experiencia; no contiene KPI.
- Hero visual compacto solo cuando orienta y tiene fuente clara.
- Summary/Gate solo si hay dato real y útil para decidir.
- Workspace adaptado al arquetipo de la tarea.

No se apilan tarjetas para rellenar. Color siempre acompañado de texto o icono. En tablet se apilan las regiones; proporciones y breakpoints quedan TO_VALIDATE.

---

# OPS-01 — Operations Overview

**Tipo:** principal. **Arquetipo:** Operational Control / overview.  
**Madurez:** propuesta; contrato de read model pendiente.  
**Tarea:** localizar trabajo o excepción que necesita atención y abrir el registro responsable.  
**Éxito:** llegar al activo, plan, orden o tablero correcto sin interpretar métricas sin fuente.

## Página 1 de 4 — Plano visual sin ejemplo

**Composición**

1. Sidebar: Overview, Assets, Engineering, Maintenance Plans, Work Orders, Planning.
2. Global Context Bar: selector de proyecto/scope neutral, sin proyecto precargado; utilidades subordinadas.
3. Page Header: “Operations Overview”; subtítulo “Find work and exceptions that need your attention”.
4. Hero de orientación: esquema abstracto de activos conectados, sin nombre de instalación, métrica ni activo concreto. Acción “Browse assets”.
5. Workspace con accesos a Work Orders, Maintenance Plans, Scheduling y Assets. Son rutas, no KPI cards.
6. Panel de excepciones reservado para cuando exista fuente contractual. Sin filas ni cifras en el plano.
7. Freshness/source footer solo cuando lo devuelva el read model.

**Mapeo de componentes**

| Región | Componente/patrón | Estado y uso |
|---|---|---|
| Sidebar | cmp_SidebarNav | PULSE ACTIVE; integración CMMS de destinos y permisos pendiente. |
| Contexto global | cmp_CMMS_GlobalContextBar | GAP/TO_VALIDATE; nuevo candidato compartido, no implementado. |
| Page Header | cmp_PageHeaderPro | PULSE PDS_CANDIDATE; adaptar a N1 CMMS y validar en pantalla. |
| Accesos | Navigation tiles/list | Patrón visual de referencia; sin contadores. |
| Excepciones | State Surface / cmp_EmptyState | PULSE PDS_CANDIDATE y adaptación CMMS pendiente. |
| KPI Cards | cmp_KpiCardPro | PULSE PDS_CANDIDATE, pero no se instancia: KPI/read model no definidos. |

No mostrar Health Index, overdue count, riesgo agregado, alertas ni “maintenance score”. El hero no representa una planta del cliente. El panel de excepciones no afirma “sin incidencias” hasta que una consulta válida lo respalde.

## Página 2 de 4 — Propósito, capacidades y funciones

Operations Overview es el punto de entrada para supervisar el trabajo de mantenimiento. No sustituye a las pantallas especializadas: orienta a la persona para abrir el activo, plan, orden o tablero adecuado.

La capacidad empresarial es localizar focos de trabajo y excepciones dentro del proyecto autorizado. Las funciones concretas pueden incluir seleccionar el scope, abrir un área de trabajo, filtrar una lista operativa cuando exista contrato y llegar al objeto que requiere revisión. La aplicación solo debe presentar tendencias, alertas o prioridades agregadas cuando cada indicador tenga definición, fuente y periodo establecidos.

El mapa propone esta finalidad, pero todavía no existe contrato del conjunto de datos ni de KPI del overview. Por eso el diseño ofrece navegación sin simular backlog, vencimientos o riesgo. Los estados de vacío, error, datos atrasados o falta de permiso deben distinguirse. Los roles del mapa son hipótesis funcionales; no autorizan acciones por sí mismos.

**En sencillo:** es el vestíbulo de trabajo. Ayuda a elegir dónde entrar; la decisión operativa se realiza en la pantalla dueña del activo, plan u orden.

## Página 3 de 4 — Recorrido ilustrado P-101

**Fixture:** p101-asset-detail.v1.json v1.0.0, sintética.  
**Cobertura:** parcial; no existe read model de OPS-01. No se representan KPI, órdenes pendientes ni alertas. El recorrido P-101 requiere un ProjectContext de harness y una proyección de lista AS-01 separada, aún por formalizar.

| Paso | Acción | Respuesta de la interfaz | Resultado |
|---|---|---|---|
| 1 | Entra en Operations Overview. | Ve el shell y el contexto sin proyecto seleccionado. No aparecen cifras ficticias. | El overview no afirma qué requiere atención. |
| 2 | Selecciona “Browse assets”. | Navega a AS-01 sin transportar un projectId inexistente. | Navegación, no consulta previa. |
| 3 | Busca P-101 en AS-01. | El harness prepara una proyección de lista separada a partir de campos permitidos de la fixture de detalle; aún debe formalizarse como fixture propia. | El recorrido es conceptual y no afirma que el JSON de detalle sea un read model de lista. |
| 4 | Abre Asset Detail. | AS-02 conserva AssetCode y contexto sintético. | P-101 queda visible como objeto de trabajo. |

Este recorrido solo enseña navegación al activo. No prueba una bandeja operativa. Para mostrar órdenes o excepciones desde OPS-01 hace falta un read model/fixture propio.

## Página 4 de 4 — Interacciones y transiciones

| Acción | Precondición / permiso | Respuesta | Efecto / destino |
|---|---|---|---|
| Seleccionar proyecto | Proyecto permitido y cargado; seguridad corporativa pendiente. | Loading localizado; distinguir lista vacía de error. | Cambia scope; permanece en OPS-01. |
| Abrir área | Link visible; permiso efectivo se valida en destino. | Mantener foco y contexto. Bloquear ruta no disponible. | AS-01, PMP-01, WO-01 o SCH-01. |
| Abrir excepción | Solo si un read model autorizado devuelve registro/estado. | Mostrar origen, fecha y motivo. | Lectura hacia pantalla dueña del objeto. |
| Refrescar | Solo después de definir operación de consulta. | Loading local y freshness; no borrar dato válido por error. | Sin evento de negocio; sigue en OPS-01. |
| Ayuda | Siempre. | Drawer/modal explicativo con foco de retorno. | Sin cambios. |

Permisos de negocio: PERMISSION_NOT_DEFINED. Estados READY, EMPTY, NOT_AVAILABLE, ERROR, STALE y BLOCKED son distintos; se dibujan solo cuando pertenecen al contrato concreto de cada pantalla. No se presupone `CONFLICT`. No incluir crear orden, aprobar, asignar ni cerrar desde este resumen.

---

# AS-01 — Assets List / Hierarchy Explorer

**Tipo:** principal. **Arquetipo:** Data Explorer.  
**Madurez:** UI_READ_CONTRACT ACCEPTED; PHYSICAL_SOURCE DEFERRED.  
**Tarea:** encontrar inequívocamente un activo y abrir su contexto.  
**Éxito:** seleccionar el registro dentro del proyecto autorizado, distinguiendo dato ausente de error.

## Página 1 de 4 — Plano visual sin ejemplo

**Composición**

1. Shell compartido y Page Header “Assets”. El contexto global permanece sin proyecto; la zona principal muestra el estado “Select a project to view assets”, sin skeleton ni consulta pendiente. Filtros y tabla quedan inactivos hasta recibir ProjectContext válido.
2. Hero compacto “Find equipment in your project”: diagrama abstracto de jerarquía, no fotografía ni registro.
3. Search row “Asset code or description”.
4. Filtros Equipment Type, Location, Lifecycle Status y Criticality.
5. Data Explorer con columnas Asset Code, Description, Equipment Type, Location, Criticality, Lifecycle Status.
6. Inspector opcional read-only tras selección, con CTA “Open asset”; solo si no perjudica la tabla. El contrato mínimo no lo exige.
7. Paginación/continuation solo si la fuente lo devuelve.
8. State Surface con estados diferentes para loading, no results, unavailable, stale y error.

**Mapeo de componentes**

| Región | Componente/patrón | Estado y uso |
|---|---|---|
| Sidebar | cmp_SidebarNav | PULSE ACTIVE; items/scope CMMS pendientes de integración. |
| Contexto global | cmp_CMMS_GlobalContextBar | GAP/TO_VALIDATE; proyecto separado de los filtros del listado. |
| Page Header | cmp_PageHeaderPro | PULSE PDS_CANDIDATE; validar pantalla consumidora. |
| Grid | cmp_DataTableProV2 | PULSE PDS_CANDIDATE; contrato de filas, selección, paginación y accesibilidad por validar en CMMS. |
| Search/filter | cmp_SearchBox/filtros host | REFERENCE_ONLY hasta verificar contratos de componentes existentes. |
| Inspector | cmp_DetailDrawer_1 | PULSE ACTIVE para Punches; no reutilizar sin comprobar contrato Asset. |
| Estados | cmp_EmptyState | PULSE PDS_CANDIDATE; adaptar a estados CMMS. |
| Hero jerárquico | Diagrama local | LOCAL DESIGN; no crear shared component por decoración. |

Search V1 opera sobre AssetCode/Description. Filtros: EquipmentTypeCode, LocationScope, LifecycleStatusCode y CriticalityCode. Orden inicial AssetCode ASC. No cargar ficha técnica, documentos o resumen por cada fila. No se habilita alta, edición, bulk update ni creación de WO.

## Página 2 de 4 — Propósito, capacidades y funciones

Assets List es el buscador del maestro de activos. Permite buscar por un código conocido o explorar mediante filtros. La tabla ofrece contexto suficiente para diferenciar registros sin cargar en cada fila toda su documentación o especificaciones.

La capacidad es localizar activos mantenibles dentro del alcance autorizado. Las funciones son buscar, filtrar por tipo/ubicación/estado/criticidad, usar la ordenación predeterminada AssetCode ASC y abrir el detalle. La ordenación por otras columnas queda TO_VALIDATE hasta que el contrato enumere claves y direcciones permitidas. El read model es ligero; la ficha técnica y los documentos se cargan después en AS-02.

El contrato de lectura está aceptado, pero la fuente física está diferida. El Functional Lab puede usar fixtures controladas. Por eso el diseño define semántica y columnas, no tablas de almacenamiento ni rendimiento real. El scope y permisos deben aplicarse en el adapter/backend; el filtro visual no es una frontera de seguridad.

Según este contrato, la pantalla es read-only. No crea ni edita activos ni órdenes. Un resultado vacío se presenta como “No results”; un fallo como “Error”; una fuente no disponible como “Unavailable”. No se disfraza un error como una tabla sin filas.

**En sencillo:** este es el buscador de equipos mantenibles; primero localiza el equipo y después abre su ficha.

## Página 3 de 4 — Recorrido ilustrado P-101

**Fuente de detalle:** p101-asset-detail.v1.json v1.0.0, `ASSET_DETAIL_UI_VALIDATION` / `SYNTHETIC_FIXTURE_ONLY`. Esta fixture no contiene el envelope de lista AS-01 ni un ProjectContext. Para representar el recorrido completo, el harness aporta un contexto de proyecto sintético explícito (`DEMO-PROJECT-P101`) y una proyección AS-01 separada, derivada solo de los campos de identidad permitidos en `asset`. Esa proyección se debe formalizar como fixture de lista antes de considerar ejecutable la prueba; no se atribuye al JSON de detalle.

| Paso | Acción | Respuesta | Resultado |
|---|---|---|---|
| 1 | En el harness, activa el contexto sintético `DEMO-PROJECT-P101`. | El shell etiqueta el scope como demo; el contexto procede del harness, no del JSON de detalle. | La consulta queda acotada explícitamente. |
| 2 | Abre Assets. | El adapter de demo consulta una proyección AS-01 separada; la fuente actual disponible solo es una fixture de detalle. | El dossier no presenta una lista como si ya existiera. |
| 3 | Busca P-101 en la proyección. | La fila de ejemplo usa código, descripción, tipo, ubicación, criticidad y estado tomados del nodo `asset`; muestra “Synthetic fixture”. | La procedencia sintética permanece visible. |
| 4 | Abre “Open asset”. | Navega a AS-02 con `AssetCode=P-101`, no con índice de fila. | La ficha consulta la fixture de detalle por clave estable. |

En producción se requiere ProjectContext. La ubicación demostrativa no prueba un projectId corporativo ni una regla real de criticidad.

## Página 4 de 4 — Interacciones y transiciones

| Control | Regla | Recuperación/efecto |
|---|---|---|
| Project Context | ProjectContext requerido por contrato. Sin proyecto no se dispara consulta dependiente. | Mostrar contexto requerido; permanece en AS-01. |
| Search | SearchText opcional; al menos AssetCode/Description. | Cambiar criterio reinicia continuation. Distinguir vacío, unavailable y error. |
| Filters | Equipment Type, Location, Lifecycle Status, Criticality. | Mostrar filtros activos; no limpiar búsqueda silenciosamente. |
| Sort | AssetCode ASC por defecto. No hay otras claves/direcciones confirmadas. | Indicador solo para el orden activo; otras columnas no se ofrecen como ordenables hasta ampliar contrato. |
| Continuation | Usar token solo si la fuente lo devuelve. | Loading localizado; prevenir solicitudes duplicadas pendientes. |
| Select/Open | AssetCode válido del resultado. | Si queda stale, pedir recarga; no abrir registro por índice. |
| Return | Navegación atrás. | Restaurar search, filtros, orden, page y selección si el host puede. |

La seguridad limita scope en el adapter. No hay escrituras. Solo se representan los estados definidos en el contrato de lectura. `CONFLICT` no está en su vocabulario y queda TO_VALIDATE; no se muestra como estado implementado. El grid necesita teclado, foco, selección no solo por color y headers accesibles. Error no equivale a lista vacía; retry conserva los mismos criterios.

---

# AS-02 — Asset Detail / Object 360

**Tipo:** secundaria. **Arquetipo:** Object 360.  
**Madurez:** read contract CONTRACT_V1 / READ_ONLY / IMPLEMENTATION_PENDING.  
**Tarea:** comprender identidad, contexto técnico y referencias disponibles sin duplicar la autoridad de sus fuentes.  
**Éxito:** distinguir qué dato está disponible, su procedencia y qué contexto sigue sin confirmación.

## Página 1 de 4 — Plano visual sin ejemplo

**Composición**

1. Shell, Global Context Bar y Page Header “Asset detail”; breadcrumb “Assets / Asset detail”.
2. Asset Identity Hero: Type Illustration, Asset Code, descripción y Equipment Type; lifecycle/criticidad/ubicación solo cuando read model lo entregue.
3. Context Strip para objeto y freshness; no KPI.
4. Workspace con Overview, Technical Profile, Engineering Context, Visuals y Maintenance como secciones candidatas; tabs exactas TO_VALIDATE.
5. Technical Specification Grid agrupada por secciones; value, unit, availability y provenance compacta.
6. Engineering Context Panel con fuentes/documentos como referencias; acción Open solo con URI.
7. Visual Gallery separa Type Illustration, Model Image y Asset Photo; no tiene controles orbit/rotate.
8. Maintenance Context read-only; null no se convierte en cero ni fecha “sin vencimiento”.
9. Estados por panel para que un error documental no oculte identidad válida.

**Mapeo de componentes**

| Componente | Estado | Contrato/guardrail |
|---|---|---|
| cmp_SidebarNav | PULSE ACTIVE | Integración CMMS por validar. |
| cmp_CMMS_GlobalContextBar | GAP/TO_VALIDATE | Global context, distinto del objeto AssetCode. |
| cmp_PageHeaderPro | PULSE PDS_CANDIDATE | N1 identidad; sin KPI ni atributos técnicos extensos. |
| cmp_CMMS_AssetIdentityHero_RC0 | CMMS TO_VALIDATE | Identidad/ilustración; no KPI. |
| cmp_CMMS_TechnicalValue_RC0 | CMMS TO_VALIDATE | Value + unit + availability/provenance; unavailable nunca es 0. |
| cmp_CMMS_TechnicalSpecificationGrid_RC0 | CMMS TO_VALIDATE | Orden/agrupación; no calcula ni convierte unidades. |
| cmp_CMMS_EngineeringContextPanel_RC0 | CMMS TO_VALIDATE | Referencias existentes; no almacena archivos binarios. |
| cmp_CMMS_ProvenanceBadge_RC0 | CMMS TO_VALIDATE | Junto al dato; marcar STALE según contrato. CONFLICT y OVERRIDE solo se contemplan si se incorporan al vocabulario; TO_VALIDATE. |
| cmp_CMMS_AssetVisualGallery_RC0 | CMMS TO_VALIDATE | Distingue ilustración, imagen de modelo y foto; sin fake 3D. |
| cmp_CMMS_HierarchyPath_RC0 | CMMS TO_VALIDATE | FLH y ADR nunca se funden. |
| cmp_CMMS_MaintenanceSummary_RC0 | BLOCKED_UNTIL_READ_MODEL | Sin counts/due si null o unavailable. |

La pantalla consume CMMS_GetAssetDetail(AssetCode); no resuelve autoridad ni hace cálculos. NOT_FOUND no se transforma en ficha vacía. La ausencia de foto no se cubre en silencio con una ilustración.

## Página 2 de 4 — Propósito, capacidades y funciones

Asset Detail reúne lo necesario para entender un activo mantenible. Primero responde qué equipo es y dónde se encuentra. Después permite consultar sus características técnicas, el contexto de ingeniería, documentos/referencias y datos de mantenimiento solo cuando estén disponibles.

La capacidad es dar una vista coherente sin convertir CMMS en maestro de todos los datos. Identidad, clasificación, ubicación, especificaciones, referencias de ingeniería y resumen de mantenimiento son capas relacionadas, pero cada una puede tener fuente, vigencia y autoridad diferentes. La pantalla presenta el read model ya resuelto y conserva la procedencia; no decide cuál sistema prevalece.

La persona cambia entre secciones, abre referencias con URI autorizado, revisa jerarquía funcional o física por separado y vuelve a la lista sin perder la búsqueda. Edición requiere contrato y permisos explícitos. Esta versión es read-only. La pantalla no calcula vencimientos, Health Index ni estado de órdenes.

En el ejemplo, la ilustración procede de la colección técnica AssetPlan y solo identifica el tipo de equipo. La ficha es una fixture sintética de validación visual. El resumen de mantenimiento es parcial y contiene valores nulos; no se muestran como cero ni como prueba operativa.

**En sencillo:** es la ficha de referencia del equipo. Permite entender qué sabemos, de dónde procede y qué sigue sin estar disponible.

## Página 3 de 4 — Recorrido ilustrado P-101

**Fixture:** p101-asset-detail.v1.json v1.0.0. Estado SYNTHETIC_FIXTURE_ONLY; no representa registro productivo ni fuente oficial.

| Paso | Acción | Respuesta | Dato/estado |
|---|---|---|---|
| 1 | Abre P-101 desde AS-01. | Solicita AssetCode=P-101 y muestra skeleton localizado. | Ficha completa no se carga en tabla previa. |
| 2 | Revisa el hero. | “P-101 — Bomba centrífuga de agua de refrigeración”; tipo “Pump — Centrifugal Horizontal”; “In operation”; criticidad “A”. | Etiqueta de fixture sintética; no colorear criticidad sin perfil gobernado. |
| 3 | Consulta Technical Profile. | Duty flow 120 m³/h; Duty pressure 6 bar; redundancia P-102. Manufacturer/Model: “Unavailable”. | Provenance de contexto de ingeniería demo; valores no aprobados. |
| 4 | Revisa Engineering Context. | Fuentes demo; Ficha técnica, P&ID y Manual O&M como REFERENCE_ONLY. | Sin URI no se habilita Open. |
| 5 | Consulta Visuals. | Ilustración de bomba rotulada “Type illustration”. | AssetPlan Industrial Technical 3D; no es foto ni modelo 3D navegable. |
| 6 | Abre Maintenance. | Estado PARTIAL_DEMO; plan conceptual; órdenes y próxima fecha null/unavailable. | No inferir cero órdenes ni vencimiento. |
| 7 | Vuelve a Assets. | Se conserva búsqueda P-101/contexto. | Sin escrituras. |

Recurso visual: ap-eq-pump-centrifugal-horizontal.png. Si no carga, fallback con alt text y estado visual no disponible.

## Página 4 de 4 — Interacciones y transiciones

| Acción | Precondición/validación | Efecto/recuperación |
|---|---|---|
| Cargar detalle | AssetCode estable recibido desde AS-01. | Estados READY, STALE, NOT_FOUND, UNAVAILABLE o ERROR; not found no es ficha vacía. |
| Secciones/tabs | Panel habilitado por contrato; AssetCode válido. | Navegación interna, foco accesible; cada panel tiene estado independiente. |
| Ver procedencia | Provenance disponible o freshness/conflict relevante. | Drawer de solo lectura con tipo, fuente y freshness; vuelta al mismo campo. |
| Abrir documento/fuente | openReference/URI válido. | Si solo hay referencia textual, indicar REFERENCE_ONLY; no fingir apertura. |
| Ver jerarquía | locationPath o relación ADR existente. | Etiquetar FLH_PATH o ADR_PATH, no combinar; navegación host-owned. |
| Abrir visual | VisualContext READY con item seleccionado. | Separar kind; fullscreen solo ampliación estática si se implementa. |
| Abrir mantenimiento | MaintenanceContext disponible. | null/unavailable se explica; navegar solo con IDs presentes. |
| Editar activo | Fuera del contrato read-only. | No mostrar habilitado; no escritura ni evento. |
| Volver a Assets | Origen de lista conocido. | Restaurar filtros, búsqueda y selección si el host lo soporta. |

Seguridad de lectura por scope; no se infieren roles. STALE conserva el último valor solo si el read model lo permite. ERROR no se presenta como dato vigente. La pantalla no tiene side effects. Alt text diferencia ilustración/foto; controles con teclado y estados comunicados por texto/icono.

---

## Gap compartido propuesto — Global Context Bar

**Nombre de trabajo:** cmp_CMMS_GlobalContextBar_RC0. Estado TO_VALIDATE; no implementado.  
**Motivo:** requisito de Rubén de separar contexto global de la identidad de página y del contexto de objeto. El catálogo contiene Project/Case Context como capability candidata, pero no un componente validado con esta barra.

Responsabilidad: presentar contexto global seleccionado y abrir selector cuando exista origen de proyectos autorizado. No aplica seguridad, no cambia datos de negocio, no sustituye AssetCode ni crea entidades.

Contrato inicial por detallar: etiqueta/valor resoluble, estado del contexto, disponibilidad de selector, evento host-owned de selección, loading/error y AccessibleLabel. El host valida permiso y resuelve navegación.

## Gaps y decisiones del lote

- OPS-01 requiere Operations Overview Read Model (lista, KPI, excepción, freshness y navegación).
- AS-01 requiere adaptar DataTableProV2 y resolver Search/Filter/paginación.
- AS-02 necesita implementar y validar los componentes AE-3; no crear clones locales para fingir que están listos.
- No se propone PageHeroPro global todavía: los heroes usan ilustración contextual y Asset Identity Hero cuando el objeto lo requiere. Revaluar con evidencia de siguientes lotes.

## Trazabilidad

| Ruta | Secuencia | Salida |
|---|---|---|
| CMMS-E2E-01 P-101 | AS-01 → AS-02 → futura ruta RCM | Contexto de activo; no añade estrategia/plan por abrir la ficha. |
| Navegación transversal | OPS-01 → AS-01 → AS-02 | Llega al activo sin KPI inventado. |
| Mantenimiento | AS-02 → PMP/WO | Solo si read model aporta referencias; en esta versión es parcial. |

## Cierre del lote

- [x] Cuatro páginas documentadas por cada experiencia.
- [x] UI en inglés, explicación en español.
- [x] Sidebar, global context bar, Page Header e imagen contextual reflejados.
- [x] Componentes IAP/PULSE etiquetados con lifecycle real.
- [x] Sin KPIs inventados; sin convertir null/unavailable en cero.
- [x] Type Illustration separada de foto/modelo 3D.
- [x] P-101 etiquetado sintético y no presentado como dato oficial.
- [ ] Render visual de las doce páginas revisado.
- [ ] Aprobación visual.
- [ ] Componentes/adaptaciones validados en Power Apps Studio.
