# Diagramas funcionales — dossier CMMS 2.0

**Estado:** borradores v0.1 para revisión funcional.  
**Uso:** explicar responsabilidades y recorridos de negocio en el dossier. No son arquitectura técnica, diseño de integración ni evidencia de ejecución.

## Contenido

| Documento | Pregunta que responde | Fuente principal | Madurez |
|---|---|---|---|
| [Arquitectura funcional por bloques](arquitectura-funcional-cmms-v0.1.md) | ¿Qué bloques funcionales participan y dónde están sus límites? | [Recorrido funcional](../../../02-functional/process-model/functional-journey.md), [registro de escenarios](../scenarios/SCENARIO_REGISTER_V1.md) | C00–C07 como baseline documental; varios flujos y autoridades siguen por validar |
| [Ingeniería hasta el plan del proyecto](secuencia-ingenieria-a-plan-v0.1.md) | ¿Cómo llega una decisión RCM o la adopción de un estándar a una propuesta de plan gobernada? | [Recorrido funcional](../../../02-functional/process-model/functional-journey.md), [modelo MSL](../../../02-functional/process-model/maintenance-standards-library.md) | Propuesta funcional; aprobación/publicación por validar |
| [Plan publicado hasta ejecución](secuencia-plan-a-ejecucion-v0.1.md) | ¿Cómo se separan previsión, ocurrencia, orden, programación, ejecución y cierre técnico? | [Contrato de disparadores](../../../02-functional/process-model/triggering-condition-monitoring-contract-v0.1.md), [contrato de información de retorno](../../../02-functional/process-model/work-management-execution-feedback-contract-v1.0.md) | Contratos documentados; validación local y algunas reglas de Work Management pendientes |
| [Hallazgo y seguimiento correctivo](secuencia-hallazgo-seguimiento-correctivo-v0.1.md) | ¿Qué ocurre si la ejecución identifica una reparación adicional? | [Registro de escenarios](../scenarios/SCENARIO_REGISTER_V1.md), [contrato de información de retorno](../../../02-functional/process-model/work-management-execution-feedback-contract-v1.0.md) | Parcial / abierto |
| [Datos reales y revisión de eficacia](secuencia-datos-reales-revision-eficacia-v0.1.md) | ¿Cómo se convierten los datos de ejecución en una revisión humana sin cambiar el plan automáticamente? | [Recorrido funcional](../../../02-functional/process-model/functional-journey.md), [registro de escenarios](../scenarios/SCENARIO_REGISTER_V1.md) | Concepto funcional con criterio y autoridad local pendientes |

## Convenciones

- **Plan de Mantenimiento del Proyecto**: versión gobernada que reúne actividades, origen, aplicabilidad, frecuencia, recursos y referencias de ejecución.
- **Previsión**: resultado derivado; consultarlo no materializa por sí solo una orden.
- **Ocurrencia**: registro persistente de demanda cuando se alcanza el límite de liberación.
- **DueAt**: límite de vencimiento; no debe confundirse con ReleaseAt ni con la ventana de programación.
- **Decisión humana**: debe tener responsable y motivo. Los roles concretos no se consideran aprobados por estos diagramas.
- **Trazos conceptuales**: representan contratos funcionales y no prueban conectividad, automatización ni comportamiento desplegado.

## Decisiones que no deben inferirse

1. La aprobación/publicación real del plan y sus autoridades están por confirmar.
2. El calendario, la capacidad y varias reglas de preparación/programación local están pendientes.
3. Los permisos PTW/LOTO se representan como frontera externa; no se presupone integración.
4. El proceso de recepción, diagnóstico, priorización y autorización del trabajo correctivo está abierto.
5. No existe aún criterio local aprobado de eficacia ni modificación automática del plan.
6. Las señales externas o las lecturas no implican integración IoT/streaming.
7. No se fija plataforma ni arquitectura técnica.

## Orden sugerido en el dossier

1. Arquitectura funcional por bloques.
2. Ingeniería hasta el plan del proyecto.
3. Plan publicado hasta ejecución.
4. Hallazgo y seguimiento correctivo, como rama parcial.
5. Datos reales y revisión de eficacia, como ciclo de mejora pendiente de concretar.

Antes de ensamblar, contrastar los diagramas con la revisión funcional del recorrido E2E-01 y mantener su estado **borrador** hasta resolver los puntos de decisión indicados.
