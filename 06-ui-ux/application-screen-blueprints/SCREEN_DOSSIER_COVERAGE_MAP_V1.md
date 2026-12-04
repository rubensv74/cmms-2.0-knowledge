# CMMS 2.0 — Mapa de cobertura del dossier de pantallas

**Versión:** 1.6 · **Estado:** Lote 01, edición 1.5, tras auditoría editorial final y correcciones de coherencia, legibilidad y correspondencia entre acciones y controles. Lote 02, edición 1.0, sigue publicado en apaisado y requiere remaquetación según el estándar actualizado. Las experiencias siguen siendo propuestas conceptuales pendientes de validación funcional.  
**Estándar:** [Dossier premium por pantalla](PREMIUM_SCREEN_DOSSIER_STANDARD_V1.md)  
**Fuente canónica:** [Screen Map V1](../../07-it-handoff/05-ui/screen-map.md)  
**Regla de conteo:** experiencias canónicas, no IDs APP heredados, marcos, pestañas, modales ni pasos.

## 1. Resultado

Screen Map V1 contiene **21 experiencias canónicas propuestas**, incluidas vistas internas y dos futuras de inventario. APP-01–APP-31 son superficies candidatas anteriores, no 31 destinos confirmados. Esta matriz aplica cinco bloques de contenido por experiencia, sin fijar una cuota de páginas ni declarar aprobadas las pantallas, componentes o reglas. El Lote 01 ocupa 21 páginas: tres planos de interfaz apaisados y 18 páginas editoriales verticales. Cada experiencia mantiene el problema y las capacidades, las zonas y su interpretación, el recorrido P-101 y las interacciones; las explicaciones de zonas y los recorridos se reparten en dos páginas para conservar el tamaño del texto y el hilo narrativo. La edición 1.5 armoniza el estado neutro de las pantallas, los datos didácticos y los pasos descritos, y hace visible cuándo una búsqueda aún no está disponible. Los términos de trabajo internos se mantienen fuera del PDF.

La biblioteca IAP/CMMS no está completamente validada en Studio. Sidebar, contexto y page header son candidatos de adaptación; varias piezas son TO_VALIDATE o REFERENCE_ONLY. El dossier debe mostrar esta realidad y usar composición premium sin inventar una falsa madurez.

### Producción por lotes

| Lote | Experiencias | Estado |
|---|---|---|
| 01 | OPS-01, AS-01, AS-02 | PDF gerencial de 21 páginas, edición 1.5. Cada experiencia se distribuye en siete páginas: plano completo apaisado, propósito y capacidades, dos páginas para explicar las zonas, dos páginas para el recorrido P-101 y una página de interacciones y transiciones. Las explicaciones son verticales y priorizan lectura cómoda. Propuesta conceptual; no validada en Power Apps Studio. [Abrir PDF](batches/CMMS_2.0_Dossier_Gerencia_Lote_01_v1.5.pdf) |
| 02 | AS-03, AS-04, MSL-01 | PDF gerencial de 15 páginas, edición 1.0. Primera publicación apaisada; requiere remaquetación en formato vertical primero según el estándar actualizado. Propuesta conceptual; no validada en Power Apps Studio. [Consultar edición vigente](batches/CMMS_2.0_Dossier_Gerencia_Lote_02_v1.0.pdf) |

## 2. Aplicación del dossier por experiencia

P1–P5 indican el contenido requerido por el estándar. La página 4 no se rellena con datos inventados: si falta una base demostrativa, se exponen las condiciones necesarias. FUTURE indica diseño conceptual, no capacidad actual.

