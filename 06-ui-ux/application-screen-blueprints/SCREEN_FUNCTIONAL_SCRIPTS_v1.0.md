# CMMS 2.0 — Guion funcional para el conjunto de 31 pantallas

**Versión:** 1.0 · **Estado:** especificación para renderización visual · **Interfaz:** inglés · **Fecha:** 10 de diciembre de 2026

Este guion amplía el [Catálogo de renderizaciones v1.1](SCREEN_RENDERING_CATALOG_v1.1.md). Los IDs APP-01–APP-31 se usan únicamente para trazabilidad en este documento, los nombres de archivo y el índice del repositorio. **No se mostrarán como etiquetas, títulos, códigos ni marcas dentro de las imágenes.**

Las pantallas son renderizaciones estáticas de alta fidelidad. El dossier y los manifiestos documentarán qué flujos están definidos y cuáles son propuestas futuras. Los datos sintéticos se presentan en las imágenes como contenido de una instancia de demostración, sin colocar advertencias editoriales dentro de la interfaz salvo que la propia tarea exija un estado de calidad/procedencia.

## Convenciones compartidas

- Viewport de escritorio: 1600 × 900. Idioma de interfaz: inglés.
- Identidad visual de referencia: aplicación PlantWise CMMS con shell común; marca visible clasificada en el manifiesto como propuesta de branding hasta ratificarla en el registro del proyecto.
- Sidebar, barra superior y contexto de proyecto constantes donde aporten orientación; composición del workspace cambia según tarea.
- Datos operativos del caso P-101 proceden de `p101-case.v1.json` y `p101-asset-detail.v1.json`. No trasladar valores de otra fixture ni datos de la imagen de referencia si contradicen esas fuentes.
- El mapa funcional manda sobre los comportamientos. Las acciones no contratadas se representarán en un estado de propuesta futura y no como transacción ya realizada.
- Los modales y estados adicionales llevarán un identificador de estado propio en el índice y se enlazarán a su pantalla padre. No reemplazarán las 31 imágenes principales.

## Guiones por pantalla

### APP-01 · Inicio y selección de caso

- **Interfaz:** `Operations Overview`; destino principal de Inicio.
- **Actor y objetivo:** responsable/planner de mantenimiento; seleccionar o retomar un contexto de demostración y orientarse hacia los activos y el trabajo.
- **Estado inicial:** sesión sin caso o caso sintético ya seleccionado. Mantener el progreso en sesión, sin persistencia asumida.
- **Contenido:** selector de proyecto/caso; tareas recientes solo cuando estén realmente en la fixture; accesos a activos, planes y órdenes; sin KPI ni alertas inventadas.
- **Acciones/estados:** seleccionar, continuar o reiniciar caso; confirmar reinicio si se perdería progreso de sesión; error/empty states como estados suplementarios.
- **Respuesta/siguiente:** se establece el contexto de sesión y se abre el explorador de activos; guardado de progreso no afirmado.
- **Evidencia:** C00, Screen Map OPS-01. Diseño propuesto; no runtime.

### APP-02 · Explorador de activos

- **Interfaz:** `Assets`; arquetipo Data Explorer.
- **Actor y objetivo:** planner/mantenimiento; localizar inequívocamente un activo.
- **Estado inicial:** Demo Plant y caso P-101; lista sintética contiene un único activo.
- **Contenido:** Asset Code, descripción, Equipment Type, ubicación, criticidad y ciclo de vida; filtros por tipo, FLH, estado y criticidad; jerarquía marcada como funcional (FLH), no como árbol físico.
- **Acciones/estados:** búsqueda, filtro, orden, selección de activo; empty/loading/error como suplementarios; crear activo solo si se indica permiso propuesto.
- **Respuesta/siguiente:** abrir el detalle de P-101 conservando filtros y contexto.
- **Evidencia:** contrato AS-01 y fixture P-101. Baseline funcional aceptado; runtime no acreditado.

### APP-03 · Ficha y contexto del activo

