# CMMS 2.0 — Catálogo de renderizaciones premium, fase 1

**Versión:** 1.1 · **Estado:** inventario reconciliado y decisiones de presentación acordadas · **Fecha:** 10 de diciembre de 2026  
**Objetivo de entrega:** 31 imágenes principales, una por cada ID APP-01–APP-31 del baseline que el usuario ha solicitado desarrollar. Cada imagen final tendrá fuente editable (SVG) y exportación PNG; las modales y estados adicionales que exija el flujo se entregarán como estados suplementarios y no alterarán el recuento de las 31 imágenes principales.

## Decisión de inventario

La petición fija **31 renderizaciones premium** como entregables del proyecto. La documentación funcional del repositorio aclara que APP-01–APP-31 son 31 superficies candidatas, no necesariamente 31 páginas de navegación del producto. Se conservarán los 31 IDs y se producirá una imagen principal por ID; la matriz registra, además, si cada imagen representa un destino principal, una pantalla secundaria, una zona interna, una acción contextual o una propuesta futura.

Esto permite cumplir el recuento solicitado sin presentar las 31 superficies como 31 destinos operativos ya aprobados. Para las superficies sin contrato, la renderización deberá ser completa y de calidad premium, pero se identificará en su ficha como propuesta de producto o estado pendiente. No mostrará datos operativos ficticios como reales ni simulará una integración, reserva, aprobación o escritura exitosa.

## Decisiones de presentación acordadas

- Mantener 31 imágenes principales, una por cada ID del inventario. Los estados de modales, confirmación y decisión humana son recursos suplementarios vinculados a su pantalla padre.
- Los códigos APP y las demás referencias internas se conservan solo en catálogo, manifiestos, nombres de archivo y trazabilidad. **No aparecen en títulos, breadcrumbs, badges, leyendas ni texto de la interfaz renderizada.**
- Las superficies que exceden el alcance actual o carecen de contrato se componen como propuestas futuras de producto. El dossier y los manifiestos explican su condición; la imagen muestra una experiencia completa y coherente, sin afirmar ejecución, conexión, permisos, aprobación ni escritura real.
- El acabado debe seguir la referencia PlantWise CMMS proporcionada por el usuario: aplicación empresarial completa, densa pero legible, con alineación precisa y controles adecuados a la tarea. No se aceptan wireframes ni tableros genéricos de tarjetas como imagen final.

## Matriz de las 31 renderizaciones