| ID canónico | Tipo | P1 · Plano visual | P2 · Problema y capacidades | P3 · Zonas y datos | P4 · Ejemplo/recorrido | P5 · Interacción y transición |
|---|---|---|---|---|---|
| OPS-01 Operations Overview | Principal | Shell premium y accesos a áreas de trabajo; llamadas numeradas sobre los controles visibles. | Orientar a la persona para elegir el área adecuada; explica expresamente que no presenta estado operativo. | Proyecto, navegación, mensaje de orientación y tarjetas; sin KPI ni alertas no sustentadas. | Acceso a Assets para localizar P-101, sujeto a proyecto y datos de demostración preparados. | Selección de proyecto, navegación, ayuda y retorno al resumen; consulta y orientación. |
| AS-01 Assets List / Hierarchy Explorer | Principal | Lista y selector de exploración jerárquica; plano sin valores de ejemplo y con llamadas vinculadas. | Localizar con seguridad un activo entre coincidencias; separar tipo, ubicación funcional y estructura física. | Código, descripción, filtros, criticidad, estado, ubicación y tipo de jerarquía; aclara qué no debe deducirse. | Buscar P-101 y verificar los campos antes de abrir la ficha; requiere proyecto y fila sintética preparada. | Búsqueda, filtros, estados sin resultados/error, selector Lista/Jerarquía y transición a AS-02. |
| AS-02 Asset Detail / Object 360 | Secundaria | Ficha con identidad, secciones y regiones de perfil técnico e ingeniería; llamadas solo sobre elementos visibles. | Reunir el contexto del activo y reconocer los límites de una vista de consulta. | Identidad, valores técnicos con unidad, referencias, representación visual, relaciones y mantenimiento; faltantes no se convierten en ceros. | Consultar la ficha didáctica P-101, incluidos datos parciales y referencias sin enlace disponible. | Cambio de sección, apertura condicionada de referencias, navegación relacionada y retorno a Assets; sin edición en esta vista. |
| AS-03 Asset Create / Edit | Secundaria | Formulario por secciones con identidad, clasificación/ubicación, estructura física y procedencia; llamadas numeradas enlazadas al plano. | Explica cómo dar de alta o corregir un equipo sin perder coherencia entre ubicación funcional, relación física y fuentes de datos. | Se detallan código, descripción, tipo, fabricante/modelo/serie, estado, ubicación, activo padre, relación y campos técnicos; distingue dato ausente de valor cero. | Recorrido P-101 de consulta y preparación: comprueba identidad y relaciones, no inventa datos ausentes y cancela sin guardar. | Acceso, permisos, validación, guardado, conflicto y retorno a ficha; la ruta de entrada desde Assets/Asset Detail queda pendiente de dibujar/confirmar. |
| AS-04 Equipment Type Library | Secundaria de administración | Biblioteca de tipos con contexto de versión, catálogo seleccionable y áreas de definición, campos técnicos y mapeo visual. | Explica cómo mantener un lenguaje común para clasificar equipos y presentar sus datos técnicos. | Se explican código, nombre, clasificación, aplicabilidad, unidad, obligatoriedad, autoridad e ilustración existente; no crea campos ni almacena imágenes desde aquí. | Recorrido P-101 para revisar el tipo y sus campos; el código exacto de catálogo debe confirmarse antes de convertirlo en dato real. | Seleccionar versión, buscar tipo, revisar/cambiar configuración y comprobar estado; autoridad, permisos y publicación por versión requieren definición. |
| MSL-01 Maintenance Standards Library | Principal | Biblioteca de consulta con búsqueda, filtros por tipo/fuente/revisión/estado, resultados y ruta visible hacia el plan. | Explica cómo localizar una fuente de mantenimiento trazable y por qué consultar un estándar no significa adoptarlo. | Se explican identidad de la fuente, tipo aplicable, procedencia, revisión y estado; resultados vacíos distinguen ausencia de coincidencia de error. | Recorrido P-101 conserva la ausencia de estándar autorizado aplicable en ese ámbito y evita sustituirla por otro tipo de equipo. | Buscar, filtrar, comparar cuando haya varias revisiones, abrir detalle/referencia y derivar una referencia revisada; adopción en el plan queda separada. |
| MSL-02 Standard Detail / Revision | Secundaria | Master/detail; Provenance Badge, Technical Value y Audit Timeline TO_VALIDATE/condicionados a consumidor. | Entender contenido, revisión, aplicabilidad, fuente y diferencias. | Contenido, vigencia, fuente, revisión y cambios; separa requisito del estándar de decisión del proyecto. | Fixture estándar versionada requerida; no transferir estándar Unit 303 a P-101. | Comparar/solicitar adopción según autoridad; revisión publicada inmutable. |
| MSL-03 Job Plan / Operations Detail | Secundaria | Operational Review/detail; operaciones, Document Set y provenance según contrato. | Consultar pasos, recursos y herramientas de preparación reusable, separada del intervalo. | Operaciones, pasos, recursos e instrucciones; aclara qué prepara la ejecución y qué no define la frecuencia. | Fixture Job Plan necesaria; no derivar operaciones de una ilustración. | Navegar entre revisión y origen; no crear WO ni cambiar plan. |
| REL-01 Reliability Engineering Workbench | Principal | Operational Review; RCM Decision Flow y Risk Matrix TO_VALIDATE; Technical Value y Evidence Drawer candidatos. | Examinar fallos/consecuencias para fundamentar recomendación, diferenciando cálculo y juicio humano. | Función, modo de fallo, consecuencia, riesgo y recomendación; separa dato calculado, evidencia y juicio técnico. | NAPP-P101-SYN-001/C01: FM-03 y cifras candidatas etiquetadas. | 9 workspaces internos; rama, evidencia, reset y handoff a PMP-02. |
| PMP-01 Project Maintenance Plans | Principal | Data Explorer; Data Grid REFERENCE_ONLY, Action Toolbar y State Surface; summary solo con contrato. | Consultar versiones, cobertura y estado de planes del proyecto. | Proyecto, alcance, estado, versión y cobertura del plan; permite comparar planes sin inferir aprobación por el nombre. | Fixture de plan necesaria; estado C03 sin borrador no parece un plan existente. | Abrir PMP-02/PMP-T01, filtrar y conservar contexto. |
| PMP-02 Project Maintenance Plan Studio | Secundaria | Configuration/Workflow Studio; evaluar Maintenance Activity Matrix, Source/Provenance Rail y Review Gate Panel como gaps compartidos. | Adopción, ajuste y justificación de actividades y publicación gobernada del Plan de Mantenimiento Aprobado. | Actividad, fuente, intervalo, aplicabilidad y estado de revisión; ayuda a entender qué se propone y qué debe resolverse. | C03 actual: cero actividades elegibles, dos orígenes pendientes, sin draft; E2E-01 es otro carril. | Edición/versionado, dirty state, aplicabilidad y publicación solo con autoridad/contrato. |
| PMP-T01 Triggers & Forecast | Interna de PMP-01/02 | Timeline/forecast interno; State Surface; cronología semántica, no gráfico decorativo. | Diferenciar forecast, release, vencimiento y WO. | Fechas previstas, liberación, vencimiento, ventana y orden vinculada; distingue conceptos temporales con significado distinto. | E2E-01 sintético con fechas y vínculo declarados como escenario. | Lectura, filtros definidos, abrir WO existente; visualizar no materializa demanda. |
| WO-01 Work Orders Control Center | Principal | Operational Control/Exception Queue según necesidad; Data Grid y Action Toolbar en estado de referencia. | Encontrar órdenes por estado, origen y fecha. | Código, estado, origen, activo, prioridad y fechas; facilita priorizar consultas sin convertir una lista en decisión automática. | E2E-01 solo para WO ya narrada; necesita colección suficiente para mostrar volumen. | Buscar/filtrar/abrir WO-02; acciones masivas/correctivas sin contrato no se muestran. |
| WO-02 Work Order Detail | Secundaria | Object 360 de orden; contexto, alcance/origen, job plan, asignación, findings y transiciones. | Entender historia y preparación de la orden antes de ejecución/cierre. | Activo, alcance, origen, plan, asignación, estado y fechas; da contexto de la orden y separa planificado de ejecutado. | E2E-01 WO-2041 sintética; separar due date, ventana y actuals. | Navegar a WO-03/04, activo/plan; distinguir lectura de acciones por estado. |
| WO-03 Work Execution Workspace | Secundaria | Operational Workspace; WO-T01 interno; Technical Value, Evidence/Attachment y State Surface conforme contrato. | Registrar trabajo realizado frente al paquete planificado. | Operación, respuesta, valor y unidad, evidencia y hallazgo; muestra avance sin confundirlo con aprobación de cierre. | E2E-01 muestra feedback ya completado; no es formulario live. | Inicio, registro, validación, envío y recuperación requieren permisos/reglas locales. |
| WO-T01 Digital Checksheets | Interna de WO-03 | Checklist/stepper integrado; controles por validar; progreso derivado de respuestas contractuales. | Seguir operaciones e instrucciones durante la ejecución. | Instrucción, obligatoriedad, respuesta y evidencia; explica qué debe completarse y qué bloquea la continuidad. | Fixture Job Plan/Checklist asociada requerida; no inventar respuestas. | Guardar/continuar, obligatorios, valores, evidencia y findings; no crea WO por paso. |
| WO-04 Technical Closure | Secundaria bajo WO-02 | Review Gate + audit/readiness panel; Audit Timeline TO_VALIDATE si hace falta. | Validar completitud y cerrar técnicamente, separado de cierre financiero y eficacia. | Comprobaciones, pendientes, evidencia, responsable y resultado; permite diferenciar revisión técnica de cierre económico. | E2E-01 cierre sintético ACCEPTED_IN_SCENARIO_ONLY; no aprobación real. | Bloqueos, waiver futuro, confirmación, auditoría y handoff; autoridad pendiente. |
| SCH-01 Backlog & Scheduling Board | Principal | Data Explorer/Operational Control; Data Grid y Action Toolbar como referencias; calendario solo con capacidad validada. | Convertir demanda liberada en trabajo preparado/programado sin alterar vencimiento. | Trabajo liberado, prioridad, ventana y preparación; muestra la demanda programable sin atribuir capacidad no confirmada. | E2E-01 una WO/ventana sintética; no representar capacidad o conflicto inexistente. | Abrir WO-02; reprogramar con ScheduleRevision solo tras permiso/contrato. |
| SCH-T01 Readiness & Assignment | Interna de SCH-01 | Checklist/gate contextual; State Surface; patrón local hasta justificar reutilización. | Explicar preparación, restricciones y resolución por planificador. | Requisito de preparación, restricción, responsable y resolución; hace visible por qué una orden está o no lista. | Fixture concreta requerida; READY_FOR_SCENARIO no es permiso productivo. | Revisar/resolver/waive según contrato; volver conservando selección. |
| INV-01 Spare Parts & Inventory | Principal futura | Data Explorer; Data Grid/Action Toolbar son referencias, no componentes validados; no simular stock. | Describir consulta futura de material, disponibilidad y suministro. | Artículo, almacén, disponibilidad y suministro, cuando haya datos gobernados; no presentar saldo o reserva sin fuente. | FUTURE_FIXTURE_REQUIRED. | No diseñar transacciones antes de ownership, concurrencia y movimientos. |
| INV-02 Spare Part Detail | Secundaria futura | Object 360 de material; provenance/history por validar. | Explicar detalle, compatibilidades y trazabilidad de movimientos. | Identidad, especificación, compatibilidad y movimientos; permite comprender el artículo sin inferir disponibilidad actual. | FUTURE_FIXTURE_REQUIRED. | Volver a INV-01/WO-02; requiere contrato de inventario. |

