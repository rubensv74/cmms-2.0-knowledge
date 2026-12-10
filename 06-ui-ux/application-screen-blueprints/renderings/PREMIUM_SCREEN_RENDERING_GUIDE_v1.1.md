# CMMS 2.0 — Guía editorial de renderizaciones premium

**Versión:** 1.1, corrección y complemento de la v1.0  
**Estado:** estándar para nuevos lotes  
**Interfaz propuesta:** inglés · **narrativa del dossier:** español  
**Viewport de referencia:** escritorio, 1600 × 900 px; no fija geometría Power Apps

## Alcance de esta versión

La v1.1 conserva el guion de trabajo, las reglas de fidelidad funcional y los controles de calidad de la [guía v1.0](PREMIUM_SCREEN_RENDERING_GUIDE_v1.0.md). Corrige la interpretación de marca y añade una condición de aceptación para impedir que una referencia visual se convierta accidentalmente en una decisión de producto.

## Marca y referencia visual

La captura PlantWise CMMS aportada por Rubén establece el **umbral de acabado**: shell empresarial completo, tipografía clara, datos operativos plausibles, jerarquía visual, densidad útil y alineación cuidada. No aprueba por sí sola el nombre PlantWise, el logotipo, etiquetas ni contenido funcional.

La fuente vigente de identidad del proyecto es CMMS 2.0. Por tanto:

- Usar “CMMS 2.0” como identidad canónica hasta que exista una decisión aprobada de branding.
- “PlantWise CMMS” y su wordmark pueden aparecer únicamente en estudios de marca rotulados como **propuesta de identidad**. No reutilizarlo como marca estable entre lotes sin aprobación.
- Conservar del referente su nivel de acabado y lenguaje visual, adaptados al sistema visual vigente de CMMS 2.0.
- Mantener navegación, colores semánticos, patrones y controles compartidos. No añadir módulos, permisos o capacidades solo para llenar la pantalla.

## Reglas de continuidad y no regresión

1. Antes de producir un lote, leer los contratos funcionales, screen map, sistema visual, guía v1.0 y revisiones anteriores.
2. El contenido funcional aprobado tiene prioridad sobre cualquier imagen de referencia. Una decisión nueva se etiqueta como propuesta o pendiente.
3. Crear una carpeta versionada nueva por lote. No sobrescribir fuentes, lotes revisados, dossiers publicados ni lotes distintos que compartan números.
4. En cada entrega indicar archivos añadidos, archivos reemplazados (si los hubiera) y documentos previos preservados. Por defecto, el trabajo es aditivo.
5. Mantener fixture sintética coherente y separar dato candidato, dato ilustrativo, dato confirmado y estado pendiente en la pantalla.
6. Renderizar cada pantalla y comprobar pantalla completa, modales, textos, tablas, breadcrumbs, bordes, solapamiento y legibilidad al tamaño de lectura. Corregir antes de enlazar al dossier.
7. Una renderización estática nunca se presenta como captura de aplicación ni valida su ejecución. No declarar una pantalla aprobada visualmente hasta su revisión en Power Apps Studio.

## Lista de aceptación por pantalla

- La composición tiene el acabado del referente y sirve a la tarea concreta; no parece un esquema ni una tarjeta genérica.
- Shell, breadcrumb, título, contenido, modal y pie quedan alineados, completos y sin texto cortado o solapado.
- Cada acción visible tiene un contrato conocido o una etiqueta explícita de propuesta/pending.
- Los estados inicial, vacío, cargando, error, cancelación y éxito se muestran solo cuando están definidos o se etiquetan como propuesta.
- Se inspecciona el render final dentro del dossier, no solo el PNG fuente.

## Referencias

- [Guía v1.0](PREMIUM_SCREEN_RENDERING_GUIDE_v1.0.md): guion y flujo detallado de producción.
- [Sistema visual CMMS](../../CMMS_ASSET_VISUAL_SYSTEM_V1.md): shell, jerarquía y color semántico.
- [Estándar premium](../../CMMS_PREMIUM_SCREEN_STANDARD_V1.md): arquetipos, patrones y estados.
- [Referencia visual de AS-02](batches/lote_A/premium_v0.2/AS-02_Asset_Hierarchy_P101_premium_v0.2.png): ejemplo de calidad, no de identidad ni de datos funcionales aprobados.
