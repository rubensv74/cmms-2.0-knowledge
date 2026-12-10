# CMMS 2.0 — Catálogo y diseño de pantallas

Espacio de trabajo para consolidar el mapa de superficies de CMMS 2.0 y desarrollar contratos de pantalla trazables a las fuentes funcionales.

## Estado

- Inventario: **31 superficies candidatas heredadas**; no equivalen a 31 destinos confirmados.
- Screen Map V1: **21 experiencias canónicas propuestas**, entre principales, secundarias, internas y futuras.
- Estándar de dossier: cinco bloques editoriales por experiencia, con paginación flexible. Las páginas de explicación se amplían cuando hace falta para mantener lectura cómoda; solo los planos visuales de interfaz usan apaisado.
- Biblioteca IAP/CMMS: uso obligatorio con provenance y lifecycle. Componentes no validados no se presentan como implementados; los gaps se registran para decisión.
- Entrega para Dirección: **Lote 01 — OPS-01, AS-01 y AS-02**, PDF de 21 páginas, edición 1.5. Incluye tres planos completos de interfaz con controles visuales plausibles para Canvas, más narrativa, explicación de zonas, recorrido didáctico e interacciones; los tres planos van en apaisado y las 18 páginas de apoyo, en vertical. La explicación de zonas y el recorrido se distribuyen en dos páginas por experiencia para mejorar la legibilidad. **Lote 02 — AS-03, AS-04 y MSL-01**, edición 1.0, requiere remaquetación vertical. Ambos son propuestas conceptuales, no implementaciones validadas en Power Apps Studio.
- El PDF es el formato de presentación. Los archivos HTML y Markdown son fuentes de trabajo internas y no sustituyen la entrega gerencial.
- Los lotes APP-01–APP-11 previos se conservan como antecedentes y trazabilidad; se reconciliarán contra el mapa canónico al actualizar cada experiencia.
- Cruce APP-12 a APP-31: referencias al mapa canónico, no pantallas independientes por defecto.
- Idioma de interfaz CMMS: inglés. Documentación del dossier: español.
- Madurez visual: conceptos; no implementados ni validados en Power Apps Studio.
- Alcance: separa el núcleo de la aplicación sintética descrito por la especificación v0.20 de extensiones candidatas.

## Propuesta editorial pendiente de validación

- [Propuesta de mejora editorial premium para validar](editorial-proposals/CMMS_Plan_Mejora_Editorial_Premium_v1.0.pdf) · [versión editable](editorial-proposals/CMMS_Plan_Mejora_Editorial_Premium_v1.0.md)

## Documentos

- [Inventario y reconciliación v0.7](SCREEN_INVENTORY_v0.7.md)
- [Estándar de dossier premium por pantalla V1.4](PREMIUM_SCREEN_DOSSIER_STANDARD_V1.md)
- [Mapa de cobertura aplicado al Screen Map V1.5](SCREEN_DOSSIER_COVERAGE_MAP_V1.md)
- [Lote 01 — dossier gerencial en PDF, edición 1.5](batches/CMMS_2.0_Dossier_Gerencia_Lote_01_v1.5.pdf)
- [Auditoría editorial final del Lote 01, edición 1.5](batches/BATCH_01_EDITORIAL_AUDIT_v1.5.md)
- [Criterio editorial aplicado al Lote 01, edición 1.4](batches/BATCH_01_EDITORIAL_REFORMAT_v1.4.md)
- [Edición anterior del Lote 01, v1.4](batches/CMMS_2.0_Dossier_Gerencia_Lote_01_v1.4.pdf)
- [Lote 01 — dossier gerencial en PDF, edición 1.2](batches/CMMS_2.0_Dossier_Gerencia_Lote_01_v1.2.pdf)
- [Criterio editorial aplicado al Lote 01](batches/BATCH_01_EDITORIAL_REFORMAT_v1.2.md)
- [Lote 02 — dossier gerencial en PDF, edición 1.0](batches/CMMS_2.0_Dossier_Gerencia_Lote_02_v1.0.pdf)
- Fuentes internas de trabajo del lote 02: [decisiones y límites funcionales](batches/BATCH_02_ASSET_AND_STANDARDS_v1.0.md)
- Fuentes internas de trabajo: [ficha funcional](batches/BATCH_01_ASSET_DISCOVERY_v1.0.md) · [composición visual HTML](batches/BATCH_01_ASSET_DISCOVERY_v1.0.html)
- [Antecedente APP-01 a APP-03 — contexto C00](batches/BATCH_01_C00_CASE_AND_ASSET_CONTEXT_v0.1.md)
- [Lote 02 previo — APP-04 RCM](batches/BATCH_02_APP04_RCM_ENGINEERING_v0.1.md)
- [Lote 03 previo — APP-05 a APP-07 Estándares y Plan](batches/BATCH_03_APP05-APP07_STANDARDS_AND_PROJECT_PLAN_v0.2.md)
- [Lote 04 previo — APP-08 a APP-11 Previsión a cierre](batches/BATCH_04_APP08-APP11_TRIGGERING_TO_CLOSURE_v0.1.md)
- [Cruce APP-12–APP-31 con Screen Map V1](APP12-31_CANONICAL_SCREEN_CROSSWALK_v0.1.md)