- **Interfaz:** `Asset Detail`; arquetipo Object 360; pestañas Overview, Technical Profile, Engineering, Visuals, Maintenance.
- **Actor y objetivo:** ingeniería/mantenimiento; entender el objeto y elegir una siguiente acción válida.
- **Estado inicial:** P-101, bomba centrífuga horizontal. 120 m³/h, 6 bar y redundancia P-102 en reserva automática; fabricante/modelo/serie no disponibles; padre físico no registrado.
- **Contenido:** Type Illustration de la bomba (no foto acreditada del P-101); ubicación funcional Demo Plant > Process Unit A > Cooling Water > Pump Train P-101; no inventar eventos, órdenes abiertas, Health Index ni parent-child físico.
- **Acciones/estados:** cambiar pestaña, ver perfil, abrir referencia si existe destino real; `Edit Asset` y `Create Work Order` solo como acciones propuestas del Screen Map; no mostrar resultado de escritura.
- **Respuesta/siguiente:** AS-01 conserva contexto; crear/editar lleva a AS-03 si su gate existe; ingeniería RCM puede abrirse con P-101.
- **Evidencia:** Asset Screen Architecture V1, Asset Experience Contract V1 y fixture de detalle. Datos sintéticos.

### APP-04 · Ingeniería RCM

- **Interfaz:** `Reliability Engineering`; workbench con resumen de caso, árbol lógico y panel de evidencia.
- **Actor y objetivo:** reliability engineer con revisión humana de mantenimiento/operaciones; justificar una estrategia para el modo de fallo seleccionado.
- **Estado inicial:** P-101, modo FM-03 de rodamientos. Perfil de riesgo DEMO 5×5 aún por validar; respuestas y valores RCM son pedagógicos.
- **Contenido:** función, fallo funcional, modo, efectos, evidencia, preguntas de decisión, factibilidad/efectividad y recomendación; el recorrido completo se divide en workspaces internos, no un formulario interminable.
- **Acciones/estados:** documentar evidencia, avanzar/retroceder sin perder cambios, responder ramas, comparar consecuencia, solicitar revisión y confirmar decisión humana. La matriz de riesgo se presenta configurable.
- **Respuesta/siguiente:** una recomendación versionada candidata se remite a revisión de plan; no publica por sí sola el Plan de Mantenimiento Aprobado.
- **Estados adicionales:** pregunta/ramificación RCM, confirmación humana, advertencia de datos y retorno desde revisión.
- **Evidencia:** C01 parcial, journey RCM y fixture P-101. Ilustrativo; no scoring RCM.

### APP-05 · Biblioteca y adopción de estándares

- **Interfaz:** `Maintenance Standards`; biblioteca con filtros y vista de detalle.
- **Actor y objetivo:** especialista de estándares; encontrar una fuente versionada y decidir si se plantea su adopción.
- **Estado inicial:** sin estándar autorizado en la fixture.
- **Contenido:** búsqueda por tipo de equipo, versión, proveedor y vigencia; estado vacío explícito; fuente/documentos solo si existen.
- **Acciones/estados:** buscar, filtrar, inspeccionar detalle; adoptar solo desde una revisión autorizada y por decisión humana; estado de adopción bloqueada cuando falta fuente.
- **Respuesta/siguiente:** abrir detalle MSL-02 o iniciar propuesta en PMP-02; en fixture actual no se crea adopción.
- **Evidencia:** C02 y lote visual APP-05–07. Estado vacío/bloqueado vigente.

### APP-06 · Constructor del Plan del Proyecto

- **Interfaz:** `Project Maintenance Plan`; estado interno de edición de PMP-02.
- **Actor y objetivo:** planner/ingeniería; revisar actividades candidatas, aplicabilidad, fuentes y excepciones.
- **Estado inicial:** cero actividades elegibles y ausencia de un borrador coherente en la fixture actual.
- **Contenido:** barra de progreso, panel de fuente, tabla de actividades vacía con explicación, filtros y resumen de gates.
- **Acciones/estados:** explorar fuentes y condiciones de aplicabilidad; cualquier acción de añadir/guardar se muestra deshabilitada en el caso vacío.
- **Respuesta/siguiente:** revisión bloqueada; no hay envío a publicación ni salida persistida.
- **Evidencia:** C03 y revisión 0.7 de inventario. Vista interna; runtime no afirmado.

