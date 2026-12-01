# Secuencia funcional — de ingeniería al plan del proyecto

**Versión:** 0.1  
**Estado:** borrador para revisión funcional  
**Escenarios relacionados:** CMMS-E2E-01 y CMMS-E2E-02.

## Propósito

Explicar cómo una fuente de ingeniería —RCM o estándar— llega al plan del proyecto y qué decisiones humanas siguen siendo necesarias. No describe navegación implementada ni una aprobación ya configurada.

```mermaid
sequenceDiagram
    actor Especialista
    participant Ingenieria as Ingeniería de mantenimiento
    participant Biblioteca as Biblioteca de estándares
    participant Plan as Plan del proyecto
    actor Autoridad

    Especialista->>Ingenieria: Aporta activo, contexto y evidencia
    alt Ruta A · RCM
        Ingenieria->>Ingenieria: Integra AMEF y recorre la lógica RCM
        Ingenieria-->>Especialista: Presenta política explicable y evidencia
        Especialista->>Ingenieria: Confirma decisión y actividad candidata
    else Ruta B · estándar
        Especialista->>Biblioteca: Busca fuente y versión candidata
        Biblioteca-->>Especialista: Devuelve contenido, frecuencia y procedencia
        Especialista->>Biblioteca: Confirma aplicabilidad y adapta con motivo
    end
    Ingenieria->>Plan: Entrega actividad, origen, intervalo y ejecución
    Plan->>Plan: Comprueba alcance, referencias y trazabilidad
    Plan-->>Especialista: Expone faltantes, excepciones y revisión pendiente
    Especialista->>Plan: Resuelve observaciones y prepara el paquete
    Plan-->>Autoridad: Solicita revisión según gobierno configurado
    Autoridad->>Plan: Decide aprobar, devolver o rechazar
    Plan-->>Ingenieria: Si se aprueba, congela una nueva versión de proyecto
```

## Entradas, decisión y salida

| Tramo | Sistema | Persona | Resultado |
|---|---|---|---|
| Contexto | Reúne referencias disponibles | Confirma límites, contexto y suficiencia de evidencia | Caso de ingeniería definido |
| Ruta RCM | Organiza preguntas, evidencia y reglas aplicables; muestra una recomendación explicable | Confirma valoraciones y política resultante | Actividad con `sourceBasis=RCM`, intervalo justificable y trazabilidad |
| Ruta de estándares | Busca versiones candidatas y prepara un snapshot | Confirma aplicabilidad; acepta, ajusta, desactiva o añade actividades con motivo | Actividad con origen y baseline de la fuente preservados |
| Preparación del plan | Comprueba referencias, recursos, aplicabilidad, procedimientos y excepciones | Resuelve discrepancias y prepara revisión | Paquete coherente para gobernanza |
| Gate de publicación | Registra decisión y crea versión inmutable cuando se aprueba | Autoridad definida por el proceso confirma, devuelve o rechaza | Nueva versión publicada o paquete devuelto; el rol concreto sigue por definir |

## Puntos que no se deben sobrentender

- El perfil y las reglas locales de riesgo pueden variar; no se presupone una matriz 5×5.
- RCM es lógica de decisión explicable, no una puntuación acumulada.
- El sistema puede sugerir fuente o aplicabilidad, pero no sustituye la decisión especialista.
- La adopción del estándar no modifica el maestro corporativo.
- Publicación, autoridad, workflow y permisos locales no están acreditados por este esquema.
- El término **Plan de Mantenimiento Aprobado** describe el resultado funcional deseado; este borrador no afirma que exista aprobación para el caso de demostración.

### Fuentes

- [Recorrido funcional CMMS](../../../02-functional/process-model/functional-journey.md)
- [Modelo de Maintenance Standards Library](../../../02-functional/process-model/maintenance-standards-library.md)
- [Matriz Persona vs Sistema](../../../02-functional/process-model/human-system-decisions.md)
- [Registro maestro de escenarios](../scenarios/SCENARIO_REGISTER_V1.md)
- [Paquete sintético P-101](../scenarios/cases/P101_SYNTHETIC_CASE_PACK_V1.json)
