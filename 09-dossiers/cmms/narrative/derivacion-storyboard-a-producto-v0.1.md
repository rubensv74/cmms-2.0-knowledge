# Hoja de derivación del storyboard CMMS — v0.1

> Documento interno de trabajo. Complementa el storyboard maestro; no es especificación aprobada ni arquitectura técnica.

## Contrato de derivación

Una escena no se convierte directamente en pantalla ni en requisito cerrado. Para cada una se debe identificar fuente/madurez, actor/objetivo, contexto/datos, acción/respuesta, decisión humana, navegación, estados alternativos, regla/invariante, requisito, evidencia de aceptación y preguntas abiertas de datos, roles, integraciones y arquitectura.

## Fichas iniciales por escena

| ID | Entrada | Acción/decisión | Respuesta esperada | Regla/invariante | Estados alternativos |
|---|---|---|---|---|---|
| S01 | Proyecto, activo y jerarquía permitida | Abrir ficha y elegir contexto | Mostrar identidad, relaciones y documentos aplicables | Contexto activo inequívoco | Sin activo, sin permisos, relación incompleta, carga |
| S02 | Activo, función, contexto | Revisar función y pérdida funcional | Mostrar relación función/fallo | No equiparar fallo funcional con daño físico | Sin función, duplicado, fuente pendiente |
| S03 | Funciones, fallos, modos y evidencia | Registrar análisis y decisión RCM | Mostrar razonamiento, decisión y procedencia | AMEF integrado en análisis RCM; decisión humana | Evidencia insuficiente, decisión no tomada |
| S04 | Fuente, versión y aplicabilidad | Comparar y aceptar, adaptar o devolver | Registrar resultado y asuntos no resueltos | No adoptar fuente no validada en silencio | Fuente incompleta, inaplicable, discrepante |
| S05 | Procedencias y cambios locales | Preparar propuesta y revisión | Mostrar diferencias, origen y estado versionado | Cambio local no muta master; publicación tras gate | Conflicto, revisión, rechazo, versión obsoleta |
| S06 | Plan vigente y regla temporal | Consultar previsión o registrar vencimiento | Distinguir forecast, due y WO | Idempotencia; no duplicar al reintentar | Sin plan, vencimiento atendido, error/reintento |
| S07 | WO, actividad, Job Plan, procedimiento/documentos | Revisar paquete y restricciones | Mostrar preparación y faltantes | Job Plan no es WO; paso de checklist no es actividad | Documento ausente, restricción, permiso externo |
| S08 | Orden, operaciones, resultados y datos reales | Registrar ejecución y proponer cierre | Validar completitud según contrato | Estado técnico según reglas confirmadas | Parcial, datos requeridos ausentes, cierre rechazado |
| S09 | Hallazgo y WO de origen | Relacionar trabajo correctivo | Mantener vínculo y distinguir preventivo/correctivo | Hallazgo no se pierde dentro del cierre preventivo | Informativo, reparación no aceptada, duplicado |
| S10 | Datos reales, evidencia, línea base y criterio | Revisar eficacia y elevar propuesta | Decisión trazable; plan no cambia automáticamente | Criterio, autoridad y revisión gobernada | Evidencia insuficiente, criterio no acordado, abierto |

## Mapeo al paquete de definición de producto

| Entregable | Escenas | Contenido | Gate |
|---|---|---|---|
| Mapa de pantallas | S01–S10 | ID, título, actor, propósito, entradas, acciones, salidas y destino | Revisión de cobertura |
| Requisitos y reglas | S01–S10 | Comportamiento, invariantes, excepciones, fuente y estado | Contrato confirmado o pregunta explícita |
| Modelo conceptual | S01–S10 | Activos, función, análisis, fuentes, planes/versiones, ocurrencias, órdenes, resultados | Reconciliar con modelo vigente |
| Roles/gobierno | S03–S05, S07–S10 | Quién prepara, revisa, publica, ejecuta, cierra y evalúa | Confirmar responsabilidades locales |
| Integraciones/arquitectura | S01, S04, S07–S10 | Sistemas fuente, documentos, permisos, fronteras y contratos | No inferir stack |
| No funcionales | Transversal | Auditoría, seguridad, disponibilidad, idioma, accesibilidad, exportación y rendimiento aplicable | Priorizar y medir necesidades |
| Pruebas/evidencia | S01–S10 | Escenarios, precondiciones, datos, resultados, errores y evidencia | Criterios verificables y ambiente identificado |

