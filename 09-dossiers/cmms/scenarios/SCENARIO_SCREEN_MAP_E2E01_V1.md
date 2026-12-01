# Mapa escenario-pantalla — CMMS-E2E-01

**Versión:** 1.0 · 1 de diciembre de 2026  
**Estado:** propuesta de secuencia visual; pendiente de revisión funcional.  
**Caso:** CMMS-DEMO-P101-001, datos sintéticos únicamente.  
**Propósito:** decidir cómo reutilizar las 13 láminas conceptuales para explicar el recorrido E2E-01 sin confundirlas con capturas reales ni crear pantallas que no hagan falta.

## Conclusión del contraste

El catálogo contiene las vistas necesarias para contar el recorrido preventivo principal desde la búsqueda del activo hasta el cierre técnico. No hace falta una pantalla independiente de selección de caso: el usuario entra en **Activos**, localiza P-101 y desde su ficha pasa a Ingeniería de fiabilidad.

La secuencia usa diez pasos visibles, con retorno deliberado a Ingeniería de fiabilidad y a la revisión del plan para terminar en una revisión de eficacia abierta. No se añaden nuevas pantallas de producto. Las pantallas de norma, estructura/historial del activo, listado de planes e inventario quedan fuera del recorrido principal por pertenecer a contexto opcional, otro escenario o una capacidad futura.

**Artefacto visual:** [Secuencia visual E2E-01 · P-101](SECUENCIA_VISUAL_E2E01_P101_V1.html)  
**Fuente:** [Catálogo conceptual de 13 láminas](../screens/cmms-screen-set-v0.1.html)  
**Datos:** [Paquete sintético P-101](cases/P101_SYNTHETIC_CASE_PACK_V1.json)  
**Registro:** [Escenarios E2E CMMS](SCENARIO_REGISTER_V1.md)

## Secuencia de pantallas

| Paso | Pantalla de origen | Acción del usuario | Resultado que muestra la secuencia | Estado y límite |
|---|---|---|---|---|
| 1 | Lámina 01 · OPS-01 | Entrar en Activos desde el resumen del proyecto | Contexto de la Unidad de demostración A | La portada orienta; no selecciona el caso ni genera trabajo |
| 2 | Lámina 02 · AS-01 → AS-02 | Buscar P-101 y revisar servicio, jerarquía y límites | Activo P-101 con P-102 como reserva | Datos sintéticos; el catálogo original usaba códigos de ejemplo distintos |
| 3 | Lámina 04 · REL-01, WS-01…WS-09 | Revisar el modo de fallo y la recomendación RCM | Recomendación para FM-03 | Decisión ilustrativa; sin puntuación ni aprobación corporativa |
| 4 | Lámina 07 · PMP-02 | Revisar tarea, intervalo, recursos y versión del plan | Actividad P-101 dentro de una versión de escenario | La publicación de la historia se simula |
| 5 | Lámina 07 · PMP-T01 | Consultar la previsión y distinguir ReleaseAt de DueAt | Ocurrencia temporal y un único siguiente trabajo | Consultar no crea por sí solo una orden |
| 6 | Láminas 08–09 · WO-01 → WO-02 | Localizar la orden y verificar su origen y paquete | WO-2041 en PLANNING | Código visible vinculado al identificador sintético; solo una ocurrencia |
| 7 | Lámina 10 · SCH-01 / SCH-T01 | Revisar preparación y asignar ventana | Asignación 19-oct, 09:00–10:30 | DueAt permanece intacto; preparación operativa no está validada en un entorno real |
| 8 | Lámina 11 · WO-03 / WO-T01 | Registrar ejecución, lecturas y horas reales | Dos observaciones y cierre de ejecución | No hay umbral; no se crea seguimiento correctivo automáticamente |
| 9 | Lámina 12 · WO-04 | Revisar y aceptar el cierre técnico del ejemplo | TECHNICALLY_CLOSED; ocurrencia FULFILLED | Simulado; separado del cierre financiero |
| 10 | Vuelta a láminas 04 y 07 · REL-01 / PMP-02 | Revisar la evidencia y decidir si procede un nuevo análisis | Revisión de eficacia OPEN y plan sin cambios | No existe criterio local ni evidencia suficiente para declarar eficacia |

## Inventario de las 13 láminas

