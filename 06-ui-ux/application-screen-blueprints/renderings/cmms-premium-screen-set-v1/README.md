# CMMS 2.0 — 31 Static Enterprise Screen Renderings

**Version:** 1.0 · **Date:** 10 December 2026  
**Purpose:** editorial/product-direction visuals for the CMMS management dossier and the “Lista de pantallas CMMS” work thread.

## What is in this package

- 31 complete 1600 × 900 PNG application views, one for each APP-01–APP-31 inventory ID.
- `CONTACT-SHEET.jpg` as a quick index.
- `source/renderer.html`, an editable data-driven screen renderer; use `?id=1` through `?id=31` for the views. The illustrative equipment image reuses the repository asset `06-ui-ux/application-screen-blueprints/assets/APP-03_Asset_Context_v0.2.png` and remains labelled as non-verified asset photography.
- `source/build_static_html.cjs` and `source/render_png.py` for generating static pages and PNGs.
- `manifest.json` with the title, task, archetype, maturity and data boundary for every image.
- `REVIEW_LOG.md` recording review limits and content handling.

## Scope and truth label

The repository’s `SCREEN_INVENTORY_v0.7.md` says the 31 entries are **candidate surfaces**, not 31 approved navigation pages. This set preserves all 31 IDs at the user's request; APP-06/07 and other mapped secondary/internal states remain visual coverage IDs, not independent menu destinations. The proposed six-item navigation shell shows only the maintenance core. Future/extension pages do not appear as active navigation items.

These are **static product-direction renderings**, not captures of a built CMMS, not a Power Apps Studio visual gate, and not approval of any business workflow. APP-01–03 use candidate case context; APP-04 uses the partial RCM candidate fixture; APP-05–07 preserve the blocked/empty states in the current P-101 case; APP-08–11 use the separate synthetic E2E-01 lifecycle; APP-27–30 use the distinct E2E-04 finding branch; APP-31 is an empty future follow-up proposal and does not borrow records from E2E-05. E2E-05 remains open in its own scenario and supplies no effectiveness conclusion. APP-12–14 and APP-17–19 are future proposals; APP-15–16 and APP-20–26 remain outside v0.20 scope. No integrations, balances, permissions, cost rules, approvals, thresholds, or corrective diagnosis are invented.

All English interface text is a design convention drawn from the current screen-map/batch docs. Spanish editorial dossier copy should be written separately by the B2B dossier work.

## How to view

Open any PNG at full resolution. The contact sheet is only an index; review decisions must be made from individual images.

## Regenerate

From the package root, install Python dependencies `weasyprint` and `Pillow`, plus `pdftoppm` (Poppler). Run `node source/build_static_html.cjs`, then `python3 source/render_png.py`. The interactive renderer can also be opened directly in a modern browser.

## Source references

- `06-ui-ux/application-screen-blueprints/SCREEN_INVENTORY_v0.7.md`
- `06-ui-ux/application-screen-blueprints/APP12-31_CANONICAL_SCREEN_CROSSWALK_v0.1.md`
- `06-ui-ux/CMMS_PREMIUM_SCREEN_STANDARD_V1.md`
- `06-ui-ux/functional-lab/design-system.md`
- `06-ui-ux/application-screen-blueprints/batches/BATCH_02_APP04_RCM_ENGINEERING_v0.1.md`
- `06-ui-ux/application-screen-blueprints/batches/BATCH_03_APP05-APP07_STANDARDS_AND_PROJECT_PLAN_v0.2.md`
- `06-ui-ux/application-screen-blueprints/batches/BATCH_04_APP08-APP11_TRIGGERING_AND_CLOSURE_v0.1.md`
- P-101 synthetic case and E2E-01 / E2E-04 / E2E-05 scenario packages.