### APP-07 · Revisión y publicación del Plan

- **Interfaz:** `Plan Review`; estado interno de PMP-02.
- **Actor y objetivo:** responsable de revisión/autoridad propuesta; comprobar completitud y gates.
- **Estado inicial:** `NO DRAFT / NOT EVALUABLE` en el caso actual.
- **Contenido:** resumen de revisión, secciones requeridas, advertencias, comentarios y acciones de devolver/aprobar/publicar solo en vista de propuesta futura.
- **Acciones/estados:** inspeccionar faltantes y volver al constructor; sin aprobación/publicación habilitada con la fixture actual.
- **Respuesta/siguiente:** no cambia versión ni crea plan publicado.
- **Evidencia:** C03/C04 y lote APP-05–07.

### APP-08 · Previsión y trabajo debido

- **Interfaz:** `Trigger & Forecast`; workspace interno de PMP-T01.
- **Actor y objetivo:** planner; distinguir forecast, vencimiento, liberación y orden real.
- **Estado inicial:** para la fixture vacía APP-05–07 no hay plan ni ocurrencia. Si la imagen necesita una ocurrencia, usar un paquete E2E independiente aprobado para ilustración y mantener trazabilidad.
- **Contenido:** línea temporal/tabla con regla, próxima ocurrencia, ventana de liberación, vencimiento, fuente y estado; forecast marcado distinto de WO.
- **Acciones/estados:** filtrar periodo, inspeccionar regla y abrir una WO solo si existe en fixture; la vista no genera trabajo al abrirse.
- **Respuesta/siguiente:** abre detalle de plan u orden, sin transacción de generación implícita.
- **Evidencia:** C04, Triggering contract y Screen Map. Datos E2E separados; definición de valores por fixture antes de render.

### APP-09 · Preparación y programación

- **Interfaz:** `Backlog & Scheduling`; arquetipo Operational Planning Board.
- **Actor y objetivo:** planner/scheduler; revisar readiness y proponer una ventana/asignación.
- **Estado inicial:** usar exclusivamente CMMS-E2E-01 cuando se presente una orden; no importar datos de la fixture vacía de estándares.
- **Contenido:** backlog filtrable, restricciones, readiness por recursos/materiales/permisos, calendario y panel de selección; disponibilidad local se marca como sintética.
- **Acciones/estados:** inspeccionar paquetes; proponer o ajustar ScheduleAssignment; revisar conflicto; cancelar preservando propuesta.
- **Respuesta/siguiente:** guarda una revisión de asignación solo como comportamiento propuesto; no altera DueAt ni el plan de mantenimiento.
- **Evidencia:** C05 y planning/scheduling contract. Capacidad/calendario locales no validados.

### APP-10 · Ejecución y feedback

- **Interfaz:** `Work Execution`; workspace de WO-03 con checklist interno.
- **Actor y objetivo:** ejecutor; consultar paquete liberado y registrar trabajo realizado.
- **Estado inicial:** orden sintética E2E-01 liberada, identificador y fechas solo desde fixture aprobada.
- **Contenido:** alcance, procedimientos, lecturas, recursos, tiempos, evidencias y hallazgos; tabs/steps de ejecución según contrato.
- **Acciones/estados:** empezar, guardar feedback, completar operación y remitir hallazgo; estados de carga/error y pérdida de conexión solo si soportados.
- **Respuesta/siguiente:** entrega actuals/findings a WO-04; no cierra técnicamente automáticamente.
- **Evidencia:** C06 y execution feedback contract. Runtime/operación real no acreditados.

### APP-11 · Cierre técnico

