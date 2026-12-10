# CMMS 2.0 — Screen renderings

This workspace tracks premium reference renderings for the candidate screen surfaces in the CMMS screen inventory.

## Mandatory creative standard

Before opening a new screen batch, follow the [Premium Screen Rendering Guide v1.0](PREMIUM_SCREEN_RENDERING_GUIDE_v1.0.md) and its [v1.1 branding and no-regression correction](PREMIUM_SCREEN_RENDERING_GUIDE_v1.1.md). The original guide defines the detailed production workflow; v1.1 clarifies that the PlantWise reference fixes the visual quality bar, while product identity follows approved CMMS 2.0 decisions. The [AS-02 hierarchy v0.2](batches/lote_A/premium_v0.2/AS-02_Asset_Hierarchy_P101_premium_v0.2.png) remains a benchmark for finish, not a source of unapproved identity or business data.

## Status and source of truth

- The [Screen Rendering Catalog v1.0](../SCREEN_RENDERING_CATALOG_v1.0.md) fixes the requested production set at 31 image assets, one for each APP-01–APP-31 ID, and records each ID's canonical destination type and maturity.
- These 31 image assets do not assert 31 independent menu destinations. The Screen Map V1 and APP-12–APP-31 crosswalk remain authoritative for navigation and functional maturity.
- New renderings belong in a versioned folder under `batches/`; promote them into `assets/` only when their review status warrants it. Preserve superseded cuts as history.
- A rendering is a static screen design, not a Power Apps capture or proof of runtime behavior. Keep the interface complete and premium; explain provisional data and pending decisions in its source sheet/dossier without decorating the UI with editorial warnings unless the state itself requires it.
- Do not depict unavailable capabilities as successful. For future or uncontracted areas, show honest proposed states and do not invent live integrations, permissions, inventory, costs, approvals or persisted transactions.

## Rendering conventions

- Desktop screen frame: 1600 × 900 reference pixels; responsive geometry remains unvalidated until Power Apps Studio.
- Interface text: English. Editorial notes: Spanish.
- Use the CMMS premium screen standard, current design tokens and component contracts. Do not mix the legacy dossier style or assume candidate components are implemented.
- Keep synthetic data internally consistent and visibly synthetic in the source materials. Do not promote illustrative values or states to approved business rules.
- Each main screen has a PNG and editable SVG. Necessary modal/intermediate states are supplementary assets under the parent APP-ID and do not replace any of the 31 main images.
- Review every image at 100% and in the dossier at its intended reading size: task hierarchy, usable density, legible labels, complete content, modal/state behavior, no clipping or overlap.

## Existing visual references

See [APP surface rendering index](APP_SURFACE_RENDERING_INDEX_v0.2.md) for existing IDs and references. The [AS-02 P-101 hierarchy](batches/lote_A/premium_v0.2/AS-02_Asset_Hierarchy_P101_premium_v0.2.png) is the user-approved quality benchmark. The v0.1 concepts in `assets/` and earlier dossier lots remain history; they are not replacements for the requested 31-image set.
