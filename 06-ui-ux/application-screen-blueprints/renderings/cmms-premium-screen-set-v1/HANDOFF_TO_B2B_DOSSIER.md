# Encargo de integración para el dossier CMMS

Usa el paquete **CMMS 2.0 — Static Enterprise Screen Renderings v1.0** como entrada visual para continuar el dossier gerencial por lotes.

## Fuente de las pantallas

Ruta del repositorio:

`06-ui-ux/application-screen-blueprints/renderings/cmms-premium-screen-set-v1/`

El paquete incluye 31 PNG apaisados a 1600 × 900, el manifiesto por ID, la hoja de contacto, el renderer editable y el registro de revisión. Consulta primero `README.md`, `manifest.json` y `REVIEW_LOG.md`; selecciona los PNG individuales desde `screens/`.

## Cómo utilizarlas

- Conserva los identificadores APP-01–APP-31 y la relación de cada imagen con su ficha narrativa. La hoja de contacto solo sirve para localizar archivos.
- Inserta los PNG como representación objetivo de la interfaz. No los sustituyas por wireframes, pantallas esquemáticas, ilustraciones de componentes ni una reinterpretación visual.
- Construye el dossier por lotes y explica en español de España, para cada pantalla, su propósito, usuario, contexto, datos visibles, acciones, respuesta del sistema, siguiente paso, estados intermedios, decisiones humanas y límites.
- Mantén continuidad visual entre pantallas y recorridos. No recortes, tapes ni reduzcas el texto de la interfaz hasta hacerlo ilegible; ajusta la composición editorial de la página del dossier alrededor de la pantalla.
- Conserva las etiquetas de madurez y procedencia indicadas en la imagen y en el manifiesto. Distingue lo candidato del núcleo, los datos sintéticos E2E-01, la variante independiente E2E-04, las superficies futuras y lo fuera de alcance.
- No presentes una propuesta futura como función implementada. No infieras aprobaciones, roles, permisos, integraciones, saldos, tarifas, umbrales, diagnósticos ni conclusiones que el repositorio no respalde.
- Los 31 IDs son el baseline visual solicitado y no equivalen a 31 destinos de navegación. Respeta el cruce del inventario y `APP12-31_CANONICAL_SCREEN_CROSSWALK_v0.1.md`.

## Revisión antes de cerrar cada lote

Comprueba que las imágenes usadas corresponden a sus IDs y que cada descripción narrativa concuerda con su estado visual. Revisa a tamaño completo que la página editorial no corte ni solape la pantalla. Si la documentación funcional posterior contradice una renderización, conserva el PNG como dirección visual y registra la discrepancia para corregir el contrato o producir una versión nueva; no alteres el significado de forma silenciosa.

Estas imágenes son renderizaciones estáticas de dirección de producto, no capturas de una aplicación CMMS construida ni evidencia de validación en Power Apps Studio.