- **Interfaz:** `Technical Closure`; secundaria WO-04.
- **Actor y objetivo:** supervisor/planner autorizado; validar completitud del feedback antes del cierre técnico.
- **Estado inicial:** WorkOrder en ejecución completada con actuals/findings sintéticos E2E-01.
- **Contenido:** checklist de completitud, campos por corregir, hallazgos vinculados y resumen de cierre.
- **Acciones/estados:** revisar, devolver con motivo, confirmar hallazgo/waiver si el contrato lo permite, cerrar técnicamente cuando gates pasen.
- **Respuesta/siguiente:** estado técnico de cierre; separado de cierre financiero y revisión de eficacia.
- **Evidencia:** C07/WO-04. Roles y transición runtime pendientes.

### APP-12 · Editor del estándar corporativo

- **Interfaz:** `Standard Revision`; estado futuro interno de Standard Detail.
- **Actor y objetivo:** editor corporativo propuesto; preparar una nueva revisión sin modificar una publicada.
- **Estado inicial:** nueva revisión en borrador, identidad/campos de estándar propuestos.
- **Contenido:** identidad, alcance, aplicabilidad, actividades, frecuencia, referencias y registro de cambios; sin cargar datos corporativos reales.
- **Acciones/estados:** guardar borrador, validar secciones, cancelar y volver; toda persistencia se etiqueta como comportamiento propuesto en el manifiesto.
- **Respuesta/siguiente:** pasa a comparación/revisión futura; no publica.
- **Evidencia:** APP-12/Screen Map crosswalk; autoridad editorial pendiente.

### APP-13 · Versiones e historial del estándar

- **Interfaz:** `Revision History`; tab interna del detalle del estándar.
- **Actor y objetivo:** especialista; entender qué cambió y dónde se usa cada revisión.
- **Estado inicial:** dos revisiones de demostración claramente sintéticas.
- **Contenido:** número de revisión, fecha propuesta, autor genérico, estado, resumen de cambios e impacto de adopción; no afirmar uso real.
- **Acciones/estados:** comparar dos revisiones y abrir detalle; exportar solo si se define.
- **Respuesta/siguiente:** selecciona versión para inspección, sin editar historia.
- **Evidencia:** crosswalk APP-13; reglas de vigencia/impacto futuras.

### APP-14 · Revisión y publicación del estándar

- **Interfaz:** `Standard Review`; gate futuro interno.
- **Actor y objetivo:** revisor propuesto; devolver o aprobar una revisión conforme a reglas futuras.
- **Estado inicial:** revisión de demostración en revisión.
- **Contenido:** diferencias, comentarios, requisitos de aprobación y trazabilidad; actor genérico, no roles corporativos simulados.
- **Acciones/estados:** solicitar cambios y comparar revisión; aprobar/publicar se muestran como propuesta no ejecutada.
- **Respuesta/siguiente:** devuelve al editor o muestra un estado de publicación propuesto; no guardar resultado real.
- **Evidencia:** crosswalk APP-14; roles/ciclo sin acuerdo.

### APP-15 · Matriz de roles y permisos

- **Interfaz:** `Access Policy`; propuesta futura de gobierno de acceso.
- **Actor y objetivo:** administrador de acceso hipotético; revisar cómo podrían expresarse ámbitos y acciones.
- **Estado inicial:** catálogo de roles ficticio de demostración, sin grupos ni personas reales.
- **Contenido:** roles genéricos, áreas de producto y acciones con matriz de permisos; cada elemento figura como propuesta en metadatos.
- **Acciones/estados:** explorar ámbito y seleccionar rol; no guardar cambios ni sugerir que el modelo de seguridad está aprobado.
- **Respuesta/siguiente:** vista de detalle propuesta.
- **Evidencia:** crosswalk APP-15; fuera de v0.20 y sin matriz autorizada.

### APP-16 · Asignación de usuarios y grupos

- **Interfaz:** `User & Group Assignment`; futura.
- **Actor y objetivo:** responsable de acceso hipotético; examinar asignación por grupo y ámbito.
- **Estado inicial:** identidades sintéticas genéricas, no nombres de empleados.
- **Contenido:** grupo, ámbito, rol propuesto, origen de identidad y estado de sincronización claramente de ejemplo.
- **Acciones/estados:** buscar y previsualizar asignaciones; no crear ni sincronizar asignaciones reales.
- **Respuesta/siguiente:** confirmación simulada solo en prototipo narrativo, nunca estado productivo.
- **Evidencia:** crosswalk APP-16; IAM/fuente de identidad pendientes.