## 3. Reconciliación APP-01–APP-31

Cada experiencia canónica tendrá cinco bloques editoriales, cuyo número de páginas dependerá de la complejidad y de la legibilidad. No se producirán dossiers completos por cada ID antiguo cuando varios describan el mismo objeto, una pestaña o una acción de otra pantalla.

| APP | Destino/cobertura | Tratamiento |
|---|---|---|
| APP-01–03 | OPS-01 y/o AS-01/02; los lotes previos conservan C00/caso de demo como carril propio. | Reconciliar; no forzar caso sintético en menú de producto. |
| APP-04 | REL-01 con WS-01…WS-09 | Un dossier de experiencia; los workspaces son internos salvo evidencia contraria. |
| APP-05 | MSL-01 | Dossier de biblioteca. |
| APP-06–07 | PMP-02 | Estados/vistas internas del mismo destino. |
| APP-08 | PMP-T01 | Vista interna de previsión. |
| APP-09 | SCH-01 | Dossier de programación. |
| APP-10 | WO-03 + WO-T01 | Ejecución con checklist interno. |
| APP-11 | WO-04 | Cierre técnico; no eficacia. |
| APP-12–14 | MSL-02/03 según MSL-G03 | Tabs/estados posibles; autoridad/versionado pendientes. |
| APP-15–16 | Sin destino actual | FUTURE/NOT_DESIGNED; no inventar administrador de permisos. |
| APP-17–19 | Dominio integración sin destino canónico | FUTURE/DISCOVERY; no simular conexiones. |
| APP-20–23 | INV-01/02 y acciones WO/SCH | Consolidar por tarea; no inventar stock. |
| APP-24–26 | Costes/reporting futuro | Fixture y contrato WM-G04 requeridos; sin importes/KPI ficticios. |
| APP-27–31 | WO-01/02/04, flujo correctivo por descubrir, posible REL-01/PMP-02 eficacia | E2E-04/05 son relatos separados, no workflow aprobado. |

