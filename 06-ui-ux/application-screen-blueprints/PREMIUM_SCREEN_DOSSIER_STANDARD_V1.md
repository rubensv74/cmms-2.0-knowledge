# CMMS 2.0 — Estándar de dossier premium por pantalla

**Versión:** 1.4  
**Estado:** estándar editorial activo para el dossier. No equivale a aprobación funcional ni a validación en Power Apps Studio.  
**Ámbito:** experiencias canónicas propuestas por Screen Map V1 y vistas internas necesarias para explicar sus interacciones.  
**Idioma:** interfaz conceptual en inglés; explicación del dossier en español.

## 1. Objetivo

Cada experiencia tendrá un dossier legible por sí mismo que explique qué ve la persona, qué problema resuelve la pantalla, qué significa cada zona, qué puede hacer y qué ocurre después. Debe guiar una primera Canvas App y conservar una definición visual y funcional que pueda trasladarse a otras tecnologías.

La calidad premium procede de composición, jerarquía, densidad, tipografía, estados, datos, interacción y consistencia. No se consigue añadiendo tarjetas, cifras o gráficos decorativos. Cada elemento explica una tarea, dato, decisión o transición.

## 2. Estructura base: cinco bloques editoriales por experiencia

| Página | Nombre | Contenido que debe resolver |
|---|---|---|
| 1 | Plano visual anotado | Pantalla completa sin datos de ejemplo. Muestra shell, navegación, jerarquía, regiones y componentes. Cada llamada numerada aparece sobre la zona descrita y coincide exactamente con su leyenda. |
| 2 | Propósito, problema y capacidades | Explicación narrativa para lectores no técnicos: necesidad concreta, quién la afronta, en qué momento, cómo ayuda la pantalla, capacidades, funciones observables, límites y resultado. Incluye el apartado explícito “Qué problema resuelve esta pantalla”. |
| 3 | Qué muestran las zonas y los datos | Explica cada bloque, campo o indicador: qué información presenta, para qué sirve, cómo se interpreta, de dónde procede cuando se conoce y qué no se debe inferir. No es una repetición visual de la página 1. |
| 4 | Ejemplo y recorrido del usuario | Caso didáctico con P-101 cuando exista información suficiente. Expone condiciones previas, estado inicial, objetivo, pasos, acción, respuesta visible, resultado y salida. Si falta una preparación necesaria, se indica antes del recorrido y no se afirma un éxito que no pueda sostenerse. |
| 5 | Interacciones, acceso y transiciones | Contrato legible de las acciones visibles: condición previa, acceso, respuesta, cambio de estado, cancelación, error/recuperación y destino. Incluye modales, paneles y vistas internas cuando formen parte real de la experiencia. |

Los cinco apartados anteriores definen el contenido obligatorio, no un límite de páginas. La paginación se amplía siempre que sea necesario para mantener un tamaño de letra cómodo, explicar con claridad y evitar tablas comprimidas. La extensión debe corresponder a una tarea, zona o rama real; no se añade contenido para llenar espacio ni se reduce el tipo para forzar el encaje.

### 2.1 Legibilidad y aprovechamiento de página

La legibilidad tiene prioridad sobre el número de páginas. Ninguna explicación se reduce para hacerla caber en una sola página.

- En páginas verticales, el cuerpo de lectura se compone preferentemente entre 10 y 11 pt. No bajará de 9 pt en texto principal; las etiquetas secundarias podrán ser menores solo si mantienen lectura clara a tamaño real.
- En los planos apaisados, etiquetas y datos de interfaz deben poder distinguirse en una visualización normal del PDF; los callouts no cubren controles ni contenido y su correspondencia con la leyenda se comprueba individualmente.
- La altura de cada bloque se ajusta al contenido. El espacio disponible se aprovecha ampliando texto, separación y jerarquía, no con tarjetas desproporcionadas ni con párrafos diminutos.
- Se evita la tabla de tres columnas en páginas verticales cuando obliga a encoger la tipografía. El contenido se transforma en fichas de dos columnas, bloques de ancho completo o varias páginas.
- Una explicación de zonas o un recorrido puede ocupar dos o más páginas si cada página conserva continuidad, numeración, referencia de pantalla y cierre editorial.
- La revisión final se hace sobre páginas renderizadas al tamaño previsto de lectura, además de verificar extracción, numeración, cortes, solapes y continuidad entre páginas.

## 3. Edición para Dirección

El dossier presentado a gerencia se publica en PDF. Su redacción explica el valor y el funcionamiento en lenguaje comprensible para responsables de operación, mantenimiento e ingeniería que no necesitan conocer la arquitectura interna. No debe mostrar etiquetas de producción, estados de catálogo, nombres internos de componentes, huecos de validación ni expresiones como “candidate”, “TO_VALIDATE”, “REFERENCE_ONLY”, “read model”, “fixture” o equivalentes. Las limitaciones relevantes se expresan como alcance de la propuesta o como información que debe confirmarse antes de una demostración.