### APP-17 · Registro y estado de integraciones

- **Interfaz:** `Integrations`; futura consola.
- **Actor y objetivo:** administrador de integración hipotético; conocer conexiones planeadas y su propósito.
- **Estado inicial:** ninguna integración activa confirmada.
- **Contenido:** catálogo de sistemas candidatos sin marcas de conexión activa; propósito, dirección y dueño como campos pendientes/ejemplo.
- **Acciones/estados:** abrir ficha de integración; no conectar ni mostrar última sincronización real.
- **Respuesta/siguiente:** detalle de configuración futura.
- **Evidencia:** crosswalk APP-17; sistemas/protocolos no elegidos.

### APP-18 · Configuración y mapeo

- **Interfaz:** `Data Mapping`; futura vista de administración.
- **Actor y objetivo:** especialista de integración; proponer correspondencia y transformación entre campos.
- **Estado inicial:** esquema de ejemplo sin conexión real.
- **Contenido:** origen/destino, campo, transformación, regla de validación y vista previa; datasets sintéticos.
- **Acciones/estados:** mapear, validar muestra, guardar borrador como propuesta; rollback aún por decidir.
- **Respuesta/siguiente:** pasa a revisión futura, no despliega mapping.
- **Evidencia:** crosswalk APP-18; protocolo/ownership/versionado pendientes.

### APP-19 · Monitor de sincronizaciones

- **Interfaz:** `Sync Monitor`; futura.
- **Actor y objetivo:** operador hipotético; analizar ejecuciones de integración y errores.
- **Estado inicial:** ejecuciones de demostración rotuladas en ficha/manifest como sintéticas.
- **Contenido:** id, origen, inicio/fin, resultado, registros procesados, errores y opción de revisar detalle; cifras de ejemplo no productivas.
- **Acciones/estados:** filtrar, inspeccionar error, abrir detalle; replay/retry no activo hasta definir idempotencia.
- **Respuesta/siguiente:** abre detalle de ejecución sin reintentar.
- **Evidencia:** crosswalk APP-19; reintentos, retención y autoridad replay pendientes.

### APP-20 · Catálogo de materiales

- **Interfaz:** `Spare Parts & Inventory`; futuro principal.
- **Actor y objetivo:** almacén/mantenimiento; localizar un repuesto por código, descripción, unidad o compatibilidad.
- **Estado inicial:** catálogo sintético con registros de ejemplo, no un maestro CMMS real.
- **Contenido:** código, descripción, unidad, categoría y compatibilidad solo si se propone en manifest; no mostrar cantidad en esta pantalla como stock.
- **Acciones/estados:** buscar, filtrar y abrir detalle; no reservar.
- **Respuesta/siguiente:** detalle de repuesto.
- **Evidencia:** crosswalk APP-20; contrato de catálogo y origen maestro pendientes.

### APP-21 · Existencias por ubicación

- **Interfaz:** `Stock by Location`; futuro detalle.
- **Actor y objetivo:** almacén/planner; comparar saldos por almacén/localización.
- **Estado inicial:** saldos sintéticos explícitamente identificados en el dossier, unidad y fecha de extracción mostradas.
- **Contenido:** total, disponible, reservado, ubicación y frescura; no mezclar con valores en tránsito si no se define.
- **Acciones/estados:** filtrar localización, abrir movimiento; no modificar saldo.
- **Respuesta/siguiente:** detalle o historial; no reserva transaccional.
- **Evidencia:** crosswalk APP-21; ownership y realtime/snapshot pendientes.

### APP-22 · Disponibilidad y reservas

