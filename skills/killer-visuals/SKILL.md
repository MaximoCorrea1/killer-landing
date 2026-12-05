---
name: killer-visuals
description: Use when a landing page or marketing site needs a hero visual, product mockup or screenshot treatment, illustration, photography, 3D object or scene, sky, texture or lighting effect — or when deciding whether an asset must be real, sourced, built in code or disclosed as missing, including licences and provenance for images, icons, fonts, 3D models and animations.
---

# Killer Visuals

Visual asset and art-direction specialist of the killer-landing suite. On the best pages the asset IS the identity: the 3D keys, the painted sky, the product window. This skill decides how each important visual is produced, sourced and licensed — and refuses to swap an essential asset for a generic stand-in without saying so.

**Core principle:** a cheaper approximation is allowed only when it is disclosed, its fidelity gap is stated, and it still serves the direction. Silent substitution is faking a capability.

## Before anything
1. Read the project's DESIGN-DIRECTION.md (killer-landing writes it). The direction owns the art direction; this skill implements it and may propose changes, never impose them.
2. No direction doc and the task changes how the page looks as a whole → invoke **killer-landing** first. A single isolated asset task (e.g. "make the hero image sharper") may proceed with a one-paragraph direction note.

## Procedure
1. **List the assets** the direction needs: purpose, where, essential (carries identity or explains the product) or decorative.
2. **Look for real material first:** the repo, the product itself (screenshots, recordings), the user. Ask for real product imagery before approximating it.
3. **Choose a method per asset** with asset-decision-tree.md: fidelity achievable here, cost, licence, performance, maintenance. Note what this environment cannot do (usually: no image generation).
4. **Source or build** — sourcing-and-licensing.md for external material; recipes.md for product-UI mockups, device frames, atmospheric skies, light and gradients, textures, SVG illustration, 3D (three.js / React Three Fiber / Spline / pre-rendered), video, Rive/Lottie.
5. **Record provenance** for every external or generated asset (template in sourcing-and-licensing.md): source, licence, attribution, restrictions, format, dimensions, weight, loading, dependencies.
6. **Disclose gaps** in the plan and the completion report: what is missing, why it matters, alternatives, and the honest fidelity of what was built.
7. **Asset QA** in the captures: resolution at 2× DPR, crops, consistent light direction and palette across assets, weight within budget, correct format and loading priority (hero eager + high priority, the rest lazy).

## Rules
rules.md — prefixes ART (art direction), IMG (imagery and photography), ILLUS (illustration), 3D. Indexed with the rest of the suite in killer-landing/rules/INDEX.md.

## Red flags — stop

| Thought | Reality |
|---|---|
| "A gradient blob can stand in for the 3D product" | Faking. Disclose the gap; choose an honest alternative (procedural geometry, a real render, a photo, a different concept). |
| "Some floating cards will fill the empty side of the hero" | Decoration without meaning. Every visual must show the product, its outcome, or the brand world. |
| "It's on Google Images / Dribbble, so we can use it" | Visible ≠ licensed. Only use assets whose licence you can cite. |
| "Stock photo of a team at a laptop" | Interchangeable with every site. Use the product, real people of the brand, or an art-directed world. |
| "I'll draw the product UI loosely, nobody will check" | Rebuilt UI must be truthful to the product and legible at 1×; a fake feature is a false claim. |
| "Mixed styles are fine, each asset looks good alone" | One light, one palette, one material logic. Inconsistency reads as cheap. |