La página 2 de cada experiencia incluye un párrafo que nombra la dificultad concreta que afronta la persona y explica cómo la pantalla la reduce. Un propósito genérico, una lista de funciones o el título de la página no cumplen este requisito.

La página 3 explica el significado de los elementos de la página 1 con suficiente prosa para un lector sin contexto previo. Debe distinguir datos confirmados, datos sintéticos, información ausente y relaciones que responden a preguntas distintas. No se presentan cifras de demostración como información oficial.

Las fichas técnicas, provenance, lifecycle, gaps de componentes y contratos detallados se conservan en las fuentes internas del repositorio. El PDF gerencial no se sustituye por HTML.

## 4. Fidelidad del plano visual

1. Sin ejemplo no significa sin contenido: se conservan nombres de controles, etiquetas y columnas; se omiten valores de ejemplo, identidad P-101 y resultados sintéticos.
2. Las notas explicativas se distinguen con numeración/callouts y leyenda; nunca parecen textos o datos de la interfaz. Cada número debe localizarse en la zona visual correcta y aparecer una sola vez en la leyenda.
3. El plano se compone con elementos editables y texto revisado. Una imagen generada puede servir como referencia estética, pero no es contrato de espaciado, copy, datos o comportamiento.
4. Cada región responde a una tarea o dato del contrato. KPI, gráfico, alerta y contador requieren significado y fuente.
5. Shell compartido obligatorio según el estándar premium: sidebar, global top bar que fija proyecto/contexto y page header. El encabezado incluye título, breadcrumb cuando aplique, subtítulo funcional y hero visual contextual solo cuando aporte orientación. El hero no sustituye datos ni ocupa espacio operativo crítico.
6. El contexto persistente muestra proyecto/caso/activo/orden según la experiencia. No repite datos por decoración ni infiere contexto de una selección obsoleta.

## 5. Aplicación de la biblioteca IAP/CMMS

La composición parte de la biblioteca de componentes IAP/CMMS y de los componentes de referencia ya diseñados, conservando su estado real. La biblioteca CMMS no está completamente validada en Studio; ningún componente se declarará implementado o validado por aparecer en el catálogo.

Orden de decisión:

1. REUSE_CMMS: reutilizar cuando exista contrato y evidencia CMMS suficiente.
2. ADAPT_VERIFIED_BASE: evaluar componentes verificados de AssetPlan/PULSE y adaptar solo si su contrato encaja.
3. EXTEND_SHARED: ampliar un componente compartido cuando el nuevo uso sea coherente y no rompa consumidores.
4. CREATE_SHARED: proponer un componente compartido si la necesidad se repite o es fundacional.
5. LOCAL_ONLY: mantener local lo específico de una única tarea.

Para cada componente de la página 1 se registra internamente: nombre del catálogo; lifecycle (VALIDATED_CMMS, CMMS_RC, ADAPTATION_CANDIDATE, REFERENCE_ONLY, TO_VALIDATE o LEGACY); fuente/provenance; función; datos/props; eventos; estados; accesibilidad; adaptación necesaria. Si la evidencia no permite elevar su estado, se conserva el estado del catálogo. Esta traza es interna y no aparece en el PDF para Dirección.

### Foundation premium

- Shell, tokens, tipografía, espaciado, superficies, bordes, foco y estados forman una foundation común.
- Se elige arquetipo por tarea; no se fuerza un dashboard uniforme.
- Gráficos solo para métricas gobernadas; tablas/listas cuando la tarea sea comparar y consultar detalle.
- Calidad y procedencia se muestran junto al dato cuando afectan a una decisión.
- Color semántico más texto/icono; nunca solo color.
- No declarar VALIDATED_CMMS ni VISUAL_APPROVED antes de revisar implementación real en Studio.
- El dossier describe layout, contenido, comportamiento y adaptabilidad, evitando requisitos atados a píxeles, fórmulas o controles exclusivos de Canvas.

## 6. Narrativa de capacidades y funciones

La página 2 explica con prosa breve y concreta: propósito; problema; usuario y contexto; objeto y momento del recorrido; capacidad empresarial; funciones observables; resultado, límites y destino siguiente. El lenguaje debe entenderse sin conocer CMMS, mantenimiento ni arquitectura técnica.

No enumerar controles sin explicar el trabajo que permiten. No presentar aspiraciones futuras como capacidades actuales.

## 7. Interpretación de zonas y datos

La página 3 utiliza una explicación por zona con cuatro preguntas: qué información presenta, cómo ayuda a la persona, cómo debe leerse y qué cautela aplica. La fuente del dato se identifica si está confirmada; si no, se marca como pendiente de definición en el material interno, sin trasladar la etiqueta técnica al PDF gerencial.

Distinguir siempre:

- Un valor ausente de un valor igual a cero.
- Una clasificación de un estado de salud o riesgo calculado.
- Una ubicación funcional de una relación física.
- Una referencia documental de un archivo accesible.
- Una propuesta visual de una capacidad ya aprobada.
- Un dato sintético de un registro oficial.

## 8. Carriles del ejemplo P-101

P-101 es un hilo narrativo, no permiso para unificar datos incompatibles.

