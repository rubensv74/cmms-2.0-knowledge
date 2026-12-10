# Lote A — renderizaciones premium v0.2

Cuatro vistas de referencia a 1600 × 900 para OPS-01, AS-01 (estado sin ámbito y resultado P-101) y AS-02 (jerarquía física y ficha P-101).

Son **propuestas de diseño con datos ilustrativos**, no capturas de Power Apps ni evidencia de comportamiento ejecutable. El contenido funcional se limita a la fixture sintética de P-101; los campos candidatos o pendientes aparecen señalados en pantalla. El resto de acciones y patrones visuales forman parte de la propuesta, sujetos a contrato y validación en Power Apps Studio.

La versión 0.2 sustituye la dirección visual de los primeros borradores v0.1. Conserva los valores de la fixture cuando son pertinentes y evita inventar registros de mantenimiento, órdenes históricas, salud del activo, fabricante/modelo, relaciones físicas, criticidad o KPIs.

## Archivos

- `OPS-01_Operations_Overview_premium_v0.2.png`
- `AS-01_Assets_List_Empty_Project_premium_v0.2.png`
- `AS-01_Assets_List_P101_Selected_premium_v0.2.png`
- `AS-02_Asset_Hierarchy_P101_premium_v0.2.png`
- `render_premium.py` — composición SVG determinista y exportación PNG con Inkscape. Requiere `assets/p101_pump_photo.jpg`.
- `assets/p101_pump_photo.jpg` — fotografía ilustrativa generada para la propuesta visual.

Véase también la [revisión visual y de fidelidad](../REVIEW_LOTE_A_v0.2.md).
