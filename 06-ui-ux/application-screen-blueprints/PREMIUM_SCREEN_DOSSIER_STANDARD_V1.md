# CMMS 2.0 — Estándar de dossier premium por pantalla

**Versión:** 1.1  
**Estado:** estándar editorial activo para el dossier. No equivale a aprobación funcional ni a validación en Power Apps Studio.  
**Ámbito:** experiencias canónicas propuestas por Screen Map V1 y vistas internas necesarias para explicar sus interacciones.  
**Idioma:** interfaz conceptual en inglés; explicación del dossier en español.

## 1. Objetivo

Cada experiencia tendrá un dossier legible por sí mismo que explique qué ve la persona, para qué sirve, qué puede hacer y qué ocurre después. Debe guiar una primera Canvas App y conservar un contrato visual y funcional trasladable a otra tecnología.

La calidad premium procede de composición, jerarquía, densidad, tipografía, estados, datos, interacción y consistencia. No se consigue añadiendo tarjetas, cifras o gráficos decorativos. Cada elemento explica una tarea, dato, decisión o transición.

## 2. Estructura base: cuatro páginas por experiencia

| Página | Nombre | Contenido que debe resolver |
|---|---|---|
| 1 | Plano visual de la pantalla | Vista limpia sin datos de ejemplo. Muestra shell, navegación, jerarquía, regiones y componentes. Anota fuera de la UI qué es cada elemento, qué dato presenta, su procedencia y si es compartido o local. |
| 2 | Propósito, problema, capacidades y funciones | Explicación narrativa para lectores no técnicos: necesidad, usuario, información, decisiones, resultados y límites. Incluye siempre un párrafo explícito bajo el encabezado “Qué problema resuelve esta pantalla”, seguido de propósito, capacidades y funciones. Distingue capacidades de producto de acciones concretas. |
| 3 | Recorrido ilustrado del caso | Ejemplo con P-101 cuando exista una fixture autorizada para ese tramo. Expone estado inicial, objetivo, decisiones, pasos del usuario, respuesta de la interfaz, estado resultante y salida a la siguiente experiencia. |
| 4 | Interacciones, reglas y transiciones | Contrato verificable de acciones: condición previa, actor/permiso, control, validación, respuesta visible, efecto en datos/estado, cancelación, error/recuperación y destino. Incluye overlays y vistas internas. |

Se añade una página solo si un flujo complejo no cabe con legibilidad en la página 4. La extensión debe corresponder a una tarea o rama real, no a una cuota. Los modales informativos simples se documentan en página 4.

## 3. Edición para Dirección

El dossier presentado a gerencia se publica en PDF. Su redacción explica el valor y el funcionamiento en lenguaje comprensible para responsables de operación, mantenimiento e ingeniería que no necesitan conocer la arquitectura interna. No debe mostrar etiquetas de producción, estados de catálogo, nombres internos de componentes, huecos de validación ni expresiones como “candidate”, “TO_VALIDATE”, “REFERENCE_ONLY”, “read model”, “fixture” o equivalentes. Las limitaciones relevantes se expresan como alcance de la propuesta o como información que debe confirmarse antes de una demostración.

La página de propósito de cada experiencia incluye el párrafo visible “Qué problema resuelve esta pantalla”. No se da por cumplido este requisito con un propósito genérico, una lista de funciones o el título de la página: el párrafo identifica la dificultad concreta que la persona usuaria afronta y explica cómo esa experiencia la reduce.

Las fichas técnicas, provenance, lifecycle, gaps de componentes y contratos detallados se conservan en las fuentes internas del repositorio. El PDF gerencial no se sustituye por HTML.

## 4. Fidelidad del plano visual

1. Sin ejemplo no significa sin contenido: se conservan nombres reales de controles, etiquetas y columnas; se omiten valores de ejemplo, identidad P-101 y resultados sintéticos.
2. Las notas explicativas se distinguen con numeración/callouts y leyenda; nunca parecen textos o datos de la UI.
3. El plano se compone con elementos editables y texto revisado. Una imagen generada puede servir como referencia estética, pero no es contrato de espaciado, copy, datos o comportamiento.
4. Cada región responde a una tarea o dato del contrato. KPI, gráfico, alerta y contador requieren semántica y fuente.
5. Shell compartido obligatorio según el estándar premium: sidebar, global top bar que fija proyecto/contexto y page header. El header incluye título, breadcrumb cuando aplique, subtítulo funcional y hero visual contextual solo cuando aporte orientación. Hero no reemplaza datos ni ocupa espacio operativo crítico.
6. El contexto persistente muestra proyecto/caso/activo/orden según la experiencia. No repite datos por decoración ni infiere contexto de una selección obsoleta.

## 5. Aplicación de la biblioteca IAP/CMMS

La composición parte de la biblioteca de componentes IAP/CMMS y de componentes de referencia ya diseñados, conservando su lifecycle real. La biblioteca CMMS no está completamente validada en Studio; ningún componente se declarará implementado o validado por aparecer en el catálogo.

Orden de decisión:

1. REUSE_CMMS: reutilizar cuando exista contrato y evidencia CMMS suficiente.
2. ADAPT_VERIFIED_BASE: evaluar componentes verificados de AssetPlan/PULSE y adaptar solo si su contrato encaja.
3. EXTEND_SHARED: ampliar un componente compartido cuando el nuevo uso sea coherente y no rompa consumidores.
4. CREATE_SHARED: proponer un componente compartido si la necesidad se repite o es fundacional.
5. LOCAL_ONLY: mantener local lo específico de una única tarea.