| Carril | Uso en el dossier | Límite |
|---|---|---|
| NAPP-P101-SYN-001 / C00–C01 | Contexto y análisis RCM cuando el dato esté presente. Cada valor se identifica como sintético y no aprobado. | No afirmar estándar adoptado, plan aprobado ni orden real. |
| APP-05–07 / C02–C03 | Estado sin estándar autorizado, sin actividad elegible y sin borrador evaluable. | No rellenar estado vacío con datos del E2E de orden. |
| CMMS-E2E-01 / APP-08–11 | Recorrido sintético independiente de plan y orden: previsión, programación, ejecución y cierre. | Aprobaciones, calendario o permisos no son reglas reales. |
| Otras experiencias o extensiones | Usar P-101 solo si la información cubre el objeto y la acción. En otro caso, señalar qué debe prepararse antes de la demostración. | No inventar stock, costes, identidades, permisos, integración, KPI, evento o flujo. |

La página 4 incluye condiciones previas; estado inicial; objetivo; pasos numerados; acción; respuesta de la interfaz; dato o estado antes y después; decisión humana; navegación siguiente y límites. Si la experiencia solo permite consultar, dejarlo explícito.

## 9. Contrato de interacción y permisos

| Campo | Pregunta a responder |
|---|---|
| Acción | ¿Qué intenta hacer la persona? |
| Precondición | ¿Qué objeto, estado, versión o selección se requiere? |
| Autoridad | ¿Quién puede hacerlo y en qué ámbito? ¿Está acordado? |
| Control | ¿Dónde y cómo se inicia? |
| Validación | ¿Qué se comprueba y dónde vive la regla? |
| Respuesta | ¿Qué ve durante carga, éxito, bloqueo, error o conflicto? |
| Efecto | ¿Solo navegación/estado local o cambio persistente/evento? |
| Salida | ¿Qué referencia/estado recibe la vista siguiente? |
| Recuperación | ¿Cómo cancela, corrige, reintenta o vuelve sin duplicar? |

Un botón deshabilitado no define seguridad. Si la matriz de permisos no está acordada, no se simula autorización. Para efectos persistentes, citar contrato funcional/dominio y cubrir concurrencia, idempotencia, auditoría y efectos secundarios cuando correspondan.

## 10. Estados y overlays

Definir solo los aplicables: carga, disponible, vacío, no disponible, bloqueado, aviso, error, desactualizado/conflicto, cambios sin guardar, solo lectura y éxito. Diferenciar vacío, no disponible, bloqueado y error.

Cada modal, panel lateral o inspector requiere disparador, propósito, contenido, acciones, validaciones, cierre, efecto y foco de retorno. Confirmar solo para pérdida de cambios o acciones con consecuencia.

## 11. Aceptación por experiencia

- Clasificación principal/secundaria/interna/inspector/futura/en espera.
- Propósito, problema, actor, objeto, arquetipo, entradas, resultado y transiciones definidos.
- Datos y autoridad trazables en fuentes internas.
- Página 1 aplica IAP justificadamente y vincula llamadas visuales con su leyenda.
- Página 2 explica el problema concreto y se entiende sin conocimiento técnico previo.
- Página 3 aclara el significado y las cautelas de zonas y datos.
- Página 4 usa el carril correcto y muestra pasos/resultados legibles.
- Página 5 cubre acceso, validación, error, recuperación y efectos según el tipo de acción.
- Sin clipping, textos solapados ni breadcrumbs rotos.
- Los gaps son visibles; no se ocultan con contenido ficticio.
- La propuesta visual, definición funcional y validación técnica se declaran por separado.

## 12. Aplicación

Aplicar este estándar al [Mapa de cobertura de dossiers](SCREEN_DOSSIER_COVERAGE_MAP_V1.md). Incluye las experiencias de Screen Map V1 y conserva APP-01–APP-31 como referencias heredadas, no como recuento final de pantallas.


## 13. Formato editorial vertical y uso excepcional del apaisado

- La orientación predeterminada de la publicación será vertical, en tamaño A4, para facilitar lectura, impresión y archivo.
- Las páginas de propósito, capacidades, explicación de datos, recorridos, permisos e interacciones se maquetan en vertical.
- Se permite una página apaisada únicamente cuando el contenido lo requiera de forma demostrable. En los dossiers de pantallas, el caso principal es el plano completo de una interfaz de escritorio: conservar su proporción y el tamaño de sus anotaciones evita reducir demasiado los controles y las llamadas.
- La excepción debe limitarse a las páginas necesarias; se conserva vertical el resto de la publicación y se explica el motivo en el pie editorial.
- No se giran tablas ni párrafos para rellenar una página horizontal. Si una tabla no cabe en vertical, se reestructura en fichas o bloques legibles antes de recurrir al apaisado.
- La revisión final comprueba los cambios de orientación, el orden de lectura, los pies, la numeración, los marcadores y la impresión de páginas consecutivas.

El Lote 01, edición 1.4, aplica este criterio: planos de interfaz en las páginas 1, 8 y 15; las otras dieciocho páginas en vertical.