| ID | Entregable visual principal | Dominio | Correspondencia canónica propuesta | Tipo de experiencia | Objetivo de la persona | Madurez y límite que debe respetar el diseño |
|---|---|---|---|---|---|---|
| APP-01 | Inicio y selección de caso | Inicio | OPS-01 | Principal | Abrir, continuar o reiniciar un caso y establecer el contexto de sesión. | C00; caso sintético. Estado/progreso de sesión, no persistencia asumida. |
| APP-02 | Explorador de activos | Activos | AS-01 | Principal | Buscar, filtrar, explorar jerarquía funcional y abrir un activo. | Baseline funcional aceptado; fixture actual con P-101 candidato. No inventar más activos ni jerarquías como hechos. |
| APP-03 | Ficha y contexto del activo | Activos | AS-02 | Secundaria | Entender identidad, datos disponibles, procedencia, relaciones y siguientes rutas. | Contrato Asset Detail. Campos ausentes y relaciones no suministradas permanecen explícitos. |
| APP-04 | Ingeniería RCM | Fiabilidad | REL-01 | Principal con workspaces internos | Analizar funciones, fallos, efectos, riesgo y decisiones RCM con trazabilidad. | C01 parcial; FL-01–FL-28 no se fuerza en un único formulario. Una imagen principal más estados de detalle suplementarios si son necesarios para explicar la interacción. |
| APP-05 | Biblioteca y adopción de estándares | Estándares | MSL-01 | Principal | Localizar una fuente versionada y decidir si se propone usarla. | C02 sin estándar autorizado en la fixture; mostrar ausencia/bloqueo donde corresponda, nunca adopción exitosa inventada. |
| APP-06 | Constructor del Plan del Proyecto | Planificación de mantenimiento | PMP-02 | Interna, estado de edición | Revisar actividades elegibles, aplicabilidad, fuentes y excepciones. | C03: estado vacío actual. Representar cero actividades elegibles; no activar envío a revisión sin borrador. |
| APP-07 | Revisión y publicación del Plan | Planificación de mantenimiento | PMP-02 | Interna, estado de revisión/publicación | Revisar completitud, observaciones y versión publicable. | C03/C04: no existe borrador coherente en el caso actual. Vista de gate no evaluable; no publicar con éxito. |
| APP-08 | Previsión y trabajo debido | Disparos y previsión | PMP-T01 | Interna, lectura/contexto | Distinguir previsión, vencimiento, liberación y orden. | C04; usar carril sintético separado E2E-01/E2E-03 si se muestra una ocurrencia. No insinuar runtime ni generación al abrir la vista. |
| APP-09 | Preparación y programación | Planificación y programación | SCH-01 | Principal | Revisar preparación, restricciones y propuesta de ventana/asignación. | C05/E2E-01 sintético; calendarios y capacidad locales no validados. |
| APP-10 | Ejecución y feedback | Órdenes de trabajo | WO-03 | Secundaria | Ejecutar una orden y registrar actuals, resultados, lecturas y hallazgos. | C06/E2E-01 sintético; no hay ejecución productiva ni conexión runtime. Checklist puede ser zona interna. |
| APP-11 | Cierre técnico | Órdenes de trabajo | WO-04 | Secundaria | Revisar completitud del feedback y registrar cierre técnico gobernado. | C07/E2E-01 sintético; distinguir fin de ejecución de cierre técnico y no inventar eficacia autónoma. |
| APP-12 | Editor del estándar corporativo | Estándares | MSL-02 | Estado de edición futuro/interno | Crear o corregir un borrador y registrar sus cambios. | Propuesta; autoridad editorial, versionado y campos pendientes. No editar revisión publicada. |
| APP-13 | Versiones e historial del estándar | Estándares | MSL-02, enlace desde MSL-01 | Pestaña o vista interna | Consultar versiones, diferencias e impacto de adopción. | Reglas de vigencia, comparación e impacto pendientes; no inventar cambios ni adopciones. |
| APP-14 | Revisión y publicación del estándar | Estándares | MSL-02 | Gate interno futuro | Revisar, devolver, aprobar/publicar o retirar/sustituir una revisión. | Roles y ciclo de aprobación no acordados. No mostrar aprobador, publicación ni estado final como reales. |
| APP-15 | Matriz de roles y permisos | Gobierno de acceso | Sin destino en Screen Map V1 | Futura, sin destino aprobado | Consultar o configurar acciones por rol y ámbito. | Fuera de v0.20; modelo de identidad, scope, pertenencia, seguridad y autoridad sin definir. No inventar roles productivos. |
| APP-16 | Asignación de usuarios y grupos | Gobierno de acceso | Sin destino en Screen Map V1 | Futura, sin destino aprobado | Asignar identidades/grupos a roles y ámbitos. | Fuente de identidad, sincronización, delegación y auditoría pendientes. No mostrar usuarios reales ni cambios exitosos. |
| APP-17 | Registro y estado de integraciones | Integraciones | Sin destino en Screen Map V1 | Discovery futuro | Consultar conexiones lógicas, propósito y actividad. | No hay sistema externo elegido. No simular conectores activos, métricas ni última sincronización. |
| APP-18 | Configuración y mapeo | Integraciones | Posible vista interna de futura consola | Futura/interna pendiente | Definir dirección y correspondencia de datos entre sistemas. | Protocolos, modelo maestro, cardinalidad, validación y rollback pendientes. No mostrar mapeo productivo. |
| APP-19 | Monitor de sincronizaciones | Integraciones | Posible vista interna de futura consola | Futura/interna pendiente | Revisar ejecuciones, errores y recuperación controlada. | Idempotencia, reintentos, retención y replay no definidos. No inventar ejecuciones ni errores reales. |
| APP-20 | Catálogo de materiales | Inventario | INV-01 | Principal futura | Buscar materiales, unidades y atributos mínimos. | Inventario fuera del alcance v0.20; modelo y origen maestro pendientes. No inventar stock o compatibilidades. |
| APP-21 | Existencias por ubicación | Inventario | INV-02 o panel de INV-01 | Secundaria/panel futuro | Consultar saldos total, disponible y reservado por ubicación. | Ownership ERP/CMMS, ubicaciones, snapshot/realtime y reconciliación pendientes. Sin cifras ficticias presentadas como reales. |
| APP-22 | Disponibilidad y reservas | Inventario y órdenes | Acción contextual en WO-02/SCH-01; INV-01/02 | Contextual, no página independiente por defecto | Evaluar disponibilidad y reservar material para una orden. | Regla de disponibilidad, reserva, concurrencia, liberación y efecto pendientes. No representar reserva confirmada. |
| APP-23 | Movimientos de inventario | Inventario | INV-02 / futuro flujo transaccional | Acción o historial futuro | Registrar o revisar recepción, emisión, devolución o ajuste. | Estados, autorización, ledger e integración pendientes. No simular transacción persistida. |
| APP-24 | Parámetros y códigos de coste | Costes | Sin destino en Screen Map V1 | Futura, sin destino aprobado | Consultar unidades, categorías y tarifas. | Fuera de v0.20; modelo financiero, moneda y propietario pendientes. No publicar tarifas corporativas. |
| APP-25 | Captura y revisión de costes | Costes | Contexto futuro posible en WO-02/WO-04 | Contextual/futura | Registrar y revisar costes estimados y reales por orden. | Contrato WM-G04 ausente; separar cierre técnico/financiero. No inventar importes. |
| APP-26 | Análisis de costes | Costes e informes | Reporting futuro | Futura | Comparar estimado y real con trazabilidad. | Moneda, agregación, atribución, fuentes y KPI no definidos. No mapear a OPS-01 ni mostrar indicadores inventados. |
| APP-27 | Entrada y bandeja correctiva | Correctivo | WO-01 o futuro Work Request Intake | Futura / destino sin aprobar | Registrar solicitud o hallazgo y conservar su origen. | Intake correctivo no existe en Screen Map V1; E2E-04 empieza en finding preventivo. Origen, deduplicación, aceptación y acceso pendientes. |
| APP-28 | Triaje y priorización correctiva | Correctivo | Posible estado/acción bajo WO-01/WO-02 | Estado interno futuro | Revisar completitud, clasificar y decidir prioridad humana. | Taxonomía, urgencia y autoridad pendientes; no calcular prioridad automática por inferencia. |
| APP-29 | Evaluación, diagnóstico y alcance | Correctivo | Sin destino aprobado; posible experiencia futura WO-02 | Futura | Documentar síntomas, evidencia, diagnóstico y alcance. | Campos, especialistas e itinerario de trabajo pendientes. No presentar formulario como flujo aprobado. |
| APP-30 | Conversión y autorización de orden correctiva | Correctivo | WO-02/WO-01 tras decisión explícita | Futura, acción gobernada | Vincular solicitud/finding con una orden y revisar autorización. | E2E-04 es narrativo, no workflow. Datos obligatorios, autoridad, estados e idempotencia pendientes. |
| APP-31 | Revisión correctiva y seguimiento | Correctivo y fiabilidad | WO-04 para cierre común; REL-01/PMP-02 para eficacia si aplica | Secundaria/contextual, sin página duplicada | Revisar reparación, causa y seguimiento. | Separar cierre técnico, seguimiento y eficacia. Criterios, causalidad, autoridad y relación entre órdenes pendientes. |

