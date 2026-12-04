# Lote 02 — Activos y biblioteca de estándares

**Experiencias:** AS-03 Asset Create / Edit; AS-04 Equipment Type Library; MSL-01 Maintenance Standards Library.  
**Salida gerencial:** PDF de 15 páginas, cinco por experiencia.  
**Estado:** propuesta conceptual; no representa una pantalla implementada ni una validación de Power Apps Studio.

## Decisiones de diseño y límites

- Las tres experiencias usan el mismo marco premium: navegación lateral, barra global de contexto, breadcrumb, título, descripción y espacio de trabajo propio.
- Cada experiencia cubre diseño visual anotado, problema y capacidades, significado de las zonas/datos, recorrido de P-101 e interacciones, permisos y transiciones.
- AS-03 separa ubicación funcional de relación física. La condición de bomba de reserva de P-102 no demuestra por sí sola una relación de padre físico. El ejemplo inspecciona el registro y cancela; no escribe datos.
- **Gap de navegación AS-03:** el acceso desde Assets List o Asset Detail debe mostrarse y confirmarse. El dossier lo identifica como pendiente en lugar de dar por existente un control que no aparece en las vistas de origen.
- AS-04 gobierna definiciones compartidas de tipo, versión, aplicabilidad de campos y asociación de una ilustración existente. No edita los valores de un activo individual ni crea campos del diccionario inline. Código de catálogo, autoridad, permisos y publicación deben confirmarse.
- MSL-01 localiza fuentes y revisiones. El escenario P-101 conserva el hecho de referencia de que no hay un estándar autorizado aplicable en ese ámbito. La búsqueda no recomienda, adopta ni publica un estándar; esa decisión pertenece al plan del proyecto.
- Referencias a permisos, bloqueo de duplicados, concurrencia, retención de borrador y recuperación son requisitos por definir, no capacidades implementadas.

## Revisión visual aplicada

- Los números de las llamadas del plano coinciden con la leyenda lateral.
- El botón de comparación de revisiones queda fuera de los filtros y no tapa el estado.
- Los textos de propósito, tablas y recorridos se mantienen dentro de sus contenedores.
- La referencia de transición de AS-03 habla de la ficha del activo, sin usar identificadores internos en la explicación gerencial.

## Fuente de datos del ejemplo

Los valores de P-101 se usan exclusivamente como ejemplo didáctico. El código exacto del tipo de catálogo y cualquier operación de escritura requieren confirmación funcional antes de incorporarlos como reglas del producto.
