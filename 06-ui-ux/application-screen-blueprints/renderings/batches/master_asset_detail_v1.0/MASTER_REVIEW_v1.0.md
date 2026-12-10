# Revisión de pantalla maestra — Asset Detail v1.0

**ID de catálogo:** APP-03 (solo metadata)  
**Nombre visible en interfaz:** Asset Detail  
**Salida:** 1600 × 900 px PNG más SVG editable; imagen base de tipo ilustrativo vinculada localmente.

## Resultado de revisión visual

La pantalla se compuso desde cero con el shell empresarial PlantWise CMMS de la referencia del usuario y una disposición propia para Asset Detail. La jerarquía se lee en tres niveles: navegación, identidad/contexto del activo y workspace. La ubicación funcional se muestra como árbol/location path; la relación física ADR aparece en un bloque distinto. Esto conserva la diferencia entre FLH y composición física.

La imagen se inspeccionó completa a tamaño 1600 × 900. Se corrigieron desbordamiento de la navegación lateral, solapamiento del estado del activo y contenido editorial de pie. En la exportación actual no se observan recortes ni solapamientos en textos, tabs, tablas o paneles. No hay códigos APP, nombres de archivos, rutas de repositorio ni marcas de revisión dentro de la interfaz.

## Contraste con la fuente P-101

- **Identidad:** P-101, bomba centrífuga horizontal, en operación.
- **Perfil técnico:** Duty flow 120 m³/h, Duty pressure 6 bar y redundancia P-102 en reserva automática.
- **Ausencias:** fabricante, modelo y serie no disponibles; no se transforman en valores inventados.
- **Ubicación:** Demo Plant > Process Unit A > Cooling Water > Pump Train P-101, presentada como FLH.
- **ADR:** no hay ParentAssetCode ni RelationshipType en la fixture; la pantalla muestra “No parent asset recorded”.
- **Visual:** la imagen se identifica como Type Illustration; no se presenta como fotografía probada del activo P-101.
- **Ingeniería:** ficha técnica, P&ID y manual se muestran como referencias solamente; no aparecen botones que prometan abrir documentos no conectados.
- **Mantenimiento:** no se inventan órdenes abiertas, eventos, vencimientos, Health Index ni última intervención.

## Revisión de verdad funcional

El shell, las pestañas de Asset Detail, los campos y las relaciones se trazan a Asset Screen Architecture V1, Asset Experience Contract V1 y la fixture `p101-asset-detail.v1.json`. `Create Work Order` y `Edit Asset` proceden del Screen Map como acciones propuestas; su efecto no se afirma ni se representa como exitoso. La imagen no es captura de una ejecución en Power Apps.

## Identidad de marca

El wordmark PlantWise CMMS sigue la referencia visual aportada por el usuario y su preferencia previa. El Screen Map del repositorio aún etiqueta la marca como no aprobada; por tanto, el wordmark permanece como propuesta hasta que esa decisión se reconcilie. Esto no afecta a la estructura ni al resto del estándar visual.

## Gate

La pantalla maestra cumple la referencia de acabado y el contrato de datos necesario para iniciar producción por lotes. La fuente SVG y el PNG corresponden a la misma versión. Las pantallas siguientes deberán mantener densidad de información, legibilidad, shell y disciplina de datos, adaptando el arquetipo a su tarea.