- **Interfaz:** `Material Availability`; panel contextual en Work Order/Scheduling.
- **Actor y objetivo:** planner; evaluar necesidad y disponibilidad de material para el trabajo.
- **Estado inicial:** orden y parte sintéticas con balance de ejemplo.
- **Contenido:** requerido, disponible, reservado, ubicación, fecha de consulta y conflictos.
- **Acciones/estados:** solicitar reserva como acción futura, liberar o cambiar cantidad solo en propuesta.
- **Respuesta/siguiente:** actualiza panel propuesto y vuelve al contexto de orden; sin reserva persistida.
- **Evidencia:** crosswalk APP-22; concurrencia/reglas pendientes.

### APP-23 · Movimientos de inventario

- **Interfaz:** `Inventory Transactions`; propuesta futura.
- **Actor y objetivo:** almacén; registrar o revisar recepción, emisión, devolución y ajuste.
- **Estado inicial:** movimiento de ejemplo en borrador, sin transacción real.
- **Contenido:** material, cantidad/unidad, origen/destino, motivo, referencia de orden y auditoría.
- **Acciones/estados:** seleccionar tipo, revisar datos y cancelar; no confirmar posteo.
- **Respuesta/siguiente:** vista previa de ledger futuro.
- **Evidencia:** crosswalk APP-23; ledger, autorización e integración pendientes.

### APP-24 · Parámetros y códigos de coste

- **Interfaz:** `Cost Configuration`; futura.
- **Actor y objetivo:** control financiero de mantenimiento hipotético; revisar categorías/unidades/códigos.
- **Estado inicial:** catálogo de ejemplo sin moneda/tarifa corporativa.
- **Contenido:** categoría, unidad, código externo y vigencia como campos propuestos; valores claramente sintéticos en fuentes del dossier.
- **Acciones/estados:** buscar, filtrar, abrir configuración; no publicar tarifas.
- **Respuesta/siguiente:** abre captura de costes.
- **Evidencia:** crosswalk APP-24; modelo financiero y propiedad pendientes.

### APP-25 · Captura y revisión de costes

- **Interfaz:** `Work Order Costs`; posible contexto en detalle/cierre de orden.
- **Actor y objetivo:** planner/finanzas; separar estimados, reales y evidencias.
- **Estado inicial:** orden con líneas de coste sintéticas de muestra.
- **Contenido:** mano de obra, materiales, servicios, moneda, periodo y fuente; ejemplos rotulados en manifest.
- **Acciones/estados:** añadir/revisar línea propuesta, adjuntar evidencia futura; no cerrar financieros.
- **Respuesta/siguiente:** resumen de costes de la orden, como propuesta.
- **Evidencia:** crosswalk APP-25; WM-G04 ausente; no importes presentados como reglas reales.

### APP-26 · Análisis de costes

- **Interfaz:** `Maintenance Cost Analysis`; futura analítica.
- **Actor y objetivo:** dirección/finanzas; comparar estimado y real tras definir modelo.
- **Estado inicial:** datos sintéticos de demostración y metodología declarada.
- **Contenido:** comparativa, periodo, moneda, alcance, calidad/cobertura; no KPIs definitivos sin semántica aprobada.
- **Acciones/estados:** filtrar, desglosar por orden/activo y exportar solo como capacidad propuesta.
- **Respuesta/siguiente:** detalle de origen de cada valor; no inferencia de OPS-01.
- **Evidencia:** crosswalk APP-26; fuentes, agregación y moneda pendientes.

### APP-27 · Entrada y bandeja correctiva

- **Interfaz:** `Corrective Requests`; futuro intake/bandeja.
- **Actor y objetivo:** solicitante/planner; registrar solicitud y conservar origen/evidencia.
- **Estado inicial:** nueva solicitud sintética no aprobada.
- **Contenido:** activo, síntoma, descripción, prioridad solicitada, origen, adjuntos y fecha; sin generar WO.
- **Acciones/estados:** guardar borrador/enviar a triaje como flujo propuesto, cancelar y corregir campos.
- **Respuesta/siguiente:** bandeja de triaje, no work order autorizado.
- **Evidencia:** crosswalk APP-27; reglas de intake/aceptación y deduplicación pendientes.

### APP-28 · Triaje y priorización correctiva