## Componentes reutilizables: hipótesis a inspeccionar

| Componente/patrón | Escenas | Madurez en origen | Aplicabilidad en CMMS / siguiente paso |
|---|---|---|---|
| IAP PageHeader / GlobalContextBar | S01–S10 | Fuente candidata con evidencia de laboratorio en origen | Evaluar capa global, contrato del host y piloto CMMS |
| IAP EntityInspector | S01–S04/S07 | Candidato de fuente | Confirmar datos, eventos, accesibilidad y estados |
| IAP DataGridPro / FilterChips | S04–S06 | Candidatos de fuente | No equivalen al grid CMMS; validar dataset y estado controlado por host |
| IAP DiffViewer / SideBySideComparison | S04–S05/S10 | Candidatos de fuente | Validar diferencias, datos sensibles y decisión registrada |
| IAP ActivityTimeline | S05/S07–S10 | Candidato de fuente | No acredita auditoría productiva; definir fuente, permisos y retención |
| IAP NeedsAttentionInbox | S06–S07 | Candidato; sus datos de lab son ilustrativos | Definir reglas de prioridad antes de adoptar |
| IAP SmartDrawer | S07–S09 | Candidato de fuente | Host controla Visible, IsOpen, acciones y foco |
| IAP BulkActionBar | S05–S06 | Candidato de fuente | Definir operación, elegibilidad, reversibilidad e idempotencia |
| Workspace de ingeniería | S02–S03 | Composición conceptual, no control aislado | Diseñar composición e interacción por escenas |

IAP y AssetPlan son productos/repositorios distintos. La aprobación en AssetPlan no valida adopción CMMS. Los componentes IAP candidatos y sus gates de laboratorio no prueban uso productivo CMMS ni validación cross-product. En CMMS, varios patrones siguen como adaptación candidata, referencia o pendiente de validar. La pantalla anfitriona mantiene mapeo de datos, permisos, acciones, estado e integridad. Si no hay encaje, se propone una pieza reutilizable nueva solo con caso repetible, responsabilidades host/componente, contrato de datos/eventos y criterio de validación.

## Validaciones antes de dibujar

- Reconciliar P-204 en un paquete sintético único y revisar sus datos.
- Cotejar las diez escenas con todos los requisitos aplicables; la lista de escenas no prueba cobertura por sí sola.
- Resolver si S02 y S03 son pantallas separadas o una composición de workspace.
- Clasificar cada vista como actual, prototipo, planificada o concepto futuro antes de usar imágenes.
- Mantener permisos pendientes hasta confirmar responsabilidades.
- Revisar la rama de fuente y el límite de versionado/publicación.
- Confirmar el orden contractual previsión, due y orden.
- No declarar componente adoptado ni pantalla validada antes del gate real.

## Semáforo de la candidata

| Dimensión | Estado | Pendiente |
|---|---|---|
| Legibilidad para dirección | Propuesta textual | Revisión con lector no técnico |
| Fidelidad funcional | Fuentes localizadas | Cotejo escena-requisito, incluida especificación v0.20 |
| Cobertura | Diez escenas iniciales | Matriz completa y exclusiones justificadas |
| Caso de datos | P-204 ficticio | Revisión funcional; no operativo |
| Componentes | Candidatos en dos ejes | Inspección de fuentes/versiones y piloto de host |
| Pantallas | Guion sin láminas | Diseño visual tras revisar contenido |
| Técnica | Preguntas derivadas, sin stack inferido | Decisiones de arquitectura e integración |
| Aprobación | No aprobada | Revisión de Rubén y posterior contraste de Gerencia |
