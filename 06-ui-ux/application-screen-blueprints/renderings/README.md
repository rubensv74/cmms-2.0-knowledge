# CMMS 2.0 — Screen renderings

This workspace tracks premium reference renderings for the candidate screen surfaces in the CMMS screen inventory.

## Status and source of truth

- The inventory lists 31 **candidate surfaces**. It does not establish 31 independent pages or menu destinations.
- Screen Map V1 and the current crosswalk map these surfaces to canonical experiences, internal workspaces, future capabilities, or items with no current destination.
- Existing approved-for-review visual concepts remain in `../assets/`; this workspace does not overwrite or duplicate them.
- New renderings belong under `assets/` in this folder and are versioned separately from existing concepts.
- A rendering is a visual reference, not a capture of Power Apps Studio or proof of runtime behavior. Use the label “Design concept · synthetic data · not Studio validated”.
- Do not depict an unavailable capability as successful. For future or uncontracted areas, keep the index at `NOT_DESIGNED` until the relevant gate supplies task, object, inputs, outputs, states, permissions and recovery behavior.

## Rendering conventions

- Desktop screen frame: 1600 × 900 reference pixels; responsive geometry remains unvalidated until Power Apps Studio.
- Interface text: English. Editorial notes: Spanish.
- Use the CMMS premium screen standard, current design tokens and component contracts. Do not mix the legacy dossier style or assume candidate components are implemented.
- Keep synthetic data internally consistent and visibly synthetic. Do not promote illustrative values, states or role labels to approved business rules.
- Each image is reviewed for task hierarchy, usable density, legible labels, complete content, modal/state behavior, and no clipping or overlap before it is linked from a dossier.

## Batches

See [APP surface rendering index](APP_SURFACE_RENDERING_INDEX_v0.2.md) for all 31 IDs, their canonical mapping, current visual references and rendering disposition.

The first product-design batch is OPS-01, AS-01 and AS-02. The v0.1 concepts in `assets/` remain as historical references. The current editorial treatment is [Lote A v0.2](batches/lote_A/REVIEW_LOTE_A_v0.2.md), with four 1600 × 900 PNG/SVG renders under `batches/lote_A/premium_v0.2/`. They are design proposals, not Power Apps captures; candidate fixture values and pending relationships are labelled. Earlier C00 case-selection concepts remain a separate demo-case track.
