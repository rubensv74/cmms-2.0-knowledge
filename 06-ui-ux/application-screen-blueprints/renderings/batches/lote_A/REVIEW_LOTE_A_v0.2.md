# Lote A — revisión visual y de fidelidad v0.2

**Vistas:** 4 · **Viewport de referencia:** 1600 × 900 · **Idioma de interfaz:** inglés  
**Estado:** propuesta de diseño; no es una captura de Power Apps ni está validada en Studio/runtime.  
**Revisión:** 10 de diciembre de 2026.

## Dirección editorial

La v0.2 reemplaza el acabado esquemático de los primeros conceptos por una composición de producto empresarial: shell PlantWise CMMS, navegación persistente, contexto de proyecto, jerarquía lateral, título y acciones de página, paneles con densidad funcional y una fotografía industrial en la ficha de activo. La referencia visual se usa como umbral de acabado, no como fuente de datos.

## Vistas

### OPS-01 — contexto de proyecto pendiente

![Operations overview — project scope required](premium_v0.2/OPS-01_Operations_Overview_premium_v0.2.png)

Explica por qué el espacio de trabajo no carga KPIs ni registros hasta definir el ámbito.

### AS-01 — lista sin proyecto seleccionado

![Asset register — project scope required](premium_v0.2/AS-01_Assets_List_Empty_Project_premium_v0.2.png)

La búsqueda y los filtros se muestran deshabilitados; el mensaje diferencia contexto pendiente de una consulta ejecutada sin resultados.

### AS-01 — resultado sintético P-101

![Asset register — synthetic P-101 result](premium_v0.2/AS-01_Assets_List_P101_Selected_premium_v0.2.png)

Presenta una única fila de la fixture NAPP-P101-SYN-001. El estado de ciclo de vida se declara candidato; la criticidad no está evaluada y no se simula conexión a un Asset Master productivo.

### AS-02 — jerarquía física y ficha P-101

![Physical asset hierarchy — P-101](premium_v0.2/AS-02_Asset_Hierarchy_P101_premium_v0.2.png)

La vista muestra la ruta Demo Plant → Process Unit A → Cooling Water → Pump Train P-101 y el registro candidato P-101. El flujo de 120 m³/h, la presión de 6 bar, el servicio y la redundancia se marcan como sintéticos/candidatos, no ratificados. P-102, M-101 y el acoplamiento aparecen únicamente como menciones del caso sin vínculo de jerarquía. No se inventan fabricante, modelo, órdenes anteriores, fecha de última intervención, salud, métricas ni criticality score.

## Controles de fidelidad y revisión visual

- Coherencia del shell y del lenguaje inglés entre las cuatro vistas.
- Salida revisada en tamaño completo 1600 × 900; textos, datos, alineación, solapamientos, recortes y contraste comprobados visualmente.
- La imagen de bomba es una ilustración fotográfica generada; no identifica un activo real ni un fabricante.
- Los controles de acciones y navegación son parte de la propuesta. Su contrato, permisos, formularios, validación, persistencia, cancelación y recuperación aún no están verificados en Studio.
- La referencia de entrada muestra datos de operación que no están ratificados en la fixture; no se reutilizaron esos valores.

## Próximo gate

Revisar el concepto con el contrato funcional de Asset Register/Physical Asset Hierarchy, confirmar permisos y disponibilidad de acciones, y validar el montaje en Power Apps Studio antes de llamarlo captura o pantalla implementada.