Para cada componente de página 1 registrar: nombre del catálogo; lifecycle (VALIDATED_CMMS, CMMS_RC, ADAPTATION_CANDIDATE, REFERENCE_ONLY, TO_VALIDATE o LEGACY); fuente/provenance; función; datos/props; eventos; estados; accesibilidad; adaptación necesaria. Si la evidencia no permite elevar su estado, conservar el estado del catálogo.

### Foundation premium

- Shell, tokens, tipografía, espaciado, superficies, bordes, foco y estados forman una foundation común.
- Se elige arquetipo por tarea; no se fuerza un dashboard uniforme.
- Gráficos solo para métricas gobernadas; tablas/listas cuando la tarea sea comparar y consultar detalle.
- Calidad y procedencia se muestran junto al dato cuando afectan a una decisión.
- Color semántico más texto/icono; nunca solo color.
- No declarar VALIDATED_CMMS ni VISUAL_APPROVED antes de revisar implementación real en Studio.
- El dossier describe layout, contenido, comportamiento y adaptabilidad, evitando requisitos atados a píxeles, fórmulas o controles exclusivos de Canvas.

## 6. Narrativa de capacidades y funciones

La página 2 explica con prosa breve y concreta: propósito; usuario y contexto (marcando hipótesis); objeto y momento del recorrido; capacidad empresarial; funciones observables; significado, fuente y calidad de los datos; resultado, límites y destino siguiente. El lenguaje debe entenderse sin conocer CMMS, mantenimiento ni arquitectura técnica.

No enumerar controles sin explicar el trabajo que permiten. No presentar aspiraciones futuras como capacidades actuales.

## 7. Carriles del ejemplo P-101

P-101 es un hilo narrativo, no permiso para unificar datos incompatibles.

| Carril | Uso en el dossier | Límite |
|---|---|---|
| NAPP-P101-SYN-001 / C00–C01 | Contexto y análisis RCM candidato; cada valor se marca sintético/candidato/no aprobado. | No afirmar estándar adoptado, plan aprobado ni WO real. |
| APP-05–07 / C02–C03 | Estado sin estándar autorizado, sin actividad elegible y sin borrador evaluable. | No rellenar estado vacío con datos del E2E de orden. |
| CMMS-E2E-01 / APP-08–11 | Recorrido sintético independiente de plan y WO: previsión, programación, ejecución y cierre. | SYNTHETIC_DEMO_ONLY; aprobaciones, calendario o permisos no son reglas reales. |
| Otras experiencias o extensiones | Usar P-101 solo si contrato/fixture cubre objeto y acción. En otro caso, marcar FIXTURE_REQUIRED. | No inventar stock, costes, identidades, permisos, integración, KPI, evento o workflow. |

Página 3 incluye fixture/versionado; estado inicial; objetivo; pasos numerados; acción; respuesta de interfaz; dato/estado antes y después; decisión humana; navegación siguiente y límites. Si solo consulta, dejarlo explícito.

## 8. Contrato de interacción y permisos

| Campo | Pregunta a responder |
|---|---|
| Acción | ¿Qué intenta hacer la persona? |
| Precondición | ¿Qué objeto, estado, versión o selección se requiere? |
| Autoridad | ¿Quién puede hacerlo y en qué ámbito? ¿Aprobado o pendiente? |
| Control | ¿Dónde y cómo se inicia? |
| Validación | ¿Qué se comprueba y dónde vive la regla? |
| Respuesta | ¿Qué ve durante carga, éxito, bloqueo, error o conflicto? |
| Efecto | ¿Solo navegación/estado local o cambio persistente/evento? |
| Salida | ¿Qué referencia/estado recibe la vista siguiente? |
| Recuperación | ¿Cómo cancela, corrige, reintenta o vuelve sin duplicar? |

Un botón disabled no define seguridad. Si la matriz de permisos no está aprobada, declarar PERMISSION_NOT_DEFINED y no simular autorización. Para efectos persistentes, citar contrato funcional/dominio y cubrir concurrencia, idempotencia, auditoría y side effects cuando correspondan.

## 9. Estados y overlays

Definir solo los aplicables: loading, ready, empty, not available, blocked, warning, error, stale/conflict, dirty/unsaved, read-only y success. Diferenciar EMPTY, NOT_AVAILABLE, BLOCKED y ERROR.

Cada modal/drawer/inspector requiere disparador, propósito, contenido, acciones, validaciones, cierre, efecto y foco de retorno. Confirmar solo para pérdida de cambios o acciones con consecuencia.

## 10. Aceptación por experiencia

- Clasificación principal/secundaria/interna/inspector/futura/HOLD.
- Propósito, actor, objeto, arquetipo, entradas, resultado y transiciones definidos.
- Datos y autoridad trazables.
- Página 1 aplica IAP justificadamente y distingue candidatos de validados.
- Página 2 se entiende sin conocimiento técnico previo.
- Página 3 usa el carril correcto y muestra pasos/resultados legibles.
- Página 4 cubre permiso, validación, error, recuperación y efectos.
- Sin clipping, textos solapados ni breadcrumbs rotos.
- Los gaps son visibles; no se ocultan con contenido ficticio.
- La propuesta visual, definición funcional y validación técnica se declaran por separado.

## 11. Aplicación

Aplicar este estándar al [Mapa de cobertura de dossiers](SCREEN_DOSSIER_COVERAGE_MAP_V1.md). Incluye las 21 experiencias de Screen Map V1 y conserva APP-01–APP-31 como referencias heredadas, no como recuento final de pantallas.
