# Lote 01 — Contexto del caso y del activo

**Superficies:** APP-01, APP-02, APP-03  
**Capacidad:** C00 — Case & Asset Context  
**Versión:** 0.1 · **Fecha:** 3-dic-2026  
**Estado:** conceptos visuales y contratos de interacción propuestos; no implementados ni validados en Studio.

## 1. Contrato del lote

### Propósito

Permitir que una persona participante de una revisión funcional abra un escenario de demostración, localice el activo candidato, compruebe qué contexto existe y seleccione la ruta de análisis. El caso y el activo seleccionados se conservan únicamente en memoria de la sesión.

### Éxito observable

La persona puede explicar:

1. que trabaja con un caso de demostración y datos sintéticos;
2. qué registro de activo está disponible;
3. qué campos, jerarquía y valores no existen o no están ratificados;
4. cómo entrar en RCM o revisar estándares sin perder el contexto;
5. que esas acciones no crean, aprueban ni persisten registros productivos.

### Límites

- Sin Power Automate, SQL, API, conectores ni escrituras externas.
- No se modelan roles productivos ni permisos de negocio: C00 usa el perfil genérico de participante de revisión funcional.
- La fixture P-101 sigue siendo candidata. Existen fuentes antiguas con datos discrepantes; no mostrar capacidad, presión u otros valores técnicos hasta ratificar una única fuente.
- Solo hay un registro candidato P-101 en la fixture actual; P-102 no se incorpora al explorador.
- No inventar Project ID, jerarquía ADR ni relación física a partir de límites de análisis.
- La imagen del equipo es una ilustración de tipo, no una fotografía verificada del activo.
- Cualquier persistencia futura requiere revisar el contrato de estado y el gate de arquitectura/persistencia.

## 2. Sistema visual común

- Shell CMMS con navegación lateral premium y barra global de contexto.
- La navegación identifica ubicación funcional; no sustituye al contexto del caso.
- Mantener separación entre identidad de página, contexto del caso/activo, gate opcional y workspace.
- Título orientado a la tarea; la imagen hero ayuda a reconocer el escenario o el tipo de activo. La imagen no acredita que el activo real haya sido inspeccionado.
- El idioma del build de desarrollo es español; terminología final en inglés queda en el mapa de etiquetas.
- Geometría, tokens exactos y reutilización de componentes permanecen TO_VALIDATE hasta Studio. Los componentes identificados en el catálogo son candidatos, no aprobados.

## 3. Especificación por pantalla

### APP-01 — Inicio y selección de caso

| Campo | Definición |
|---|---|
| Tarea primaria | Abrir el caso sintético para iniciar el recorrido. |
| Criterio de éxito | La sesión tiene un caso activo y puede continuar a la selección del activo. |
| Arquetipo | Selector de escenario / entrada funcional; provisional. |
| Usuario | Participante de revisión funcional. |
| Entrada | Fixture de demostración P-101 candidata; estado actual de sesión. |
| Datos visibles | Nombre y objetivo del escenario; capacidades incluidas; datos sintéticos; estado de esta sesión. |
| Acción primaria | Abrir caso. |
| Acciones secundarias | Continuar solo si existe progreso recuperable en esta sesión; Reiniciar solo si hay progreso que perder. |
| Salida | Caso activo en memoria de sesión; transición a APP-02. |
| Persistencia | Ninguna. |
| Gate/permiso | No hay rol productivo. El estado no debe sugerir aprobación o persistencia. |

**Estados**

| Estado | Presentación y acciones |
|---|---|
| Inicial / sin progreso | Abrir caso activo; Continuar deshabilitado con explicación “Sin progreso en esta sesión”; no mostrar confirmación de reinicio si no hay progreso. |
| Caso activo con progreso | Continuar activo; Reiniciar disponible como utilidad subordinada. |
| Fixture no disponible/inválida | Estado explicativo controlado; no presentar loader de red ni error de backend simulado. |
| Acción completada | Confirmar contexto activo y llevar a APP-02. |

**Interacción de reinicio — OVR-01**

Si existe progreso, Reiniciar abre confirmación. El texto explica que se restablece el escenario y se pierde el progreso temporal de esta sesión. Cancelar cierra sin cambios; Reiniciar caso limpia el estado local y devuelve APP-01 al estado inicial. Es una propuesta del dossier de interacciones, no una regla ya aprobada en runtime.

**Criterios visuales**

- Resumen legible del propósito/alcance del caso, sin KPIs de negocio inventados.
- Etiqueta persistente “DEMO · datos sintéticos · sesión local”.
- Acción principal destacada; continuar/reiniciar reflejan disponibilidad real.
- Imagen hero contextual tratada como material ilustrativo.

**Referencia visual:** [APP-01](../assets/APP-01_Case_Home_v0.2.png)

### APP-02 — Explorador de activos

| Campo | Definición |
|---|---|
| Tarea primaria | Encontrar y seleccionar un activo contenido en el caso. |
| Criterio de éxito | La persona identifica el resultado candidato y abre su ficha. |
| Arquetipo | Data Explorer acotado, dentro del flujo master-detail. |
| Usuario | Participante de revisión funcional. |
| Entrada | Caso activo en la sesión; colección sintética delimitada por fixture. |
| Datos visibles | Tag/nombre, descripción y tipo cuando estén presentes. |
| Acciones | Buscar; aplicar filtros disponibles; limpiar; seleccionar un resultado; abrir ficha. |
| Salida | selectedAsset en memoria y transición a APP-03. |
| Persistencia | Ninguna. |
| Gate/permiso | Selección local, sin autorización productiva. |

**Estados**

