# CMMS 2.0 — Guía editorial y guion para renderizaciones premium

**Versión:** 1.0  
**Estado:** estándar de trabajo para los siguientes lotes  
**Interfaz:** inglés · **documentación editorial:** español  
**Viewport de referencia:** escritorio, 1600 × 900 px

## 1. Propósito

Esta guía fija la dirección creativa y el método de trabajo para que cada lote mantenga el nivel visual acordado. Se aplica a las renderizaciones que explican cómo se espera que se vea CMMS antes de que exista la aplicación ejecutable.

La imagen de referencia PlantWise CMMS compartida por Rubén el 10 de diciembre de 2026 fija el umbral de acabado: una interfaz empresarial completa, verosímil y con contenido operativo legible. La [jerarquía física de activos P-101, Lote A v0.2](batches/lote_A/premium_v0.2/AS-02_Asset_Hierarchy_P101_premium_v0.2.png) es el ejemplo visual de referencia dentro del repositorio.

## 2. Dirección creativa invariable

Cada renderización debe leerse como una pantalla de un producto CMMS premium que podría presentarse en una revisión de producto. No debe parecer wireframe, esquema de tarjetas, collage, infografía ni boceto.

### Lenguaje visual

- **Producto:** PlantWise CMMS; misma marca, navegación y patrones en todo el lote.
- **Marco:** aplicación de escritorio apaisada a 1600 × 900 px. No reducir la pantalla para que quepa en una página; el dossier debe reservar espacio para leerla.
- **Estructura:** shell persistente con barra superior, navegación lateral, contexto de proyecto, título de página, breadcrumb y área de trabajo. Cada elemento se conserva si aporta orientación; la composición del contenido cambia según la tarea.
- **Paleta:** navegación y cabecera en azul marino; superficies de trabajo blancas o gris frío; verde/teal para acción primaria y estados positivos; azul para navegación e información; ámbar para candidato, pendiente o no ratificado; rojo solo para error o condición crítica confirmada.
- **Jerarquía:** títulos claros, subtítulos breves, controles con apariencia consistente, tablas y paneles alineados. Tipografía y etiquetas legibles a tamaño completo.
- **Densidad:** incluir el contexto y los datos que la tarea necesita. Evitar grandes huecos accidentales y pantallas compuestas solo por tarjetas. Una pantalla vacía solo es correcta cuando representa un estado vacío real y explica qué lo causa y cómo continuar.
- **Realismo:** utilizar tablas, árbol de activos, formularios, pestañas, estados y paneles adecuados a la operativa. La fotografía industrial solo se incorpora si ayuda a identificar el objeto; se etiqueta como ilustrativa si no representa el activo real.
- **Composición:** conservar la calidad del referente, no copiarlo mecánicamente. La distribución debe corresponder al propósito, estado y decisión de cada pantalla.

## 3. Fidelidad funcional y de datos

La calidad visual nunca justifica inventar el funcionamiento de CMMS.

### Orden de autoridad

1. Contratos funcionales y técnicos aprobados.
2. Identidad, sistema visual y patrones aprobados.
3. Comportamiento observado en una aplicación ejecutable y fuentes actuales del repositorio.
4. Referencias visuales aprobadas, como guía de acabado.
5. Decisiones locales nuevas, identificadas expresamente como propuesta.

### Estados que deben distinguirse

- **Implementado/observado:** se vio en una aplicación ejecutable; indicar entorno y fecha cuando sea relevante.
- **Propuesta de diseño:** experiencia futura no implementada o no verificada.
- **Dato ilustrativo:** valor sintético/anónimo que explica una pantalla o recorrido.
- **Pendiente de decisión:** regla, permiso, relación, dato o comportamiento que necesita confirmación.

No llamar “captura de la aplicación” a una renderización estática. Toda propuesta futura debe indicarse como tal en la imagen o el pie editorial.

### Reglas para los datos y controles

- Mantener una sola fixture coherente durante cada recorrido. Identificadores, nombres, ubicaciones, fechas, estados y relaciones deben coincidir entre pantallas y texto.
- No elevar valores `candidate`, `synthetic`, `to validate` o equivalentes a hechos aprobados. Mostrar su condición junto al dato.
- No inventar KPI, criticidad calculada, salud, órdenes anteriores, última intervención, permisos, aprobaciones, relaciones físicas, integración, resultados o notificaciones para llenar huecos.
- Si un dato no existe, mostrar “Not provided”, “Not assessed” o un estado equivalente solo cuando sea informativo. Si la regla está sin decidir, mostrar “Decision pending” o retirar el control que la presupone.
- No dar por hecho que un botón funciona por aparecer en la imagen. Toda acción visible debe tener una fuente o quedar declarada en la revisión como propuesta pendiente de contrato.
- Para cada acción importante comprobar usuario/permiso, entradas, validación, respuesta, persistencia, siguiente estado y cancelación/recuperación cuando aplique.

## 4. Guion obligatorio para cada lote

### Paso 1 — Cerrar el recorrido antes del diseño

Definir el objetivo de usuario y el proceso de principio a fin. Seleccionar pantallas por tareas, decisiones, cambios de estado y recuperación. Los 31 IDs del inventario son superficies candidatas; no equivalen automáticamente a 31 páginas independientes.

Antes de dibujar, completar una secuencia por paso:

| Campo | Qué se define |
|---|---|
| Escenario y paso | Dónde está la vista en el recorrido |
| Usuario y acceso | Quién la usa y regla de acceso conocida o pendiente |
| Estado inicial | Contexto, registro seleccionado y datos disponibles |
| Objetivo | Qué debe encontrar, decidir o hacer la persona |
| Acción | Acción primaria, secundarias, volver, cancelar y recuperación |
| Respuesta del sistema | Validación, cambio, mensaje y datos que se conservan |
| Siguiente estado | Pantalla, modal o transición que recibe el resultado |
| Evidencia | Fuente exacta y etiqueta: aprobada, observada, propuesta o pendiente |

### Paso 2 — Especificar cada pantalla

Preparar una ficha breve antes de renderizar:

- ID canónico y nombre de la experiencia.
- Escenario, paso y estado.
- Viewport y composición de regiones.
- Texto exacto en inglés y datos visibles con su fuente/estado.
- Controles, estado habilitado/deshabilitado y destino de cada acción.
- Modales, confirmaciones, errores y recuperación necesarios.
- Datos que pasan a la pantalla siguiente.

Si falta un contrato que cambiaría el significado de la vista, no resolverlo por convención: marcarlo como pendiente y representar el estado sin inducir a error.

### Paso 3 — Fijar sistema visual y pantalla maestra

Reutilizar shell, colores, tipografía, espaciado, botones, campos, pestañas, badges y tratamiento de tablas. Crear o actualizar una pantalla maestra del lote. Revisarla a tamaño completo frente al referente de calidad antes de producir las demás. Si falla, corregir el sistema antes de replicarlo.

### Paso 4 — Producir pantallas y estados

Usar SVG, HTML/CSS u otra composición determinista para conservar texto, números y alineación. Usar generación de imagen para fotografía o exploración visual, no como única fuente de etiquetas, controles o tablas exactas. Renderizar en 1600 × 900 px y guardar PNG para revisión y SVG/fuente editable cuando esté disponible.

Crear una vista separada cuando cambie lo que el usuario debe decidir o hacer. Un modal se muestra sobre su pantalla de origen; un paso de wizard se muestra como interfaz, con datos que se arrastran y rutas de continuar/volver. No añadir estados por aumentar el recuento.

### Paso 5 — Revisión individual y del lote

Abrir **cada imagen** a tamaño completo; una hoja de contacto no sustituye esta revisión. Comprobar:

- apariencia de aplicación terminada y coherencia con el referente;
- orientación, grid, márgenes y densidad adecuados a la tarea;
- textos, breadcrumbs, etiquetas, estados y controles legibles;
- ausencia de recortes, solapamientos, truncamiento y contraste insuficiente;
- datos consistentes con la fixture y claramente sintéticos si corresponde;
- controles, modales y resultados fieles al contrato o marcados como propuesta;
- continuidad visual y funcional con la pantalla anterior y posterior.

Registrar incidencias y corregirlas antes de incorporar la imagen al dossier o declarar cerrado el lote.

### Paso 6 — Versionar y dejar trazabilidad

Guardar imágenes, fuentes editables, revisión del lote e índice en una ruta versionada bajo `renderings/batches/lote_<N>/`. Conservar versiones anteriores como histórico; no reemplazar silenciosamente un corte revisado. La revisión debe incluir propósito, estado de evidencia, datos sintéticos, limitaciones, validaciones realizadas y el siguiente gate.

## 5. Plantilla de revisión por pantalla

Para cada render incluir en la revisión del lote:

1. **Experiencia y momento:** qué la precede y qué la sigue.
2. **Propósito:** qué necesita comprender, decidir o realizar el usuario.
3. **Contenido visible:** campos, tablas, estados y origen de datos.
4. **Acciones:** controles, permisos conocidos, validación y estado siguiente.
5. **Intermedios:** modal, confirmación, error o recuperación que cambie el recorrido.
6. **Fidelidad:** implementado, observado, propuesta, ilustrativo o pendiente.
7. **Revisión:** tamaño inspeccionado y resultado de legibilidad/alineación.

## 6. Criterio de aceptación — no cerrar si falla uno

- La pantalla tiene acabado de producto premium comparable a la referencia PlantWise CMMS.
- La persona entiende dónde está, qué registro/contexto está activo y qué puede hacer.
- La composición sirve a la tarea y la información necesaria se lee a 1600 × 900.
- Los datos, estados y relaciones tienen fuente o etiqueta explícita; no hay indicadores ficticios presentados como reales.
- Cada acción visible tiene contrato comprobado o figura como propuesta pendiente.
- Los estados intermedios relevantes están representados en contexto.
- PNG y fuente editable corresponden a la misma versión.
- Las imágenes se inspeccionaron individualmente; clipping, solapamiento, errores de texto y discrepancias se corrigieron.
- La revisión distingue render estático, comportamiento observado y aplicación implementada.

## 7. Regla de continuidad

Antes de crear cualquier lote nuevo, consultar esta guía y la última pantalla de referencia aprobada. Mantener el estándar sin volver a negociar su definición en cada lote. Si una pantalla no puede alcanzar la calidad visual o funcional por falta de fuente, herramienta o decisión, dejarla pendiente y explicar qué dato bloquea el cierre; no rebajar silenciosamente el estándar.