## 4. Gaps de componentes que deben someterse a contrato

El catálogo declara varias piezas como candidatas, referencias o TO_VALIDATE. Antes de crear componentes nuevos se debe comprobar si AssetPlan/PULSE ofrece un contrato reutilizable y probar la adaptación.

| Candidato, no aprobado | Consumidores probables | Motivo y contrato mínimo |
|---|---|---|
| Global Context Bar | Todas las experiencias | Separar proyecto/scope y utilidades globales del Page Header y del contexto de objeto; contrato de selección, estado, permisos host-owned y accesibilidad. GAP / TO_VALIDATE. |
| Maintenance Activity Matrix | PMP-02, REL-01 handoff, MSL-02 | Comparar actividad, fuente/revisión, intervalo, aplicabilidad y decisión; filas tipadas, lectura/edición, estados, eventos y accesibilidad. |
| Governance Gate Panel | PMP-02, WO-04, posible MSL-02 | Mostrar qué falta, por qué y quién tiene autoridad; checks, regla/fuente, actor, acción, explicación, salida y auditoría. |
| Operational Timeline | PMP-T01, WO-02/03/04, SCH-01 | Distinguir forecast/release/due/window/actual/closure; semántica, zona horaria, origen, estado y enlace. |
| Asset Hierarchy Path | AS-01/02/03, REL-01 | Diferenciar relación funcional, clasificación y árbol físico; tipo de relación, nodos y navegación. |
| Execution Feedback Checklist | WO-03/WO-T01 | Alinear operación, respuesta, valor/unidad, evidencia y finding; obligatoriedad, revisión, guardado y eventos. |