## Referencias visuales previas

- [APP-01 · Inicio del caso](assets/APP-01_Case_Home_v0.2.png)
- [APP-02 · Explorador de activos](assets/APP-02_Asset_Explorer_v0.2.png)
- [APP-03 · Contexto del activo](assets/APP-03_Asset_Context_v0.2.png)
- [APP-04 · Ingeniería de fiabilidad RCM](assets/APP-04_Reliability_Engineering_v0.1.png)
- [APP-05 · Maintenance Standards](assets/APP-05_Maintenance_Standards_v0.2.png)
- [APP-06 · Project Maintenance Plan Studio](assets/APP-06_Project_Plan_Empty_State_v0.4.png)
- [APP-07 · Review readiness (PMP-02)](assets/APP-07_Project_Plan_Review_Gate_v0.2.png)
- [APP-08 · Triggers & Forecast (PMP-T01)](assets/APP-08_Triggers_Forecast_v0.1.png)
- [APP-09 · Backlog & Scheduling Board (SCH-01)](assets/APP-09_Backlog_Scheduling_v0.1.png)
- [APP-10 · Execution feedback (WO-03)](assets/APP-10_Work_Execution_v0.1.png)
- [APP-11 · Technical Closure (WO-04)](assets/APP-11_Technical_Closure_v0.1.png)

## Principios de trabajo

- Diseñar recorridos conectados y contratos completos: tarea, entradas, acciones, estados, salidas, permisos, transiciones y dependencias.
- Mantener la jerarquía vigente: navegación → identidad de página → contexto → resumen/gate opcional → workspace.
- El shell compartido no obliga a usar el mismo arquetipo de workspace.
- Usar componentes IAP/CMMS en su estado real; adaptar AssetPlan/PULSE antes de crear componentes nuevos.
- Etiquetar datos sintéticos, propuestas y decisiones pendientes.
- Un concepto visual no constituye evidencia de implementación, aprobación funcional ni validación de Studio.
- Registrar en cada lote qué se conserva, qué se propone y qué requiere decisión antes de persistencia.


## Renderizaciones premium estáticas v1.0

- [Paquete de 31 pantallas CMMS premium](renderings/cmms-premium-screen-set-v1/README.md) · [hoja de contacto](renderings/cmms-premium-screen-set-v1/CONTACT-SHEET.jpg) · [encargo de integración para el dossier B2B](renderings/cmms-premium-screen-set-v1/HANDOFF_TO_B2B_DOSSIER.md).
- Son renderizaciones estáticas de dirección de producto, una por cada ID APP-01–APP-31. No son capturas de una aplicación construida ni equivalen a 31 destinos confirmados; consultar el inventario reconciliado y el manifiesto del paquete.