## Paquetes y control de conteo

- **31 imágenes principales:** una por cada ID APP-01–APP-31, con el estado más representativo de su tarea.
- **Estados adicionales:** modales, confirmaciones, errores, selección humana y resultados intermedios se producen como subestados enlazados a su APP-ID; no sustituyen ni reducen las 31 imágenes principales.
- **Formatos fuente:** PNG 1600 × 900 para revisión visual y SVG editable para correcciones/localización.
- **Paquetes visuales por lote:** agrupar por módulo y coherencia de flujo; evitar llamar “pantalla principal” a una vista interna o futura.
- **Dossier:** se inicia después de completar y revisar el catálogo de 31 imágenes. La narrativa identifica qué es destino, estado interno, acción contextual o propuesta futura.

## Discrepancias y decisiones que quedan registradas

1. El usuario fija 31 imágenes de alta fidelidad como entregables. El inventario v0.7 las describe como superficies candidatas y el Screen Map V1 indica expresamente que no representan 31 destinos de navegación. Se conserva el recuento de **archivos visuales** solicitado; la clasificación funcional de cada ID sigue la fuente del repositorio.
2. APP-12–APP-31 contienen brechas de alcance, fuente, permisos y contratos. Sus imágenes deberán representar fielmente una propuesta futura o un estado vacío/gobernado; no se etiquetarán como capacidad implementable o comportamiento aprobado.
3. El Screen Map V1 declara “CMMS 2.0” identidad canónica y PlanWise no aprobado. La imagen PlantWise entregada por el usuario fija el nivel visual esperado. El wordmark y la identidad visible deben resolverse conforme a la decisión de branding vigente antes de producir la pantalla maestra; no se deduce aprobación de marca únicamente desde la imagen de referencia.
4. APP-04 puede requerir más de un estado para explicar el flujo RCM, pero mantiene un único archivo principal APP-04 dentro de las 31 imágenes. Los estados de modales/iteraciones se documentan aparte.

## Fuentes de autoridad

- [Inventario reconciliado v0.7](SCREEN_INVENTORY_v0.7.md), fuente del listado APP-01–APP-31 y madurez.
- [Screen Map V1](../../07-it-handoff/05-ui/screen-map.md), fuente de nombres canónicos, tipo de destino, tarea y dependencias.
- [Cruce APP-12–APP-31](APP12-31_CANONICAL_SCREEN_CROSSWALK_v0.1.md), fuente del mapeo de extensiones y estados futuros.
- [Estándar de dossier premium](PREMIUM_SCREEN_DOSSIER_STANDARD_V1.md), criterio editorial de pantallas/dossier.
- [Guía de renderización premium v1.1](renderings/PREMIUM_SCREEN_RENDERING_GUIDE_v1.1.md), dirección visual y no regresión.

## Estado de fase 1

**Completada como inventario de 31 imágenes.** El mapeo conserva la provisionalidad funcional ya registrada en las fuentes. Las fichas funcionales y visuales se desarrollan en [SCREEN_FUNCTIONAL_SCRIPTS_v1.0.md](SCREEN_FUNCTIONAL_SCRIPTS_v1.0.md); los códigos internos se mantienen fuera de las imágenes.
