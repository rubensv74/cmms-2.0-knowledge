# CMMS 2.0 — Screen renderings

This workspace tracks premium reference renderings for the candidate screen surfaces in the CMMS screen inventory.

## Mandatory creative standard

Before opening a new screen batch, follow [Premium Screen Rendering Guide v1.0](PREMIUM_SCREEN_RENDERING_GUIDE_v1.0.md) and its [v1.1 branding and no-regression correction](PREMIUM_SCREEN_RENDERING_GUIDE_v1.1.md). The original guide defines the detailed production workflow; v1.1 clarifies that the PlantWise reference fixes the visual quality bar, while product identity follows approved CMMS 2.0 decisions. The [AS-02 hierarchy v0.2](batches/lote_A/premium_v0.2/AS-02_Asset_Hierarchy_P101_premium_v0.2.png) remains a benchmark for finish, not a source of product identity or unapproved business data.

## Status and source of truth

- The inventory lists 31 **candidate surfaces**. It does not establish 31 independent pages or menu destinations.
- Screen Map V1 and the current crosswalk map these surfaces to canonical experiences, internal workspaces, future capabilities, or items with no current destination.
- Existing approved-for-review visual concepts remain in `../assets/`; this workspace does not overwrite or duplicate them.
- New renderings belong in a versioned folder under `batches/`; promote them into `assets/` only when their review status warrants it. Preserve superseded cuts as history.
- A rendering is a static design proposal, not a Power Apps capture or proof of runtime behavior. Mark illustrative data and pending decisions beside the relevant content.
- Do not depict an unavailable capability as successful. For future or uncontracted areas, keep the index at `NOT_DESIGNED` until the relevant gate supplies task, object, inputs, outputs, states, permissions and recovery behavior.

## Rendering conventions

- Desktop screen frame: 1600 × 900 reference pixels; responsive geometry remains unvalidated until Power Apps Studio.
- Interface text: English. Editorial notes: Spanish.
- Use the CMMS premium screen standard, current design tokens and component contracts. Do not mix the legacy dossier style or assume candidate components are implemented.
- Keep synthetic data internally consistent and visibly synthetic. Do not promote illustrative values, states or role labels to approved business rules.
- Each image is reviewed for task hierarchy, usable density, legible labels, complete content, modal/state behavior, and no clipping or overlap before it is linked from a dossier.

## Batches

See [APP surface rendering index](APP_SURFACE_RENDERING_INDEX_v0.2.md) for all 31 IDs, their canonical mapping, current visual references and rendering disposition.

The first product-design batch is OPS-01, AS-01 and AS-02. The v0.1 concepts in `assets/` remain as historical references. The current editorial treatment is [Lote A v0.2](batches/lote_A/REVIEW_LOTE_A_v0.2.md), with four 1600 × 900 PNG/SVG renders under `batches/lote_A/premium_v0.2/`.

[Lote AS-03 v0.1](batches/lote_AS03/AS03_ASSET_CREATE_EDIT_v0.1.md) adds the asset creation/edit journey and five premium static states. Its dossier (DOCX/PDF), review and source-evidence boundaries are stored in `09-dossiers/cmms/gerencia/02-pantallas/lotes/AS03/`. This additive lot does not overwrite Lote A or the existing BATCH_02 RCM engineering blueprint.
