# CMMS 2.0 — Catálogo y diseño de pantallas

Espacio de trabajo para consolidar el mapa de superficies de CMMS 2.0 y desarrollar contratos de pantalla trazables a las fuentes funcionales.

## Estado

- Inventario: **31 superficies candidatas** según el baseline provisional; no equivale a navegación aprobada ni a 31 pantallas de aplicación confirmadas.
- Lote 01: APP-01 a APP-03 — Contexto del caso y del activo.
- Lote 02: APP-04 — Ingeniería de fiabilidad RCM.
- Madurez visual: conceptos; no implementados ni validados en Power Apps Studio.
- Alcance: separa el núcleo de la aplicación sintética descrito por la especificación v0.20 de extensiones candidatas.

## Documentos

- [Inventario y reconciliación v0.3](SCREEN_INVENTORY_v0.3.md)
- [Lote 01 — APP-01 a APP-03](batches/BATCH_01_C00_CASE_AND_ASSET_CONTEXT_v0.1.md)
- [Lote 02 — APP-04 RCM](batches/BATCH_02_APP04_RCM_ENGINEERING_v0.1.md)

## Referencias visuales

- [APP-01 · Inicio del caso](assets/APP-01_Case_Home_v0.2.png)
- [APP-02 · Explorador de activos](assets/APP-02_Asset_Explorer_v0.2.png)
- [APP-03 · Contexto del activo](assets/APP-03_Asset_Context_v0.2.png)
- [APP-04 · Ingeniería de fiabilidad RCM](assets/APP-04_Reliability_Engineering_v0.1.png)
- [APP-06 · Plan del proyecto, estado vacío corregido](assets/APP-06_Project_Plan_Empty_State_v0.2.png)

## Principios de trabajo

- Diseñar recorridos conectados y contratos completos: tarea, entradas, acciones, estados, salidas, permisos, transiciones y dependencias.
- Mantener la jerarquía vigente: navegación → identidad de página → contexto → resumen/gate opcional → workspace.
- El shell compartido no obliga a usar el mismo arquetipo de workspace.
- Etiquetar datos sintéticos, propuestas y decisiones pendientes.
- Un concepto visual no constituye evidencia de implementación, aprobación funcional ni validación de Studio.
- Registrar en cada lote qué se conserva, qué se propone y qué requiere decisión antes de persistencia.