- **Resultado:** un solo activo candidato P-101 en la fuente disponible. No agregar P-102 ni registros ilustrativos como si fueran seleccionables.
- **Sin resultados:** indicar que ningún activo coincide; permitir limpiar búsqueda/filtros.
- **Sin fixture:** explicar que el caso no entrega activos; no simular un fallo remoto.
- **Seleccionado:** mostrar una señal además del color (texto/icono/borde), y conservarla al volver desde APP-03.

**Regla de interacción:** búsqueda y filtros operan sobre la fixture local. No usar selección múltiple en este flujo. Abrir ficha solo se habilita con resultado seleccionado.

**Referencia visual:** [APP-02](../assets/APP-02_Asset_Explorer_v0.2.png)

### APP-03 — Ficha y contexto del activo

| Campo | Definición |
|---|---|
| Tarea primaria | Revisar identidad, contexto y procedencia antes de escoger la ruta funcional. |
| Criterio de éxito | La persona distingue los datos disponibles de los ausentes/no ratificados y conserva el mismo caso/activo al navegar. |
| Arquetipo | MASTER_DETAIL; provisional. |
| Patrón secundario | Contexto técnico y provenance, sin dashboard. |
| Usuario | Participante de revisión funcional. |
| Entrada | Caso y activo seleccionados en memoria desde APP-01/APP-02. |
| Datos visibles | Identidad, tipo de equipo, ruta/contexto disponible, límite de análisis, procedencia sintética e ilustración de tipo. |
| Rutas | Iniciar análisis RCM → C01/APP-04; Revisar estándares → C02/APP-05. |
| Salida | Mantener caseId/assetId candidato en memoria para la superficie destino. |
| Persistencia | Ninguna. |
| Gate/permiso | Las dos rutas son navegación; no aprueban ni adoptan un estándar. |

**Reglas de presentación**

- Mostrar únicamente atributos que existan en la fixture autorizada para el escenario; hasta ratificación, evitar los valores técnicos en conflicto.
- La ausencia de ubicación/proyecto/jerarquía se expresa como “No definido en esta fixture”; no se rellena con una inferencia.
- Separar la frontera de análisis de una jerarquía física de equipos.
- Mostrar procedencia “Fixture de demostración sintética”.
- Rotular la imagen como ilustración de tipo; no como fotografía ni prueba de estado.
- No añadir criticidad, readiness, estado de mantenimiento u otros campos sin fuente.

**Referencia visual:** [APP-03](../assets/APP-03_Asset_Context_v0.2.png)

## 4. Transiciones y estado compartido

| Origen | Disparador | Comprobación | Destino | Estado conservado |
|---|---|---|---|---|
| APP-01 | Abrir caso | Fixture cargada en la sesión | APP-02 | caseId, versión de fixture y progreso local |
| APP-01 | Continuar | Existe progreso de esta sesión | Última superficie permitida | Caso y progreso local |
| APP-01 | Reiniciar | Confirmación OVR-01 | APP-01 inicial | Se limpia progreso de la sesión |
| APP-02 | Abrir ficha | Existe selección única | APP-03 | caseId, assetId |
| APP-03 | Iniciar RCM | Caso y activo siguen seleccionados | APP-04/C01 | Contexto en memoria |
| APP-03 | Revisar estándares | Caso y activo siguen seleccionados | APP-05/C02 | Contexto en memoria |
| APP-03 | Volver | Navegación atrás | APP-02 | Selección y búsqueda local |

Error de estado (por ejemplo, se llega a APP-03 sin selección) devuelve a APP-02 con explicación y no crea una ficha ficticia. La disponibilidad de destino no implica que C01/C02 puedan completar el recorrido: C01 es parcial y C02 aparece bloqueado por ausencia de estándar autorizado.

## 5. Accesibilidad y responsive

- Orden de lectura: caso → búsqueda/lista → activo seleccionado → contexto/procedencia → rutas siguientes.
- Foco visible y orden de teclado lógico; controles táctiles con etiquetas completas.
- Selección y estados disabled se expresan con texto/icono además del color.
- No depender de hover, no cortar breadcrumbs ni textos de secuencia.
- Desktop: finder + detalle cuando el arquetipo lo permita; compacto: finder sobre detalle; móvil: una columna, acciones accesibles sin scroll horizontal.
- Breakpoints y geometría no son contrato hasta el gate de Studio.

## 6. Verificación requerida antes de cerrar lote

| Verificación | Resultado esperado |
|---|---|
| Concordancia de fuentes | P-101 marcado como candidato; ningún dato técnico conflictivo se presenta como verdad. |
| Contrato de acciones | APP-01 abre un caso local; APP-02 selecciona uno; APP-03 preserva contexto hacia C01/C02. |
| Estados | Inicial, progreso, sin resultados, fixture ausente y selección inválida tienen respuesta explícita. |
| Coherencia del shell | Navegación, identidad, contexto y workspace no se solapan; no se confunde imagen ilustrativa con evidencia. |
| Permisos | Sin roles productivos simulados; cada acción se etiqueta como navegación o cambio local. |
| Runtime | Pendiente: importación, render, interacción y App Checker en Power Apps Studio. |

## 7. Decisiones abiertas

1. Ratificar cuál fixture P-101 es la fuente de demostración y resolver conflicto con el objeto del prototipo antiguo.
2. Cerrar discrepancia editorial del contrato C00: nombre de archivo v0.3 frente a versión interna 0.2.
3. Confirmar shell/brand tokens y componentes CMMS reutilizables tras revisión de procedencia y Studio.
4. Definir permisos por rol/ámbito antes de convertir cualquier operación en productiva.
5. Validar que la agrupación de APP-01–APP-03 corresponde a tareas reales; el mapa no es todavía una navegación final.
