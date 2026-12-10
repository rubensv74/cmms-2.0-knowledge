# Lote A — Operations Overview y Asset Experience

**Renderings:** cuatro vistas · 1600 × 900 · SVG editable  
**Estado:** concepto visual de revisión; no es una captura de Power Apps Studio ni validación de runtime.  
**Experiencias:** OPS-01, AS-01, AS-02.  
**Fuentes:** Screen Map V1; BATCH_01_ASSET_DISCOVERY_v1.0; SCREEN_INVENTORY_v0.7; fixture P-101 de validación UI.

## Vistas

### OPS-01 · Sin proyecto seleccionado

![Operations Overview — no project selected](../../assets/OPS-01_Operations_Overview_v0.1.svg)

Muestra el estado requerido antes de consultar datos de operación. No representa KPI, alertas, work orders ni cifras agregadas.

### AS-01 · Sin contexto de proyecto

![Assets List — select a project](../../assets/AS-01_Assets_List_Empty_Project_v0.1.svg)

La tabla, búsqueda y filtros no ejecutan consultas hasta que exista un scope válido. El estado distingue “sin proyecto” de “sin resultados”.

### AS-01 · Resultado candidato P-101

![Assets List — synthetic P-101 result](../../assets/AS-01_Assets_List_P101_Selected_v0.1.svg)

El scope está rotulado como sintético y procede del harness de demostración. La criticidad aparece “Not ratified”; no se presenta el identificador de un proyecto productivo.

### AS-02 · Detalle de P-101

![Asset Detail — synthetic P-101 fixture](../../assets/AS-02_Asset_Detail_P101_v0.1.svg)

La ficha muestra identidad y ruta funcional del ejemplo. Duty flow y duty pressure permanecen “Not ratified” según el inventario reconciliado. La relación física padre no se infiere; los datos de mantenimiento y las órdenes no se inventan. El icono está rotulado como ilustración de tipo.

## Reglas de esta revisión

- Las imágenes se identifican como conceptos con datos sintéticos; no acreditan implementación o comportamiento de Power Apps.
- APP-01 a APP-03 del carril de selección C00 previo no se fuerzan a la navegación de producto. Estas vistas usan los destinos canónicos OPS-01, AS-01 y AS-02.
- AS-01 distingue el estado sin proyecto de una búsqueda válida sin resultados.
- AS-02 no muestra los valores técnicos en conflicto mientras el fixture P-101 siga sin ratificación para la aplicación.
- Componentes y geometría de Power Apps permanecen candidatos hasta validación en Studio.

## Fuente editable

El script `render_screens.py` genera los SVG y exporta PNGs de revisión con Inkscape. Los SVG de arriba son las imágenes fuente del lote. Para integrar en PDF, insertar el SVG directamente o exportarlo a PNG conservando la vista completa.