| Lámina | Contenido | Disposición en E2E-01 | Razón |
|---|---|---|---|
| 01 | OPS-01 Resumen operativo | Usar como entrada | Permite explicar la orientación y el paso a Activos |
| 02 | AS-01 Registro / AS-02 Ficha del activo | Usar | Identificación y contexto de P-101 |
| 03 | AS-03 Estructura / AS-04 Historial | Omitir del hilo principal; opcional como apoyo | No es necesaria para demostrar este ciclo; puede usarse si se añade relación jerárquica o historial con fuentes |
| 04 | REL-01 Ingeniería de fiabilidad | Usar y volver a usar | Primero para generar la recomendación; al final para revisar evidencia |
| 05 | MSL-01…MSL-03 Biblioteca de estándares | Reservar para E2E-02 | La ruta del caso E2E-01 parte de RCM; no se escoge una fuente de estándar |
| 06 | PMP-01 Planes aprobados | Omitir del hilo principal | PMP-02 abre directamente la revisión de la propuesta; un listado general añade un paso sin decisión nueva |
| 07 | PMP-02 Revisión / PMP-T01 Previsión | Usar y volver a usar | Revisión del plan, consulta temporal y revisión final |
| 08 | WO-01 Centro de órdenes | Usar | Encontrar la única orden materializada del caso |
| 09 | WO-02 Detalle de orden | Usar | Verificar procedencia, activo y paquete de ejecución |
| 10 | SCH-01 / SCH-T01 Programación y preparación | Usar | Asignar ventana y mostrar preparación como concepto separado del vencimiento |
| 11 | WO-03 / WO-T01 Ejecución | Usar | Registrar resultados, lecturas y datos reales |
| 12 | WO-04 Cierre técnico | Usar | Aceptar la completitud sin implicar cierre financiero |
| 13 | INV-01 / INV-02 Inventario | Excluir | Marcado como concepto futuro y no necesario para la orden de medición |

La repetición de las láminas 04 y 07 es intencional: el final vuelve a la decisión de ingeniería y al plan para cerrar el ciclo de evidencia, sin sugerir que el plan cambia automáticamente.

## Coherencia de los datos

La secuencia visual adapta las pantallas seleccionadas al [paquete sintético](cases/P101_SYNTHETIC_CASE_PACK_V1.json). Los cambios de presentación relevantes son:

- P-101 es el activo; P-102 es la bomba de reserva; “Unidad de demostración A” es el proyecto.
- WO-2041 es el código legible de la orden y DEMO-WO-P101-2041 es el identificador sintético.
- La tarea de ejemplo registra vibración, espectro y temperatura; no usa “alineación” u otra tarea heredada de las pantallas genéricas.
- La cola muestra WO-2041 en PLANNING al materializarse el 8 de octubre. La programación posterior usa la ventana del 19 de octubre.
- Las lecturas de 4,8 mm/s y 58 °C son observaciones sintéticas. No son alarma, umbral ni recomendación automática.
- La revisión de eficacia termina OPEN; no se afirma mejora de fiabilidad, ahorro ni cambio de intervalo aprobado.

## Huecos funcionales que deben permanecer visibles

| Hueco | Tratamiento en esta secuencia | Qué hará falta para cerrarlo |
|---|---|---|
| Autoridad y contrato de publicación del plan | Marcar la publicación como simulada | Confirmar autoridad, criterios y evidencia de aprobación |
| Interpretación de lecturas | Mostrar valores sin alerta ni color de normalidad | Aprobar umbral, unidades, restablecimiento, histéresis y regla local |
| Revisión de eficacia | Reutilizar REL-01/WS-09 y PMP-02 con estado OPEN; no añadir vista | Definir baseline, criterio, autoridad y estado mínimo antes de diseñar una vista específica |
| Captura auténtica de la demo/prototipo | Mantenerla separada del catálogo conceptual | Extraerla y registrarla con el plan de capturas; la secuencia visual no la sustituye |

## Criterios de aceptación del artefacto

- El orden de pantallas y las acciones coinciden con CMMS-E2E-01 y con los contratos funcionales citados en su registro.
- Los datos de activo, orden, fechas, intervalos y lecturas corresponden al paquete sintético.
- Cada pantalla lleva marca de concepto y la secuencia completa advierte que no es evidencia de ejecución.
- Los pasos de previsión, materialización, programación, ejecución y cierre conservan su separación semántica.
- La revisión de eficacia permanece abierta y no muta el plan.
