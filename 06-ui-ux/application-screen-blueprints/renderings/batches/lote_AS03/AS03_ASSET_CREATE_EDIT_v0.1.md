# Lote AS-03 — Alta y edición de activo

**Corte:** v0.1 · **Estado:** propuesta funcional/visual para revisión · **Idioma de UI:** inglés · **Dossier:** español.

## Alcance

AS-03 guía la creación o corrección de un Asset Master gobernado. El recorrido conceptual contiene cuatro secciones —Identity, Classification + FLH, ADR / Physical Context y Source / Review— y un modal para elegir opcionalmente el padre físico. La composición progresiva se propone para validar en Power Apps Studio; no está fijada por el contrato funcional.

## Escenario y límites de evidencia

El fixture P-101 menciona una bomba P-102 en espera automática, pero no contiene un registro maestro P-102 ni una relación física entre ambas bombas. Este dossier presenta P-102 y “Standby centrifugal pump” como borrador ilustrativo. Cooling Water y el tipo de equipo son candidatos del ejemplo; los demás atributos no respaldados siguen vacíos. No se concluye que P-101 sea padre físico de P-102.

## Secuencia

| Orden | Superficie | Propósito | Salida propuesta |
|---|---|---|---|
| 1 | Identity | Capturar la identidad y mostrar qué atributos son opcionales o pendientes | Borrador no persistido |
| 2 | Classification + FLH | Seleccionar tipo gobernado, ubicación funcional, modo y criticidad si existen políticas/catálogos | Borrador con clasificación y FLH candidatos |
| 3 | ADR / Physical Context | Seleccionar padre y tipo de relación opcionales sin sustituir FLH | Borrador con padre o sin ADR |
| 3b | Select Physical Parent modal | Buscar/seleccionar, cancelar o continuar sin padre | Estado del modal; consulta real pendiente |
| 4 | Source / Review | Revisar procedencia, campos incompletos y puertas de escritura | Guardado bloqueado en esta propuesta |

## Pantallas y archivos

Los PNG son renderizaciones de revisión, no capturas de Power Apps. Los SVG conservan la composición editable.

- `premium_v0.1/AS03_01_Identity_v0.1.png` y `.svg`
- `premium_v0.1/AS03_02_Classification_FLH_v0.1.png` y `.svg`
- `premium_v0.1/AS03_03_ADR_v0.1.png` y `.svg`
- `premium_v0.1/AS03_03b_ADR_Parent_Selector_Modal_v0.1.png` y `.svg`
- `premium_v0.1/AS03_04_Source_Review_v0.1.png` y `.svg`

## Gate previo a implementación

Aún deben concretarse permisos y alcance de proyecto; autoridad campo a campo; requiredness; catálogos publicados; unicidad de AssetCode y conflictos; reglas ADR, ciclos y RelationshipType; semántica OWN/INHERIT; contrato de pantalla → Power Automate → procedimiento SQL (nombre, parámetros, tipos, respuesta y errores); validación backend, guardia asíncrona, idempotencia, concurrencia, cancelación y reintento. La pantalla final deja `Save Asset` deshabilitado en revisión conceptual. No representa un bloqueo productivo ratificado ni una escritura exitosa.

## Fuentes funcionales

- `06-ui-ux/CMMS_ASSET_SCREEN_ARCHITECTURE_V1.md`
- `02-functional/asset-master/CMMS_ASSET_EXPERIENCE_CONTRACT_V1.md`
- `02-functional/asset-master/CMMS_ASSETS_LIST_FUNCTIONAL_BASELINE_V1.md`
- `06-ui-ux/CMMS_ASSET_VISUAL_SYSTEM_V1.md`
- `06-ui-ux/CMMS_PREMIUM_SCREEN_STANDARD_V1.md`
- `canonical_source/CMMS_NEW_APP_CASE_P101_SYNTH_v0.1.json`

## No regresión

Este lote se agrega en carpeta y versión nuevas. No modifica el dossier general premium v2.0, Lote 01, Lote A v0.2 ni `BATCH_02_APP04_RCM_ENGINEERING_v0.1`. La guía v1.1 complementa la guía visual v1.0 y resuelve la autoridad de la marca sin cambiar la dirección de acabado.