Si una pieza tiene un único consumidor, mantenerla local hasta probar repetición. Aplicar siempre REUSE_CMMS → ADAPT_VERIFIED_BASE → EXTEND_SHARED → CREATE_SHARED → LOCAL_ONLY.

## 5. Carriles de ejemplo

| Carril | Experiencias | Regla editorial |
|---|---|---|
| C00/C01 candidato | AS-01/02 y REL-01 cuando el dato esté presente. | P-101 con provenance; no inferir aprobación. |
| C02/C03 vacío | MSL-01 y PMP-02; PMP-01 si se muestra ausencia de plan. | Mantener sin estándar autorizado, cero actividades elegibles y sin draft. |
| CMMS-E2E-01 | PMP-T01, SCH-01, WO-01/02/03/04. | Mantener IDs/fechas sintéticos; no derivar permiso real. |
| Recorrido condicionado o sin escritura | AS-03/04 y MSL-01. | P-101 ilustra la revisión sin inventar una actualización: AS-03 cancela, AS-04 deja pendiente el código exacto del catálogo y MSL-01 mantiene la ausencia autorizada del ámbito. MSL-02/03, WO-T01 y dominios futuros aún requieren sus propios contratos demostrativos. |

P-101 se mantiene como narrativa punta a punta donde las fixtures lo permiten. Inventario, costes, integraciones y permisos tendrán paquetes propios después de definir sus contratos; no se rellenarán con números decorativos.

## 6. Producción y revisión para una entrega sólida

1. Congelar propósito, estados, datos y transiciones desde contratos y Screen Map.
2. Auditar biblioteca IAP/CMMS por experiencia; reutilizar/adaptar antes de proponer.
3. Componer plano visual editable; revisar texto, densidad, breadcrumbs, callouts y shell antes de renderizar.
4. Redactar página 2 desde problema, tarea, capacidad y resultado; revisar lectura no técnica.
5. Explicar en página 3 las zonas, los datos, su significado y límites.
6. Preparar el recorrido P-101 de página 4 con condiciones, pasos y respuestas.
7. Completar la página 5 con permisos, validación, error, recuperación y destino.
7. Revisar consistencia entre pantallas, fechas, context strip, componentes, estados y navegación.
8. Registrar pendientes; la revisión conceptual no es validación en Studio.

### Gate editorial final

- Índice y número de experiencias concuerdan con Screen Map, no con APP-31.
- Ninguna UI parece contener notas editoriales.
- Componente y lifecycle tienen provenance real.
- Páginas 2 narran, no listan controles.
- Recorridos usan fixtures correctas sin mezclar plan/orden.
- No hay KPI, autoridad, resultado ni transacción inventados.
- Texto, breadcrumbs, etiquetas, tablas y anotaciones se leen al tamaño final.
- Gaps visibles como decisión, gate, fixture o componente candidato.
- Se distinguen propuesta visual, definición funcional y validación técnica.