- **Interfaz:** `Corrective Triage`; futura zona de decisión.
- **Actor y objetivo:** planner/supervisor; revisar completitud, clasificación y prioridad humana.
- **Estado inicial:** solicitud sintética recién recibida.
- **Contenido:** síntoma/evidencia, criticidad del activo solo si existe, prioridad solicitada y evaluación humana propuesta.
- **Acciones/estados:** completar, devolver, priorizar con motivo o diferir; nunca asignar prioridad automática como hecho.
- **Respuesta/siguiente:** diagnóstico/alcance futuro o devolución al solicitante.
- **Evidencia:** crosswalk APP-28; taxonomía/autoridad pendientes.

### APP-29 · Evaluación, diagnóstico y alcance

- **Interfaz:** `Corrective Assessment`; futura experiencia propuesta.
- **Actor y objetivo:** especialista; ordenar síntomas, evidencia, diagnóstico provisional y alcance.
- **Estado inicial:** solicitud triada en caso sintético.
- **Contenido:** descripción, evidencia, hipótesis separada de diagnóstico confirmado, riesgo/impacto según perfiles futuros, alcance y restricciones.
- **Acciones/estados:** añadir evidencia, cambiar hipótesis, pedir especialista, devolver a triaje; no declara reparada la avería.
- **Respuesta/siguiente:** candidato a decisión de convertir/autorizar work order.
- **Evidencia:** crosswalk APP-29; requisitos de datos/proceso pendientes.

### APP-30 · Conversión y autorización de orden correctiva

- **Interfaz:** `Create Corrective Work Order`; futura acción gobernada.
- **Actor y objetivo:** autoridad propuesta; confirmar alcance, origen, prioridad, activo y relación con hallazgo/solicitud antes de crear una WO.
- **Estado inicial:** evaluación sintética completa, todavía sin orden creada.
- **Contenido:** resumen de solicitud/finding, activo, alcance, prioridad, job plan recomendado si existe y datos requeridos.
- **Acciones/estados:** revisar, volver a editar, cancelar; acción de crear solo en historia futura validada.
- **Respuesta/siguiente:** en propuesta futura, una WO recibiría referencia de origen y llevaría a WO-02; no mostrar número real ni éxito actual.
- **Evidencia:** crosswalk APP-30; E2E-04 es narrativo, no workflow aprobado.

### APP-31 · Revisión correctiva y seguimiento

- **Interfaz:** `Corrective Follow-up`; función contextual compartida, no página duplicada por defecto.
- **Actor y objetivo:** supervisor/fiabilidad; revisar reparación, causa y seguimiento según el proceso que finalmente se apruebe.
- **Estado inicial:** orden correctiva sintética ya cerrada técnicamente en escenario futuro.
- **Contenido:** resumen de acción, evidencia de reparación, causa provisional/confirmada separadas, hallazgo origen y próxima revisión.
- **Acciones/estados:** completar seguimiento, relacionar orden sucesora, solicitar revisión de eficacia en REL-01/PMP-02; no fusionar con WO-04.
- **Respuesta/siguiente:** cierra seguimiento o abre revisión de eficacia propuesta; no declara eficacia por ausencia de recurrencia.
- **Evidencia:** crosswalk APP-31; causalidad, estados, autoridad y relación de órdenes pendientes.

## Puertas transversales antes de renderizar cada lote

1. Verificar que la fixture elegida cubre cada valor visible y que no se mezclan los carriles P-101 vacío, RCM C01, plan C02/C03 y WO E2E-01.
2. Separar visualmente identidad del activo, FLH, taxonomía/Equipment Type y composición física ADR.
3. Mantener relaciones/datos ausentes como ausentes; no inventar datos para ocupar espacio.
4. No mostrar APP-ID, número de contrato, ruta del repositorio ni marcas de revisión dentro de la interfaz. Esos datos permanecen en manifest/captions.
5. Mantener rótulos visibles del producto e interfaz como una aplicación completa. La condición de propuesta futura se declara en nombre de archivo, catálogo, revisión de lote y dossier, no con una marca interna en cada control.
